"""
Student management endpoints
CRUD operations for students
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.auth import get_current_active_user, get_current_superuser
from app.crud.student import (
    get_student, 
    get_students, 
    get_student_by_user_id,
    create_student, 
    update_student, 
    delete_student
)
from app.schemas.student import Student, StudentCreate, StudentUpdate, StudentWithUser
from app.models.user import User as UserModel

router = APIRouter()


@router.get("/", response_model=List[StudentWithUser])
def read_students(
    skip: int = 0,
    limit: int = 100,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> List[StudentWithUser]:
    """
    Get list of all students
    
    Requires superuser (admin) permissions
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        List of student objects with user information
    """
    students = get_students(db, skip=skip, limit=limit)
    
    # Add user information to each student
    result = []
    for student in students:
        student_dict = StudentWithUser(
            **student.__dict__,
            email=student.user.email,
            username=student.user.username,
            full_name=student.user.full_name,
            role=student.user.role
        )
        result.append(student_dict)
    
    return result


@router.get("/me", response_model=Student)
def read_my_student_profile(
    current_user: UserModel = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Student:
    """
    Get current user's student profile
    
    Requires authentication and student role
    
    Args:
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Current user's student profile
        
    Raises:
        HTTPException: If user is not a student or profile not found
    """
    if current_user.role != "student":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only students can access their profile"
        )
    
    student = get_student_by_user_id(db, user_id=current_user.id)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )
    
    return student


@router.get("/{student_id}", response_model=StudentWithUser)
def read_student(
    student_id: int,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> StudentWithUser:
    """
    Get a specific student by ID
    
    Requires superuser (admin) permissions
    
    Args:
        student_id: Student ID
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        Student object with user information
        
    Raises:
        HTTPException: If student not found
    """
    db_student = get_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    
    return StudentWithUser(
        **db_student.__dict__,
        email=db_student.user.email,
        username=db_student.user.username,
        full_name=db_student.user.full_name,
        role=db_student.user.role
    )


@router.post("/", response_model=Student, status_code=status.HTTP_201_CREATED)
def create_student_endpoint(
    student: StudentCreate,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> Student:
    """
    Create a new student
    
    Requires superuser (admin) permissions
    
    Args:
        student: Student creation data
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        Created student object
        
    Raises:
        HTTPException: If student ID already exists
    """
    from app.crud.student import get_student_by_student_id
    
    # Check if student ID already exists
    existing_student = get_student_by_student_id(db, student_id_code=student.student_id)
    if existing_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student ID already exists"
        )
    
    return create_student(db=db, student=student)


@router.put("/{student_id}", response_model=Student)
def update_student_endpoint(
    student_id: int,
    student_update: StudentUpdate,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> Student:
    """
    Update a student
    
    Requires superuser (admin) permissions
    
    Args:
        student_id: Student ID to update
        student_update: Student update data
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        Updated student object
        
    Raises:
        HTTPException: If student not found
    """
    db_student = update_student(db, student_id=student_id, student_update=student_update)
    if db_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    return db_student


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student_endpoint(
    student_id: int,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a student
    
    Requires superuser (admin) permissions
    
    Args:
        student_id: Student ID to delete
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Raises:
        HTTPException: If student not found
    """
    db_student = delete_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    return None
