"""
CRUD operations for Course model
Database operations for course management
"""
from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.course import Course


def get_course(db: Session, course_id: int) -> Optional[Course]:
    """
    Get a course by ID
    
    Args:
        db: Database session
        course_id: Course ID
        
    Returns:
        Course object if found, None otherwise
    """
    return db.query(Course).filter(Course.id == course_id).first()


def get_course_by_code(db: Session, course_code: str) -> Optional[Course]:
    """
    Get a course by course code
    
    Args:
        db: Database session
        course_code: Course code (e.g., CS101)
        
    Returns:
        Course object if found, None otherwise
    """
    return db.query(Course).filter(Course.course_code == course_code).first()


def get_courses(db: Session, skip: int = 0, limit: int = 100) -> List[Course]:
    """
    Get list of courses with pagination
    
    Args:
        db: Database session
        skip: Number of records to skip
        limit: Maximum number of records to return
        
    Returns:
        List of Course objects
    """
    return db.query(Course).offset(skip).limit(limit).all()


def create_course(db: Session, course) -> Course:
    """
    Create a new course
    
    Args:
        db: Database session
        course: Course creation schema
        
    Returns:
        Created Course object
    """
    db_course = Course(
        course_code=course.course_code,
        name=course.name,
        description=course.description,
        credits=course.credits,
        instructor=course.instructor
    )
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


def update_course(db: Session, course_id: int, course_update) -> Optional[Course]:
    """
    Update a course
    
    Args:
        db: Database session
        course_id: Course ID to update
        course_update: Course update schema
        
    Returns:
        Updated Course object if found, None otherwise
    """
    db_course = get_course(db, course_id)
    if not db_course:
        return None
    
    update_data = course_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_course, field, value)
    
    db.commit()
    db.refresh(db_course)
    return db_course


def delete_course(db: Session, course_id: int) -> Optional[Course]:
    """
    Delete a course
    
    Args:
        db: Database session
        course_id: Course ID to delete
        
    Returns:
        Deleted Course object if found, None otherwise
    """
    db_course = get_course(db, course_id)
    if not db_course:
        return None
    
    db.delete(db_course)
    db.commit()
    return db_course
