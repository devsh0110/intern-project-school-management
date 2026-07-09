"""
Database initialization
Creates tables and adds initial seed data
"""
from app.db.base import Base, engine, SessionLocal
from app.models.user import User
from app.models.student import Student
from app.models.course import Course
from app.models.enrollment import Enrollment
from app.core.security import get_password_hash


def init_db() -> None:
    """
    Initialize database by creating all tables
    """
    Base.metadata.create_all(bind=engine)


def seed_db() -> None:
    """
    Seed database with initial data
    Creates default admin user and sample courses
    """
    db = SessionLocal()
    
    try:
        # Check if admin user already exists
        admin = db.query(User).filter(User.email == "admin@example.com").first()
        
        if not admin:
            # Create default admin user
            admin = User(
                email="admin@example.com",
                username="admin",
                hashed_password=get_password_hash("admin123"),
                full_name="System Administrator",
                role="admin",
                is_active=True,
                is_superuser=True
            )
            db.add(admin)
            
            # Create sample teacher
            teacher = User(
                email="teacher@example.com",
                username="teacher",
                hashed_password=get_password_hash("teacher123"),
                full_name="John Teacher",
                role="teacher",
                is_active=True
            )
            db.add(teacher)
            
            # Create sample student
            student_user = User(
                email="student@example.com",
                username="student",
                hashed_password=get_password_hash("student123"),
                full_name="Jane Student",
                role="student",
                is_active=True
            )
            db.add(student_user)
            db.flush()  # Flush to get IDs
            
            # Create student profile
            student = Student(
                user_id=student_user.id,
                student_id="STU001",
                phone="555-1234",
                address="123 Main St"
            )
            db.add(student)
            
            # Create sample courses
            course1 = Course(
                course_code="CS101",
                name="Introduction to Programming",
                description="Learn programming fundamentals",
                credits=3,
                instructor="John Teacher"
            )
            db.add(course1)
            
            course2 = Course(
                course_code="CS102",
                name="Data Structures",
                description="Learn data structures and algorithms",
                credits=4,
                instructor="John Teacher"
            )
            db.add(course2)
            
            db.commit()
            print("Database seeded successfully!")
        else:
            print("Database already seeded. Skipping.")
            
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
    seed_db()
