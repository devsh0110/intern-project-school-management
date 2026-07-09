"""
Pydantic schemas for Student model
Request/response validation for student operations
"""
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field, validator


class StudentBase(BaseModel):
    """Base student schema with common fields"""
    student_id: str = Field(..., min_length=3, max_length=20)
    date_of_birth: Optional[str] = None
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None


class StudentCreate(StudentBase):
    """Schema for creating a student"""
    user_id: int


class StudentUpdate(BaseModel):
    """Schema for updating a student"""
    student_id: Optional[str] = Field(None, min_length=3, max_length=20)
    date_of_birth: Optional[str] = None
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None


class StudentInDB(StudentBase):
    """Schema representing student in database"""
    id: int
    user_id: int
    enrollment_date: datetime
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        """Pydantic config for ORM mode"""
        from_attributes = True


class Student(StudentInDB):
    """Schema for student response"""
    pass


class StudentWithUser(Student):
    """Schema for student with user information"""
    email: str
    username: str
    full_name: Optional[str] = None
    role: str
