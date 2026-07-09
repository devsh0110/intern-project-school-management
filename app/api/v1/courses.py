"""
Course management endpoints
CRUD operations for courses
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.auth import get_current_active_user, get_current_superuser
from app.crud.course import (
    get_course, 
    get_courses, 
    create_course, 
    update_course, 
    delete_course
)
from app.crud.enrollment import get_course_enrollments
from app.schemas.course import Course, CourseCreate, CourseUpdate, CourseWithEnrollmentCount
from app.models.user import User as UserModel

router = APIRouter()


@router.get("/", response_model=List[CourseWithEnrollmentCount])
def read_courses(
    skip: int = 0,
    limit: int = 100,
    current_user: UserModel = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> List[CourseWithEnrollmentCount]:
    """
    Get list of all courses
    
    Requires authentication
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        List of course objects with enrollment count
    """
    courses = get_courses(db, skip=skip, limit=limit)
    
    # Add enrollment count to each course
    result = []
    for course in courses:
        enrollments = get_course_enrollments(db, course_id=course.id)
        course_dict = CourseWithEnrollmentCount(
            **course.__dict__,
            enrollment_count=len(enrollments)
        )
        result.append(course_dict)
    
    return result


@router.get("/{course_id}", response_model=CourseWithEnrollmentCount)
def read_course(
    course_id: int,
    current_user: UserModel = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> CourseWithEnrollmentCount:
    """
    Get a specific course by ID
    
    Requires authentication
    
    Args:
        course_id: Course ID
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Course object with enrollment count
        
    Raises:
        HTTPException: If course not found
    """
    db_course = get_course(db, course_id=course_id)
    if db_course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    
    enrollments = get_course_enrollments(db, course_id=course_id)
    return CourseWithEnrollmentCount(
        **db_course.__dict__,
        enrollment_count=len(enrollments)
    )


@router.post("/", response_model=Course, status_code=status.HTTP_201_CREATED)
def create_course_endpoint(
    course: CourseCreate,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> Course:
    """
    Create a new course
    
    Requires superuser (admin) permissions
    
    Args:
        course: Course creation data
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        Created course object
        
    Raises:
        HTTPException: If course code already exists
    """
    from app.crud.course import get_course_by_code
    
    # Check if course code already exists
    existing_course = get_course_by_code(db, course_code=course.course_code)
    if existing_course:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course code already exists"
        )
    
    return create_course(db=db, course=course)


@router.put("/{course_id}", response_model=Course)
def update_course_endpoint(
    course_id: int,
    course_update: CourseUpdate,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> Course:
    """
    Update a course
    
    Requires superuser (admin) permissions
    
    Args:
        course_id: Course ID to update
        course_update: Course update data
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        Updated course object
        
    Raises:
        HTTPException: If course not found
    """
    db_course = update_course(db, course_id=course_id, course_update=course_update)
    if db_course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    return db_course


@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course_endpoint(
    course_id: int,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a course
    
    Requires superuser (admin) permissions
    
    Args:
        course_id: Course ID to delete
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Raises:
        HTTPException: If course not found
    """
    db_course = delete_course(db, course_id=course_id)
    if db_course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )
    return None
