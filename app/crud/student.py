"""
CRUD operations for Student model
Database operations for student management
"""
from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.student import Student


def get_student(db: Session, student_id: int) -> Optional[Student]:
    """
    Get a student by ID
    
    Args:
        db: Database session
        student_id: Student ID
        
    Returns:
        Student object if found, None otherwise
    """
    return db.query(Student).filter(Student.id == student_id).first()


def get_student_by_user_id(db: Session, user_id: int) -> Optional[Student]:
    """
    Get a student by user ID
    
    Args:
        db: Database session
        user_id: User ID
        
    Returns:
        Student object if found, None otherwise
    """
    return db.query(Student).filter(Student.user_id == user_id).first()


def get_student_by_student_id(db: Session, student_id_code: str) -> Optional[Student]:
    """
    Get a student by student ID code
    
    Args:
        db: Database session
        student_id_code: Student ID code (e.g., STU001)
        
    Returns:
        Student object if found, None otherwise
    """
    return db.query(Student).filter(Student.student_id == student_id_code).first()


def get_students(db: Session, skip: int = 0, limit: int = 100) -> List[Student]:
    """
    Get list of students with pagination
    
    Args:
        db: Database session
        skip: Number of records to skip
        limit: Maximum number of records to return
        
    Returns:
        List of Student objects
    """
    return db.query(Student).offset(skip).limit(limit).all()


def create_student(db: Session, student) -> Student:
    """
    Create a new student
    
    Args:
        db: Database session
        student: Student creation schema
        
    Returns:
        Created Student object
    """
    db_student = Student(
        user_id=student.user_id,
        student_id=student.student_id,
        date_of_birth=student.date_of_birth,
        phone=student.phone,
        address=student.address
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def update_student(db: Session, student_id: int, student_update) -> Optional[Student]:
    """
    Update a student
    
    Args:
        db: Database session
        student_id: Student ID to update
        student_update: Student update schema
        
    Returns:
        Updated Student object if found, None otherwise
    """
    db_student = get_student(db, student_id)
    if not db_student:
        return None
    
    update_data = student_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_student, field, value)
    
    db.commit()
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int) -> Optional[Student]:
    """
    Delete a student
    
    Args:
        db: Database session
        student_id: Student ID to delete
        
    Returns:
        Deleted Student object if found, None otherwise
    """
    db_student = get_student(db, student_id)
    if not db_student:
        return None
    
    db.delete(db_student)
    db.commit()
    return db_student
