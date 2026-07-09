"""
Pydantic schemas for Course model
Request/response validation for course operations
"""
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field, validator


class CourseBase(BaseModel):
    """Base course schema with common fields"""
    course_code: str = Field(..., min_length=3, max_length=20)
    name: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = None
    credits: int = Field(default=3, ge=1, le=10)
    instructor: Optional[str] = None


class CourseCreate(CourseBase):
    """Schema for creating a course"""
    pass


class CourseUpdate(BaseModel):
    """Schema for updating a course"""
    course_code: Optional[str] = Field(None, min_length=3, max_length=20)
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = None
    credits: Optional[int] = Field(None, ge=1, le=10)
    instructor: Optional[str] = None


class CourseInDB(CourseBase):
    """Schema representing course in database"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        """Pydantic config for ORM mode"""
        from_attributes = True


class Course(CourseInDB):
    """Schema for course response"""
    pass


class CourseWithEnrollmentCount(Course):
    """Schema for course with enrollment count"""
    enrollment_count: int = 0
