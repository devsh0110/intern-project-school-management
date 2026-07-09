"""
FastAPI application entry point
Main application factory and configuration
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
import time

from app.config import settings
from app.api.v1.api import api_router
from app.db.base import engine, Base
from app.core.exceptions import (
    AppException,
    NotFoundException,
    DuplicateException,
    ValidationException,
    AuthenticationException,
    AuthorizationException,
    InactiveUserException,
    DatabaseException
)
from app.utils.logging import setup_logging, get_logger

# Setup logging
setup_logging()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events
    """
    # Startup
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown (if needed)
    pass


# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="A professional Student Management System API",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(api_router, prefix="/api/v1")


# Middleware for request/response logging
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """
    Log all HTTP requests and responses
    
    Args:
        request: FastAPI request
        call_next: Next middleware/route handler
        
    Returns:
        Response from the next handler
    """
    start_time = time.time()
    
    # Log request
    logger.info(
        f"Request started",
        extra={
            "method": request.method,
            "url": str(request.url),
            "client": request.client.host if request.client else None
        }
    )
    
    # Process request
    response = await call_next(request)
    
    # Calculate duration
    process_time = (time.time() - start_time) * 1000
    
    # Log response
    logger.info(
        f"Request completed",
        extra={
            "method": request.method,
            "url": str(request.url),
            "status_code": response.status_code,
            "duration_ms": round(process_time, 2)
        }
    )
    
    # Add process time header
    response.headers["X-Process-Time"] = str(process_time)
    
    return response


# Exception Handlers
@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    """
    Handle custom application exceptions
    
    Args:
        request: FastAPI request
        exc: Application exception
        
    Returns:
        JSON response with error details
    """
    logger.error(
        f"Application exception: {exc.message}",
        extra={
            "exception_type": exc.__class__.__name__,
            "status_code": exc.status_code,
            "details": exc.details,
            "path": str(request.url)
        }
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "message": exc.message,
                "details": exc.details,
                "type": exc.__class__.__name__
            }
        }
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """
    Handle Pydantic validation errors
    
    Args:
        request: FastAPI request
        exc: Validation exception
        
    Returns:
        JSON response with validation error details
    """
    logger.warning(
        f"Validation error for {request.method} {request.url}",
        extra={
            "validation_errors": exc.errors(),
            "path": str(request.url)
        }
    )
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": {
                "message": "Validation failed",
                "details": exc.errors(),
                "type": "ValidationError"
            }
        }
    )


@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError) -> JSONResponse:
    """
    Handle database integrity errors (unique constraint violations, etc.)
    
    Args:
        request: FastAPI request
        exc: Database integrity error
        
    Returns:
        JSON response with error details
    """
    error_message = str(exc.orig) if hasattr(exc, 'orig') else str(exc)
    
    # Check for unique constraint violation
    if "UNIQUE constraint failed" in error_message or "duplicate key" in error_message.lower():
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={
                "error": {
                    "message": "Duplicate entry - this record already exists",
                    "details": {"database_error": error_message},
                    "type": "DuplicateException"
                }
            }
        )
    
    # Check for foreign key constraint violation
    if "FOREIGN KEY constraint failed" in error_message:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={
                "error": {
                    "message": "Referenced record does not exist",
                    "details": {"database_error": error_message},
                    "type": "ReferenceException"
                }
            }
        )
    
    # Generic database error
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": {
                "message": "Database error occurred",
                "details": {"database_error": error_message},
                "type": "DatabaseException"
            }
        }
    )


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    Handle all unhandled exceptions
    
    Args:
        request: FastAPI request
        exc: Unhandled exception
        
    Returns:
        JSON response with error details
    """
    logger.critical(
        f"Unhandled exception: {str(exc)}",
        extra={
            "exception_type": exc.__class__.__name__,
            "path": str(request.url),
            "traceback": str(exc.__traceback__) if settings.DEBUG else None
        },
        exc_info=True if settings.DEBUG else False
    )
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": {
                "message": "An unexpected error occurred",
                "details": {"error": str(exc)} if settings.DEBUG else {},
                "type": "InternalServerError"
            }
        }
    )


@app.get("/")
def root():
    """
    Root endpoint
    Returns API information
    """
    return {
        "message": "Student Management System API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint
    Returns API health status
    """
    return {"status": "healthy"}
