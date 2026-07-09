"""
Tests for student endpoints
"""
from fastapi.testclient import TestClient


def test_list_students(client: TestClient, auth_headers, test_student):
    """Test listing all students"""
    response = client.get("/api/v1/students/", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert data[0]["student_id"] == test_student.student_id


def test_get_student(client: TestClient, auth_headers, test_student):
    """Test getting a specific student"""
    response = client.get(f"/api/v1/students/{test_student.id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_student.id
    assert data["student_id"] == test_student.student_id


def test_get_student_not_found(client: TestClient, auth_headers):
    """Test getting a non-existent student"""
    response = client.get("/api/v1/students/99999", headers=auth_headers)
    assert response.status_code == 404


def test_get_my_student_profile(client: TestClient, student_auth_headers, test_student):
    """Test getting current user's student profile"""
    response = client.get("/api/v1/students/me", headers=student_auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["student_id"] == test_student.student_id


def test_get_my_profile_not_student(client: TestClient, auth_headers):
    """Test getting profile when user is not a student"""
    response = client.get("/api/v1/students/me", headers=auth_headers)
    assert response.status_code == 403


def test_create_student(client: TestClient, auth_headers, test_user):
    """Test creating a new student"""
    response = client.post(
        "/api/v1/students/",
        headers=auth_headers,
        json={
            "user_id": test_user.id,
            "student_id": "STU002",
            "phone": "555-5678",
            "address": "456 Test St"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["student_id"] == "STU002"


def test_create_student_duplicate_id(client: TestClient, auth_headers, test_user, test_student):
    """Test creating a student with duplicate student ID"""
    response = client.post(
        "/api/v1/students/",
        headers=auth_headers,
        json={
            "user_id": test_user.id,
            "student_id": test_student.student_id,  # Duplicate
            "phone": "555-5678"
        }
    )
    assert response.status_code == 400


def test_update_student(client: TestClient, auth_headers, test_student):
    """Test updating a student"""
    response = client.put(
        f"/api/v1/students/{test_student.id}",
        headers=auth_headers,
        json={"phone": "555-9999"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["phone"] == "555-9999"


def test_update_student_not_found(client: TestClient, auth_headers):
    """Test updating a non-existent student"""
    response = client.put(
        "/api/v1/students/99999",
        headers=auth_headers,
        json={"phone": "555-9999"}
    )
    assert response.status_code == 404


def test_delete_student(client: TestClient, auth_headers, test_student):
    """Test deleting a student"""
    response = client.delete(f"/api/v1/students/{test_student.id}", headers=auth_headers)
    assert response.status_code == 204


def test_delete_student_not_found(client: TestClient, auth_headers):
    """Test deleting a non-existent student"""
    response = client.delete("/api/v1/students/99999", headers=auth_headers)
    assert response.status_code == 404
