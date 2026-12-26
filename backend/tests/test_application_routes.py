
from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient

from main import app
import application_routes


client = TestClient(app)


def sample_application():
    timestamp = datetime.now(timezone.utc).isoformat()

    return {
        "id": "application-test-001",
        "student_profile_id": "student-test-001",
        "opportunity_id": "opportunity-test-001",
        "status": "saved",
        "notes": "Testing application tracking",
        "saved_at": timestamp,
        "updated_at": timestamp,
        "submitted_at": None,
    }


def test_create_application(monkeypatch):
    application = sample_application()

    monkeypatch.setattr(
        application_routes,
        "save_opportunity_for_student",
        lambda **kwargs: application,
    )

    response = client.post(
        "/applications/",
        json={
            "student_profile_id": "student-test-001",
            "opportunity_id": "opportunity-test-001",
            "notes": "Testing application tracking",
        },
    )

    assert response.status_code == 201
    assert response.json()["id"] == application["id"]
    assert response.json()["status"] == "saved"


def test_duplicate_application_returns_409(monkeypatch):
    def mock_save(**kwargs):
        raise ValueError(
            "This opportunity is already being tracked."
        )

    monkeypatch.setattr(
        application_routes,
        "save_opportunity_for_student",
        mock_save,
    )

    response = client.post(
        "/applications/",
        json={
            "student_profile_id": "student-test-001",
            "opportunity_id": "opportunity-test-001",
            "notes": "Duplicate test",
        },
    )

    assert response.status_code == 409


@pytest.mark.parametrize(
    "error_message",
    [
        "Student profile not found.",
        "Opportunity not found.",
    ],
)
def test_create_application_with_missing_records(
    monkeypatch,
    error_message,
):
    def mock_save(**kwargs):
        raise ValueError(error_message)

    monkeypatch.setattr(
        application_routes,
        "save_opportunity_for_student",
        mock_save,
    )

    response = client.post(
        "/applications/",
        json={
            "student_profile_id": "nonexistent-student",
            "opportunity_id": "nonexistent-opportunity",
            "notes": None,
        },
    )

    assert response.status_code == 404


def test_get_student_applications(monkeypatch):
    application = sample_application()

    monkeypatch.setattr(
        application_routes,
        "list_student_applications",
        lambda student_profile_id: [application],
    )

    response = client.get(
        "/applications/student/student-test-001"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["id"] == application["id"]


def test_get_applications_for_missing_student(monkeypatch):
    def mock_list(student_profile_id):
        raise ValueError("Student profile not found.")

    monkeypatch.setattr(
        application_routes,
        "list_student_applications",
        mock_list,
    )

    response = client.get(
        "/applications/student/nonexistent"
    )

    assert response.status_code == 404


def test_update_application(monkeypatch):
    application = sample_application()
    application["status"] = "preparing"
    application["notes"] = "Preparing documents"

    monkeypatch.setattr(
        application_routes,
        "update_application_details",
        lambda **kwargs: application,
    )

    response = client.put(
        "/applications/application-test-001",
        json={
            "status": "preparing",
            "notes": "Preparing documents",
        },
    )

    assert response.status_code == 200
    assert response.json()["status"] == "preparing"
    assert response.json()["notes"] == "Preparing documents"


def test_update_application_to_submitted(monkeypatch):
    application = sample_application()
    application["status"] = "submitted"
    application["submitted_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    monkeypatch.setattr(
        application_routes,
        "update_application_details",
        lambda **kwargs: application,
    )

    response = client.put(
        "/applications/application-test-001",
        json={
            "status": "submitted",
            "notes": "Application submitted",
        },
    )

    assert response.status_code == 200
    assert response.json()["status"] == "submitted"
    assert response.json()["submitted_at"] is not None


def test_update_application_with_invalid_status():
    response = client.put(
        "/applications/application-test-001",
        json={
            "status": "invalid_status",
            "notes": "Invalid status test",
        },
    )

    assert response.status_code == 422


def test_update_missing_application(monkeypatch):
    def mock_update(**kwargs):
        raise ValueError(
            "Application tracking record not found."
        )

    monkeypatch.setattr(
        application_routes,
        "update_application_details",
        mock_update,
    )

    response = client.put(
        "/applications/nonexistent",
        json={
            "status": "preparing",
            "notes": "Test",
        },
    )

    assert response.status_code == 404


def test_delete_application(monkeypatch):
    monkeypatch.setattr(
        application_routes,
        "remove_application",
        lambda application_id: None,
    )

    response = client.delete(
        "/applications/application-test-001"
    )

    assert response.status_code == 200
    assert (
        response.json()["message"]
        == "Application tracking record deleted successfully."
    )


def test_delete_missing_application(monkeypatch):
    def mock_delete(application_id):
        raise ValueError(
            "Application tracking record not found."
        )

    monkeypatch.setattr(
        application_routes,
        "remove_application",
        mock_delete,
    )

    response = client.delete(
        "/applications/nonexistent"
    )

    assert response.status_code == 404
