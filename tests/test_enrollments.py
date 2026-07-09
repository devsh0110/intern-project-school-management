"""
Tests for enrollment endpoints
"""
from fastapi.testclient import TestClient
from app.models.enrollment import Enrollment


def test_list_enrollments(client: TestClient, auth_headers, db_session, test_student, test_course):
    """Test listing all enrollments"""
    # Create an enrollment first
    enrollment = Enrollment(
        student_id=test_student.id,
        course_id=test_course.id,
        status="active"
    )
    db_session.add(enrollment)
    db_session.commit()
    
    response = client.get("/api/v1/enrollments/", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1


def test_get_my_enrollments(client: TestClient, student_auth_headers, db_session, test_student, test_course):
    """Test getting current user's enrollments"""
    # Create an enrollment first
    enrollment = Enrollment(
        student_id=test_student.id,
        course_id=test_course.id,
        status="active"
    )
    db_session.add(enrollment)
    db_session.commit()
    
    response = client.get("/api/v1/enrollments/my", headers=student_auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert data[0]["course_code"] == test_course.course_code


def test_create_enrollment(client: TestClient, auth_headers, test_student, test_course):
    """Test creating a new enrollment"""
    response = client.post(
        "/api/v1/enrollments/",
        headers=auth_headers,
        json={
            "student_id": test_student.id,
            "course_id": test_course.id,
            "status": "active"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["student_id"] == test_student.id
    assert data["course_id"] == test_course.id


def test_create_enrollment_duplicate(client: TestClient, auth_headers, db_session, test_student, test_course):
    """Test creating duplicate enrollment"""
    # Create first enrollment
    enrollment = Enrollment(
        student_id=test_student.id,
        course_id=test_course.id,
        status="active"
    )
    db_session.add(enrollment)
    db_session.commit()
    
    # Try to create duplicate
    response = client.post(
        "/api/v1/enrollments/",
        headers=auth_headers,
        json={
            "student_id": test_student.id,
            "course_id": test_course.id,
            "status": "active"
        }
    )
    assert response.status_code == 400


def test_update_enrollment(client: TestClient, auth_headers, db_session, test_student, test_course):
    """Test updating an enrollment"""
    # Create enrollment first
    enrollment = Enrollment(
        student_id=test_student.id,
        course_id=test_course.id,
        status="active"
    )
    db_session.add(enrollment)
    db_session.commit()
    db_session.refresh(enrollment)
    
    response = client.put(
        f"/api/v1/enrollments/{enrollment.id}",
        headers=auth_headers,
        json={"status": "completed", "grade": "A"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "completed"
    assert data["grade"] == "A"


def test_delete_enrollment(client: TestClient, auth_headers, db_session, test_student, test_course):
    """Test deleting an enrollment"""
    # Create enrollment first
    enrollment = Enrollment(
        student_id=test_student.id,
        course_id=test_course.id,
        status="active"
    )
    db_session.add(enrollment)
    db_session.commit()
    db_session.refresh(enrollment)
    
    response = client.delete(f"/api/v1/enrollments/{enrollment.id}", headers=auth_headers)
    assert response.status_code == 204
