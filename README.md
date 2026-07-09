# Student Management System

A professional, production-ready Student Management System backend API built with FastAPI, demonstrating modern Python development practices including clean architecture, JWT authentication, role-based authorization, and comprehensive testing.

## 🚀 Features

- **User Authentication**: JWT-based authentication with secure password hashing
- **Role-Based Authorization**: Admin, Teacher, and Student roles with granular permissions
- **Student Management**: Complete CRUD operations for student profiles
- **Course Management**: Course catalog with enrollment tracking
- **Enrollment System**: Student-course enrollment with status and grade tracking
- **Input Validation**: Comprehensive Pydantic schema validation
- **Exception Handling**: Custom exceptions with consistent error responses
- **Structured Logging**: JSON logging for production, human-readable for development
- **Unit Testing**: Comprehensive test suite with Pytest
- **Docker Support**: Containerized deployment with Docker Compose
- **API Documentation**: Auto-generated Swagger UI documentation

## 🛠️ Technologies

- **Framework**: FastAPI 0.104.1
- **Database**: SQLite with SQLAlchemy 2.0.23 ORM
- **Authentication**: JWT (python-jose) with bcrypt password hashing
- **Validation**: Pydantic 2.5.0
- **Testing**: Pytest 7.4.3
- **Containerization**: Docker
- **Python**: 3.11

## 📋 Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Docker (optional, for containerized deployment)

## 📦 Installation

### Local Development

1. **Clone the repository**
```bash
git clone <repository-url>
cd student-management-system
```

2. **Create a virtual environment**
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On Unix/MacOS
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Initialize the database**
```bash
python -m app.db.init_db
```

6. **Run the application**
```bash
python run.py
```

The API will be available at `http://localhost:8000`

### Docker Deployment

1. **Build and run with Docker Compose**
```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`

2. **Run tests in Docker**
```bash
docker-compose --profile tests up tests
```

## 📁 Project Structure

```
student-management-system/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   ├── config.py                  # Configuration management
│   ├── dependencies.py            # Dependency injection
│   ├── core/                      # Core business logic
│   │   ├── security.py           # Password hashing, JWT
│   │   ├── auth.py                # Authentication dependencies
│   │   └── exceptions.py          # Custom exceptions
│   ├── models/                    # SQLAlchemy ORM models
│   │   ├── user.py                # User model
│   │   ├── student.py             # Student profile
│   │   ├── course.py              # Course model
│   │   └── enrollment.py          # Enrollment model
│   ├── schemas/                   # Pydantic schemas
│   │   ├── user.py                # User validation
│   │   ├── student.py             # Student validation
│   │   ├── course.py              # Course validation
│   │   └── enrollment.py          # Enrollment validation
│   ├── crud/                      # Database operations
│   │   ├── user.py                # User CRUD
│   │   ├── student.py             # Student CRUD
│   │   ├── course.py              # Course CRUD
│   │   └── enrollment.py          # Enrollment CRUD
│   ├── api/                       # API routes
│   │   └── v1/                    # API version 1
│   │       ├── api.py             # Router aggregation
│   │       ├── auth.py            # Auth endpoints
│   │       ├── users.py           # User management
│   │       ├── students.py        # Student CRUD
│   │       ├── courses.py         # Course CRUD
│   │       └── enrollments.py     # Enrollment management
│   ├── db/                        # Database configuration
│   │   ├── base.py                # SQLAlchemy base
│   │   ├── session.py             # Session management
│   │   └── init_db.py             # Database initialization
│   └── utils/                     # Utilities
│       └── logging.py             # Logging configuration
├── tests/                         # Test suite
│   ├── conftest.py               # Pytest fixtures
│   ├── test_auth.py              # Auth tests
│   ├── test_users.py             # User tests
│   ├── test_students.py          # Student tests
│   ├── test_courses.py           # Course tests
│   └── test_enrollments.py       # Enrollment tests
├── .env                           # Environment variables (not committed)
├── .env.example                   # Example environment variables
├── .gitignore                     # Git ignore patterns
├── Dockerfile                     # Docker image configuration
├── docker-compose.yml             # Docker compose configuration
├── requirements.txt               # Python dependencies
├── pytest.ini                    # Pytest configuration
├── README.md                      # This file
├── CONTEXT.md                     # Project context and task log
└── run.py                         # Application startup script
```

## 🔐 Authentication

### Registration

```bash
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "SecurePass123",
  "full_name": "John Doe"
}
```

### Login

```bash
POST /api/v1/auth/login
Content-Type: application/x-www-form-urlencoded

username=johndoe&password=SecurePass123
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Using the Token

Include the token in the Authorization header:
```bash
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

## 📚 API Documentation

Interactive API documentation is available at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Endpoints

#### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get JWT token
- `GET /api/v1/auth/me` - Get current user info

