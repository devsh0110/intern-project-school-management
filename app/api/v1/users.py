"""
User management endpoints
CRUD operations for users
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.auth import get_current_active_user, get_current_superuser
from app.crud.user import get_user, get_users, update_user, delete_user, get_users_by_role
from app.schemas.user import User, UserUpdate
from app.models.user import User as UserModel

router = APIRouter()


@router.get("/", response_model=List[User])
def read_users(
    skip: int = 0,
    limit: int = 100,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> List[User]:
    """
    Get list of all users
    
    Requires superuser (admin) permissions
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        List of user objects
    """
    users = get_users(db, skip=skip, limit=limit)
    return users


@router.get("/role/{role}", response_model=List[User])
def read_users_by_role(
    role: str,
    skip: int = 0,
    limit: int = 100,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> List[User]:
    """
    Get users by role
    
    Requires superuser (admin) permissions
    
    Args:
        role: User role to filter by (admin, teacher, student)
        skip: Number of records to skip
        limit: Maximum number of records to return
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        List of user objects with specified role
    """
    users = get_users_by_role(db, role=role, skip=skip, limit=limit)
    return users


@router.get("/{user_id}", response_model=User)
def read_user(
    user_id: int,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> User:
    """
    Get a specific user by ID
    
    Requires superuser (admin) permissions
    
    Args:
        user_id: User ID
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        User object
        
    Raises:
        HTTPException: If user not found
    """
    db_user = get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return db_user


@router.put("/{user_id}", response_model=User)
def update_user_endpoint(
    user_id: int,
    user_update: UserUpdate,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> User:
    """
    Update a user
    
    Requires superuser (admin) permissions
    
    Args:
        user_id: User ID to update
        user_update: User update data
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Returns:
        Updated user object
        
    Raises:
        HTTPException: If user not found
    """
    db_user = update_user(db, user_id=user_id, user_update=user_update)
    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return db_user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_endpoint(
    user_id: int,
    current_user: UserModel = Depends(get_current_superuser),
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a user
    
    Requires superuser (admin) permissions
    
    Args:
        user_id: User ID to delete
        current_user: Current authenticated user (must be superuser)
        db: Database session
        
    Raises:
        HTTPException: If user not found
    """
    db_user = delete_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return None
