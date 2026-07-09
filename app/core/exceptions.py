"""
Custom exception classes
Application-specific exceptions for better error handling
"""
from typing import Any, Dict, Optional
from fastapi import HTTPException, status


class AppException(Exception):
    """
    Base exception class for application-specific errors
    
    Attributes:
        message: Error message
        status_code: HTTP status code
        details: Additional error details
    """
    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class NotFoundException(AppException):
    """
    Exception raised when a resource is not found
    
    Attributes:
        resource: Type of resource that was not found
        resource_id: ID of the resource
    """
    def __init__(self, resource: str, resource_id: Any):
        self.resource = resource
        self.resource_id = resource_id
        super().__init__(
            message=f"{resource} with ID {resource_id} not found",
            status_code=status.HTTP_404_NOT_FOUND,
            details={"resource": resource, "resource_id": str(resource_id)}
        )


class DuplicateException(AppException):
    """
    Exception raised when a duplicate resource is being created
    
    Attributes:
        resource: Type of resource that is duplicate
        field: Field that is duplicate
        value: Value that is duplicate
    """
    def __init__(self, resource: str, field: str, value: Any):
        self.resource = resource
        self.field = field
        self.value = value
        super().__init__(
            message=f"{resource} with {field} '{value}' already exists",
            status_code=status.HTTP_409_CONFLICT,
            details={"resource": resource, "field": field, "value": str(value)}
        )


class ValidationException(AppException):
    """
    Exception raised when validation fails
    
    Attributes:
        field: Field that failed validation
        value: Value that failed validation
        reason: Reason for validation failure
    """
    def __init__(self, field: str, value: Any, reason: str):
        self.field = field
        self.value = value
        self.reason = reason
        super().__init__(
            message=f"Validation failed for field '{field}': {reason}",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            details={"field": field, "value": str(value), "reason": reason}
        )


class AuthenticationException(AppException):
    """
    Exception raised when authentication fails
    
    Attributes:
        reason: Reason for authentication failure
    """
    def __init__(self, reason: str = "Authentication failed"):
        self.reason = reason
        super().__init__(
            message=reason,
            status_code=status.HTTP_401_UNAUTHORIZED,
            details={"reason": reason}
        )


class AuthorizationException(AppException):
    """
    Exception raised when authorization fails (insufficient permissions)
    
    Attributes:
        required_permission: Permission that was required
        user_role: User's current role
    """
    def __init__(self, required_permission: str, user_role: str):
        self.required_permission = required_permission
        self.user_role = user_role
        super().__init__(
            message=f"Insufficient permissions. Required: {required_permission}, Current role: {user_role}",
            status_code=status.HTTP_403_FORBIDDEN,
            details={"required_permission": required_permission, "user_role": user_role}
        )


class InactiveUserException(AppException):
    """
    Exception raised when trying to authenticate an inactive user
    
    Attributes:
        user_id: ID of the inactive user
    """
    def __init__(self, user_id: int):
        self.user_id = user_id
        super().__init__(
            message=f"User account is inactive",
            status_code=status.HTTP_403_FORBIDDEN,
            details={"user_id": user_id}
        )


class DatabaseException(AppException):
    """
    Exception raised when a database operation fails
    
    Attributes:
        operation: Database operation that failed
        reason: Reason for failure
    """
    def __init__(self, operation: str, reason: str):
        self.operation = operation
        self.reason = reason
        super().__init__(
            message=f"Database operation '{operation}' failed: {reason}",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details={"operation": operation, "reason": reason}
        )
