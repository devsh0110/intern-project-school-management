"""
CRUD operations for Enrollment model
Database operations for enrollment management
"""
from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.enrollment import Enrollment


def get_enrollment(db: Session, enrollment_id: int) -> Optional[Enrollment]:
    """
    Get an enrollment by ID
    
    Args:
        db: Database session
        enrollment_id: Enrollment ID
        
    Returns:
        Enrollment object if found, None otherwise
    """
    return db.query(Enrollment).filter(Enrollment.id == enrollment_id).first()


def get_enrollments(db: Session, skip: int = 0, limit: int = 100) -> List[Enrollment]:
    """
    Get list of enrollments with pagination
    
    Args:
        db: Database session
        skip: Number of records to skip
        limit: Maximum number of records to return
        
    Returns:
        List of Enrollment objects
    """
    return db.query(Enrollment).offset(skip).limit(limit).all()


def get_student_enrollments(db: Session, student_id: int) -> List[Enrollment]:
    """
    Get all enrollments for a specific student
    
    Args:
        db: Database session
        student_id: Student ID
        
    Returns:
        List of Enrollment objects for the student
    """
    return db.query(Enrollment).filter(Enrollment.student_id == student_id).all()


def get_course_enrollments(db: Session, course_id: int) -> List[Enrollment]:
    """
    Get all enrollments for a specific course
    
    Args:
        db: Database session
        course_id: Course ID
        
    Returns:
        List of Enrollment objects for the course
    """
    return db.query(Enrollment).filter(Enrollment.course_id == course_id).all()


def get_enrollment_by_student_and_course(
    db: Session, 
    student_id: int, 
    course_id: int
) -> Optional[Enrollment]:
    """
    Get enrollment by student and course
    
    Args:
        db: Database session
        student_id: Student ID
        course_id: Course ID
        
    Returns:
        Enrollment object if found, None otherwise
    """
    return db.query(Enrollment).filter(
        Enrollment.student_id == student_id,
        Enrollment.course_id == course_id
    ).first()


def create_enrollment(db: Session, enrollment) -> Enrollment:
    """
    Create a new enrollment
    
    Args:
        db: Database session
        enrollment: Enrollment creation schema
        
    Returns:
        Created Enrollment object
    """
    db_enrollment = Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id,
        status=enrollment.status
    )
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment


def update_enrollment(db: Session, enrollment_id: int, enrollment_update) -> Optional[Enrollment]:
    """
    Update an enrollment
    
    Args:
        db: Database session
        enrollment_id: Enrollment ID to update
        enrollment_update: Enrollment update schema
        
    Returns:
        Updated Enrollment object if found, None otherwise
    """
    db_enrollment = get_enrollment(db, enrollment_id)
    if not db_enrollment:
        return None
    
    update_data = enrollment_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_enrollment, field, value)
    
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment


def delete_enrollment(db: Session, enrollment_id: int) -> Optional[Enrollment]:
    """
    Delete an enrollment
    
    Args:
        db: Database session
        enrollment_id: Enrollment ID to delete
        
    Returns:
        Deleted Enrollment object if found, None otherwise
    """
    db_enrollment = get_enrollment(db, enrollment_id)
    if not db_enrollment:
        return None
    
    db.delete(db_enrollment)
    db.commit()
    return db_enrollment
