
from fastapi.testclient import TestClient

from main import app
import recommendation_routes


client = TestClient(app)


def sample_student_profile():
    return {
        "id": "student-test-001",
        "full_name": "Demo Student",
        "country": "India",
        "state": "Gujarat",
        "education_level": "undergraduate",
        "degree": "BE",
        "field_of_study": "Computer Engineering",
        "institution": "Demo Engineering College",
        "current_year": 3,
        "graduation_year": 2027,
        "academic_score": 8.7,
        "academic_score_type": "cgpa",
    }


def sample_opportunity():
    return {
        "id": "opportunity-test-001",
        "title": "Computer Engineering Scholarship",
        "provider": "Demo Foundation",
        "category": "scholarship",
        "description": "Demo scholarship for engineering students.",
        "location": "India",
        "deadline": "2027-06-30",
        "eligibility_criteria": [],
        "requirements": {
            "country": {
                "type": "equals",
                "value": "India",
            },
            "academic_score": {
                "type": "minimum",
                "value": 8.0,
            },
        },
        "verification_status": "demo",
        "is_demo": True,
    }


def test_get_recommendations_for_student(monkeypatch):
    profile = sample_student_profile()
    opportunity = sample_opportunity()

    monkeypatch.setattr(
        recommendation_routes,
        "get_student_profile",
        lambda profile_id: profile,
    )

    monkeypatch.setattr(
        recommendation_routes,
        "get_all_opportunities",
        lambda: [opportunity],
    )

    response = client.get(
        "/recommendations/student-test-001"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["profile_id"] == "student-test-001"
    assert data["total_opportunities"] == 1
    assert len(data["recommendations"]) == 1

    recommendation = data["recommendations"][0]

    assert recommendation["opportunity_id"] == opportunity["id"]
    assert recommendation["eligibility_status"] == "Eligible"
    assert recommendation["match_score"] > 0
    assert recommendation["is_demo"] is True

    assert "do not guarantee eligibility" in data["message"]


def test_recommendations_for_missing_student_return_404(
    monkeypatch,
):
    monkeypatch.setattr(
        recommendation_routes,
        "get_student_profile",
        lambda profile_id: None,
    )

    response = client.get(
        "/recommendations/nonexistent-student"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student profile not found."


def test_recommendations_return_empty_list_when_no_opportunities(
    monkeypatch,
):
    profile = sample_student_profile()

    monkeypatch.setattr(
        recommendation_routes,
        "get_student_profile",
        lambda profile_id: profile,
    )

    monkeypatch.setattr(
        recommendation_routes,
        "get_all_opportunities",
        lambda: [],
    )

    response = client.get(
        "/recommendations/student-test-001"
    )

    assert response.status_code == 200
    assert response.json()["total_opportunities"] == 0
    assert response.json()["recommendations"] == []
