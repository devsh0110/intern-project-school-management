"""
Application dependencies
Shared dependency functions for the application
"""
from typing import Generator
from sqlalchemy.orm import Session

from app.db.session import get_db as get_db_session


def get_db() -> Generator[Session, None, None]:
    """
    Dependency function to get database session
    Re-exported from db.session for convenience
    
    Yields:
        Session: SQLAlchemy database session
    """
    return get_db_session()
