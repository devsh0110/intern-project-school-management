"""
Student model
Represents student profile information
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.base import Base


class Student(Base):
    """
    Student profile model
    
    Attributes:
        id: Primary key
        user_id: Foreign key to users table
        student_id: Unique student identifier
        date_of_birth: Student's date of birth
        phone: Contact phone number
        address: Home address
        enrollment_date: When student enrolled
        created_at: Timestamp when record was created
        updated_at: Timestamp when record was last updated
    """
    
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    student_id = Column(String, unique=True, index=True, nullable=False)
    date_of_birth = Column(String)
    phone = Column(String)
    address = Column(String)
    enrollment_date = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="student_profile")
    enrollments = relationship("Enrollment", back_populates="student")
