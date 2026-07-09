"""
Pytest configuration and fixtures
Shared test setup and teardown
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.db.base import Base
from app.db.session import get_db
from app.core.security import get_password_hash
from app.models.user import User
from app.models.student import Student
from app.models.course import Course

# Create test database engine (in-memory SQLite)
TEST_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create test session factory
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """
    Create a fresh database session for each test
    
    Yields:
        Session: SQLAlchemy database session
    """
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    # Create session
    session = TestingSessionLocal()
    
    try:
        yield session
    finally:
        session.close()
        # Drop all tables after test
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """
    Create a test client with database session override
    
    Args:
        db_session: Database session fixture
        
    Yields:
        TestClient: FastAPI test client
    """
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    # Override the database dependency
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    # Clear overrides
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def test_user(db_session):
    """
    Create a test user
    
    Args:
        db_session: Database session fixture
        
    Returns:
        User: Test user object
    """
    user = User(
        email="test@example.com",
        username="testuser",
        hashed_password=get_password_hash("test123"),
        full_name="Test User",
        role="student",
        is_active=True
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture(scope="function")
def test_admin(db_session):
    """
    Create a test admin user
    
    Args:
        db_session: Database session fixture
        
    Returns:
        User: Test admin user object
    """
    admin = User(
        email="admin@example.com",
        username="admin",
        hashed_password=get_password_hash("admin123"),
        full_name="Test Admin",
        role="admin",
        is_active=True,
        is_superuser=True
    )
    db_session.add(admin)
    db_session.commit()
    db_session.refresh(admin)
    return admin


@pytest.fixture(scope="function")
def test_student(db_session, test_user):
    """
    Create a test student profile
    
    Args:
        db_session: Database session fixture
        test_user: Test user fixture
        
    Returns:
        Student: Test student object
    """
    student = Student(
        user_id=test_user.id,
        student_id="STU001",
        phone="555-1234",
        address="123 Test St"
    )
    db_session.add(student)
    db_session.commit()
    db_session.refresh(student)
    return student


@pytest.fixture(scope="function")
def test_course(db_session):
    """
    Create a test course
    
    Args:
        db_session: Database session fixture
        
    Returns:
        Course: Test course object
    """
    course = Course(
        course_code="CS101",
        name="Introduction to Programming",
        description="Learn programming fundamentals",
        credits=3,
        instructor="Test Instructor"
    )
    db_session.add(course)
    db_session.commit()
    db_session.refresh(course)
    return course


@pytest.fixture(scope="function")
def auth_headers(client, test_admin):
    """
    Get authentication headers for a test user
    
    Args:
        client: Test client fixture
        test_admin: Test admin fixture
        
    Returns:
        dict: Headers with Authorization token
    """
    # Login to get token
    response = client.post(
        "/api/v1/auth/login",
        data={"username": test_admin.username, "password": "admin123"}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture(scope="function")
def student_auth_headers(client, test_user):
    """
    Get authentication headers for a test student
    
    Args:
        client: Test client fixture
        test_user: Test user fixture
        
    Returns:
        dict: Headers with Authorization token
    """
    # Login to get token
    response = client.post(
        "/api/v1/auth/login",
        data={"username": test_user.username, "password": "test123"}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