#### Users (Admin Only)
- `GET /api/v1/users/` - List all users
- `GET /api/v1/users/role/{role}` - Get users by role
- `GET /api/v1/users/{user_id}` - Get specific user
- `PUT /api/v1/users/{user_id}` - Update user
- `DELETE /api/v1/users/{user_id}` - Delete user

#### Students
- `GET /api/v1/students/` - List all students (Admin)
- `GET /api/v1/students/me` - Get my student profile (Student)
- `GET /api/v1/students/{student_id}` - Get specific student (Admin)
- `POST /api/v1/students/` - Create student (Admin)
- `PUT /api/v1/students/{student_id}` - Update student (Admin)
- `DELETE /api/v1/students/{student_id}` - Delete student (Admin)

#### Courses
- `GET /api/v1/courses/` - List all courses (Authenticated)
- `GET /api/v1/courses/{course_id}` - Get specific course (Authenticated)
- `POST /api/v1/courses/` - Create course (Admin)
- `PUT /api/v1/courses/{course_id}` - Update course (Admin)
- `DELETE /api/v1/courses/{course_id}` - Delete course (Admin)

#### Enrollments
- `GET /api/v1/enrollments/` - List all enrollments (Admin)
- `GET /api/v1/enrollments/my` - Get my enrollments (Student)
- `GET /api/v1/enrollments/{enrollment_id}` - Get specific enrollment (Admin)
- `POST /api/v1/enrollments/` - Create enrollment (Admin)
- `PUT /api/v1/enrollments/{enrollment_id}` - Update enrollment (Admin)
- `DELETE /api/v1/enrollments/{enrollment_id}` - Delete enrollment (Admin)

## 🗄️ Database Schema

### Users Table
- `id` (Primary Key)
- `email` (Unique)
- `username` (Unique)
- `hashed_password`
- `full_name`
- `role` (admin, teacher, student)
- `is_active`
- `is_superuser`
- `created_at`
- `updated_at`

### Students Table
- `id` (Primary Key)
- `user_id` (Foreign Key → Users)
- `student_id` (Unique)
- `date_of_birth`
- `phone`
- `address`
- `enrollment_date`
- `created_at`
- `updated_at`

### Courses Table
- `id` (Primary Key)
- `course_code` (Unique)
- `name`
- `description`
- `credits`
- `instructor`
- `created_at`
- `updated_at`

### Enrollments Table
- `id` (Primary Key)
- `student_id` (Foreign Key → Students)
- `course_id` (Foreign Key → Courses)
- `status` (active, completed, dropped)
- `grade`
- `enrollment_date`
- `completion_date`
- `created_at`
- `updated_at`

## 🧪 Testing

Run all tests:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=app --cov-report=html
```

Run specific test file:
```bash
pytest tests/test_auth.py
```

Run with verbose output:
```bash
pytest -v
```

## 🚢 Deployment

### Environment Variables

Set these in your `.env` file:

```env
APP_NAME=Student Management System
APP_VERSION=1.0.0
DEBUG=False
DATABASE_URL=sqlite:///./data/student_management.db
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
LOG_LEVEL=INFO
BACKEND_CORS_ORIGINS=["http://localhost:3000","http://localhost:8000"]
```

### Production Deployment

1. **Set DEBUG to False**
2. **Change SECRET_KEY to a strong random value**
3. **Use a production database (PostgreSQL recommended)**
4. **Set up proper logging aggregation**
5. **Configure CORS for your frontend domain**
6. **Use HTTPS with a reverse proxy (nginx)**
7. **Set up monitoring and alerting**

### Docker Production

```bash
docker-compose up -d
```

## 🔒 Security

- Passwords are hashed using bcrypt
- JWT tokens have configurable expiration
- Role-based access control (RBAC)
- Input validation on all endpoints
- SQL injection prevention via ORM
- CORS configuration
- No sensitive data in error responses (production)

## 📈 Future Improvements

- [ ] Add PostgreSQL support for production
- [ ] Implement rate limiting
- [ ] Add email verification for registration
- [ ] Implement password reset functionality
- [ ] Add file upload for student documents
- [ ] Implement caching with Redis
- [ ] Add WebSocket support for real-time updates
- [ ] Add API versioning (v2)
- [ ] Implement background tasks with Celery
- [ ] Add comprehensive monitoring with Prometheus
- [ ] Add API analytics and usage tracking
- [ ] Implement OAuth2 with third-party providers (Google, GitHub)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests for new features
5. Ensure all tests pass
6. Submit a pull request

## 📝 License

This project is created for educational purposes.

## 👨‍💻 Author

Built as an internship project demonstrating professional Python development practices.

## 📞 Support

For questions or issues, please refer to the API documentation at `/docs` endpoint.
