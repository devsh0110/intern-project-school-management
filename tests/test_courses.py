"""
Tests for course endpoints
"""
from fastapi.testclient import TestClient


def test_list_courses(client: TestClient, test_course):
    """Test listing all courses"""
    response = client.get("/api/v1/courses/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert data[0]["course_code"] == test_course.course_code


def test_get_course(client: TestClient, test_course):
    """Test getting a specific course"""
    response = client.get(f"/api/v1/courses/{test_course.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_course.id
    assert data["course_code"] == test_course.course_code


def test_get_course_not_found(client: TestClient):
    """Test getting a non-existent course"""
    response = client.get("/api/v1/courses/99999")
    assert response.status_code == 404


def test_create_course(client: TestClient, auth_headers):
    """Test creating a new course"""
    response = client.post(
        "/api/v1/courses/",
        headers=auth_headers,
        json={
            "course_code": "CS102",
            "name": "Data Structures",
            "description": "Learn data structures",
            "credits": 4,
            "instructor": "Test Instructor"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["course_code"] == "CS102"
    assert data["name"] == "Data Structures"


def test_create_course_unauthorized(client: TestClient):
    """Test creating a course without authentication"""
    response = client.post(
        "/api/v1/courses/",
        json={
            "course_code": "CS102",
            "name": "Data Structures",
            "credits": 3
        }
    )
    assert response.status_code == 401


def test_create_course_duplicate_code(client: TestClient, auth_headers, test_course):
    """Test creating a course with duplicate code"""
    response = client.post(
        "/api/v1/courses/",
        headers=auth_headers,
        json={
            "course_code": test_course.course_code,
            "name": "Different Name",
            "credits": 3
        }
    )
    assert response.status_code == 400


def test_update_course(client: TestClient, auth_headers, test_course):
    """Test updating a course"""
    response = client.put(
        f"/api/v1/courses/{test_course.id}",
        headers=auth_headers,
        json={"name": "Updated Course Name"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Course Name"


def test_update_course_not_found(client: TestClient, auth_headers):
    """Test updating a non-existent course"""
    response = client.put(
        "/api/v1/courses/99999",
        headers=auth_headers,
        json={"name": "Updated Name"}
    )
    assert response.status_code == 404


def test_delete_course(client: TestClient, auth_headers, test_course):
    """Test deleting a course"""
    response = client.delete(f"/api/v1/courses/{test_course.id}", headers=auth_headers)
    assert response.status_code == 204


def test_delete_course_not_found(client: TestClient, auth_headers):
    """Test deleting a non-existent course"""
    response = client.delete("/api/v1/courses/99999", headers=auth_headers)
    assert response.status_code == 404
