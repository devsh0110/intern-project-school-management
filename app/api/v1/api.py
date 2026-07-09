"""
API v1 router aggregation
Combines all v1 routers into a single router
"""
from fastapi import APIRouter

from app.api.v1 import auth, users, students, courses, enrollments

api_router = APIRouter()

# Include auth routes
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])

# Include user management routes
api_router.include_router(users.router, prefix="/users", tags=["users"])

# Include student management routes
api_router.include_router(students.router, prefix="/students", tags=["students"])

# Include course management routes
api_router.include_router(courses.router, prefix="/courses", tags=["courses"])

# Include enrollment management routes
api_router.include_router(enrollments.router, prefix="/enrollments", tags=["enrollments"])
