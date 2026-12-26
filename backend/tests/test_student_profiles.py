
from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient

from main import app
import student_routes


client = TestClient(app)


def sample_profile():
    return {
        "id": "student-test-001",
        "full_name": "Test Student",
        "country": "India",
        "state": "Gujarat",
        "education_level": "undergraduate",
        "degree": "Bachelor of Engineering",
        "field_of_study": "Computer Engineering",
        "institution": "Test Engineering College",
        "current_year": 3,
        "graduation_year": 2027,
        "academic_score": 8.5,
        "academic_score_type": "cgpa",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }


def test_create_student_profile(monkeypatch):
    profile = sample_profile()

    def mock_create(data):
        return data

    monkeypatch.setattr(
        student_routes,
        "create_student_profile",
        mock_create,
    )

    response = client.post("/students/", json=profile)

    assert response.status_code == 201
    assert response.json()["id"] == profile["id"]
    assert response.json()["full_name"] == profile["full_name"]


def test_duplicate_student_profile(monkeypatch):
    def mock_create(data):
        raise ValueError("Student profile already exists")

    monkeypatch.setattr(
        student_routes,
        "create_student_profile",
        mock_create,
    )

    response = client.post("/students/", json=sample_profile())

    assert response.status_code == 409


def test_get_student_profile(monkeypatch):
    profile = sample_profile()

    monkeypatch.setattr(
        student_routes,
        "get_student_profile",
        lambda profile_id: profile,
    )

    response = client.get("/students/student-test-001")

    assert response.status_code == 200
    assert response.json()["id"] == "student-test-001"


def test_get_missing_student_profile(monkeypatch):
    monkeypatch.setattr(
        student_routes,
        "get_student_profile",
        lambda profile_id: None,
    )

    response = client.get("/students/nonexistent")

    assert response.status_code == 404


def test_update_student_profile(monkeypatch):
    profile = sample_profile()
    profile["current_year"] = 4
    profile["academic_score"] = 9.0

    monkeypatch.setattr(
        student_routes,
        "get_student_profile",
        lambda profile_id: sample_profile(),
    )

    monkeypatch.setattr(
        student_routes,
        "update_student_profile",
        lambda data: data,
    )

    response = client.put(
        "/students/student-test-001",
        json=profile,
    )

    assert response.status_code == 200
    assert response.json()["current_year"] == 4
    assert response.json()["academic_score"] == 9.0


def test_update_profile_id_mismatch(monkeypatch):
    monkeypatch.setattr(
        student_routes,
        "get_student_profile",
        lambda profile_id: sample_profile(),
    )

    response = client.put(
        "/students/student-test-001",
        json={
            **sample_profile(),
            "id": "different-id",
        },
    )

    assert response.status_code == 400


def test_update_missing_student_profile(monkeypatch):
    monkeypatch.setattr(
        student_routes,
        "get_student_profile",
        lambda profile_id: None,
    )

    response = client.put(
        "/students/nonexistent",
        json=sample_profile(),
    )

    assert response.status_code == 404


def test_profile_completeness_100_percent(monkeypatch):
    monkeypatch.setattr(
        student_routes,
        "get_student_profile",
        lambda profile_id: sample_profile(),
    )

    response = client.get(
        "/students/student-test-001/completeness"
    )

    assert response.status_code == 200
    assert response.json()["completeness_percentage"] == 100
    assert response.json()["is_complete"] is True


def test_profile_completeness_with_missing_fields(monkeypatch):
    profile = sample_profile()
    profile["country"] = None
    profile["degree"] = None

    monkeypatch.setattr(
        student_routes,
        "get_student_profile",
        lambda profile_id: profile,
    )

    response = client.get(
        "/students/student-test-001/completeness"
    )

    assert response.status_code == 200
    assert response.json()["completeness_percentage"] == 75
    assert response.json()["is_complete"] is False


def test_completeness_for_missing_profile(monkeypatch):
    monkeypatch.setattr(
        student_routes,
        "get_student_profile",
        lambda profile_id: None,
    )

    response = client.get(
        "/students/nonexistent/completeness"
    )

    assert response.status_code == 404
