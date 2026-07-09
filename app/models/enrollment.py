"""
Enrollment model
Represents student-course enrollment relationship
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.base import Base


class Enrollment(Base):
    """
    Enrollment model linking students to courses
    
    Attributes:
        id: Primary key
        student_id: Foreign key to students table
        course_id: Foreign key to courses table
        status: Enrollment status (active, completed, dropped)
        grade: Final grade (if completed)
        enrollment_date: When student enrolled
        completion_date: When course was completed
        created_at: Timestamp when record was created
        updated_at: Timestamp when record was last updated
    """
    
    __tablename__ = "enrollments"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    status = Column(String, default="active")  # active, completed, dropped
    grade = Column(String)
    enrollment_date = Column(DateTime(timezone=True), server_default=func.now())
    completion_date = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")
    
    # Unique constraint to prevent duplicate enrollments
    __table_args__ = (UniqueConstraint('student_id', 'course_id', name='unique_enrollment'),)
