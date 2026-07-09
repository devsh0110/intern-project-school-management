"""
Pydantic schemas for Enrollment model
Request/response validation for enrollment operations
"""
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field, validator


class EnrollmentBase(BaseModel):
    """Base enrollment schema with common fields"""
    student_id: int
    course_id: int
    status: str = Field(default="active", pattern="^(active|completed|dropped)$")


class EnrollmentCreate(EnrollmentBase):
    """Schema for creating an enrollment"""
    pass


class EnrollmentUpdate(BaseModel):
    """Schema for updating an enrollment"""
    status: Optional[str] = Field(None, pattern="^(active|completed|dropped)$")
    grade: Optional[str] = Field(None, max_length=5)
    completion_date: Optional[datetime] = None


class EnrollmentInDB(EnrollmentBase):
    """Schema representing enrollment in database"""
    id: int
    grade: Optional[str] = None
    enrollment_date: datetime
    completion_date: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        """Pydantic config for ORM mode"""
        from_attributes = True


class Enrollment(EnrollmentInDB):
    """Schema for enrollment response"""
    pass


class EnrollmentWithDetails(Enrollment):
    """Schema for enrollment with student and course details"""
    student_name: Optional[str] = None
    student_id_code: Optional[str] = None
    course_name: str
    course_code: str
    instructor: Optional[str] = None
