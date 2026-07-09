"""
Enrollment management endpoints
CRUD operations for enrollments
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.auth import get_current_active_user, get_current_superuser
from app.crud.enrollment import (
    get_enrollment, 
    get_enrollments, 
    get_student_enrollments,
    get_enrollment_by_student_and_course,
    create_enrollment, 
    update_enrollment, 
    delete_enrollment
)
from app.crud.student import get_student_by_user_id
from app.schemas.enrollment import Enrollment, EnrollmentCreate, EnrollmentUpdate, EnrollmentWithDetails
from app.models.user import User as UserModel

router = APIRouter()


@router.get("/", response_model=List[EnrollmentWithDetails])
def read_enrollments(
    skip: int = 0,
    limit: int = 100,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> List[EnrollmentWithDetails]:
    """
    Get list of all enrollments
    
    Requires superuser (admin) permissions
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        List of enrollment objects with student and course details
    """
    enrollments = get_enrollments(db, skip=skip, limit=limit)
    
    # Add student and course details to each enrollment
    result = []
    for enrollment in enrollments:
        enrollment_dict = EnrollmentWithDetails(
            **enrollment.__dict__,
            student_name=enrollment.student.user.full_name if enrollment.student else None,
            student_id_code=enrollment.student.student_id if enrollment.student else None,
            course_name=enrollment.course.name,
            course_code=enrollment.course.course_code,
            instructor=enrollment.course.instructor
        )
        result.append(enrollment_dict)
    
    return result


@router.get("/my", response_model=List[EnrollmentWithDetails])
def read_my_enrollments(
    current_user: UserModel = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> List[EnrollmentWithDetails]:
    """
    Get current user's enrollments
    
    Requires authentication and student role
    
    Args:
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        List of enrollment objects with course details
        
    Raises:
        HTTPException: If user is not a student
    """
    if current_user.role != "student":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only students can access their enrollments"
        )
    
    student = get_student_by_user_id(db, user_id=current_user.id)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student profile not found"
        )
    
    enrollments = get_student_enrollments(db, student_id=student.id)
    
    # Add course details to each enrollment
    result = []
    for enrollment in enrollments:
        enrollment_dict = EnrollmentWithDetails(
            **enrollment.__dict__,
            student_name=student.user.full_name,
            student_id_code=student.student_id,
            course_name=enrollment.course.name,
            course_code=enrollment.course.course_code,
            instructor=enrollment.course.instructor
        )
        result.append(enrollment_dict)
    
    return result


@router.get("/{enrollment_id}", response_model=EnrollmentWithDetails)
def read_enrollment(
    enrollment_id: int,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> EnrollmentWithDetails:
    """
    Get a specific enrollment by ID
    
    Requires superuser (admin) permissions
    
    Args:
        enrollment_id: Enrollment ID
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        Enrollment object with student and course details
        
    Raises:
        HTTPException: If enrollment not found
    """
    db_enrollment = get_enrollment(db, enrollment_id=enrollment_id)
    if db_enrollment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found"
        )
    
    return EnrollmentWithDetails(
        **db_enrollment.__dict__,
        student_name=db_enrollment.student.user.full_name if db_enrollment.student else None,
        student_id_code=db_enrollment.student.student_id if db_enrollment.student else None,
        course_name=db_enrollment.course.name,
        course_code=db_enrollment.course.course_code,
        instructor=db_enrollment.course.instructor
    )


@router.post("/", response_model=Enrollment, status_code=status.HTTP_201_CREATED)
def create_enrollment_endpoint(
    enrollment: EnrollmentCreate,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> Enrollment:
    """
    Create a new enrollment
    
    Requires superuser (admin) permissions
    
    Args:
        enrollment: Enrollment creation data
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        Created enrollment object
        
    Raises:
        HTTPException: If enrollment already exists
    """
    # Check if enrollment already exists
    existing_enrollment = get_enrollment_by_student_and_course(
        db, 
        student_id=enrollment.student_id, 
        course_id=enrollment.course_id
    )
    if existing_enrollment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student is already enrolled in this course"
        )
    
    return create_enrollment(db=db, enrollment=enrollment)


@router.put("/{enrollment_id}", response_model=Enrollment)
def update_enrollment_endpoint(
    enrollment_id: int,
    enrollment_update: EnrollmentUpdate,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> Enrollment:
    """
    Update an enrollment
    
    Requires superuser (admin) permissions
    
    Args:
        enrollment_id: Enrollment ID to update
        enrollment_update: Enrollment update data
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        Updated enrollment object
        
    Raises:
        HTTPException: If enrollment not found
    """
    db_enrollment = update_enrollment(db, enrollment_id=enrollment_id, enrollment_update=enrollment_update)
    if db_enrollment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found"
        )
    return db_enrollment


@router.delete("/{enrollment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_enrollment_endpoint(
    enrollment_id: int,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> None:
    """
    Delete an enrollment
    
    Requires superuser (admin) permissions
    
    Args:
        enrollment_id: Enrollment ID to delete
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Raises:
        HTTPException: If enrollment not found
    """
    db_enrollment = delete_enrollment(db, enrollment_id=enrollment_id)
    if db_enrollment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Enrollment not found"
        )
    return None
