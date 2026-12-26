
from fastapi.testclient import TestClient

import ai_guidance_routes
import ai_guidance_service
from main import app


client = TestClient(app)


def sample_profile():
    return {
        "id": "student-test-001",
        "country": "India",
        "state": "Gujarat",
        "education_level": "undergraduate",
        "degree": "BE",
        "field_of_study": "Computer Engineering",
        "institution": "Test Engineering College",
        "current_year": 4,
        "graduation_year": 2027,
        "academic_score": 9.0,
        "academic_score_type": "CGPA",
    }


def sample_opportunity():
    return {
        "id": "opportunity-test-001",
        "title": "Test Undergraduate Scholarship",
        "provider": "Test Foundation",
        "category": "scholarship",
        "description": "A test scholarship opportunity.",
        "location": "India",
        "deadline": "2027-03-31",
        "eligibility_criteria": ["Must be an undergraduate student"],
        "funding_amount": "Test funding",
        "verification_status": "unverified",
        "is_demo": True,
    }


def test_identify_missing_profile_information():
    profile = sample_profile()
    profile["institution"] = None
    profile["academic_score"] = None

    missing_fields = (
        ai_guidance_service.identify_missing_profile_information(profile)
    )

    assert "institution" in missing_fields
    assert "academic_score" in missing_fields
    assert "country" not in missing_fields


def test_basic_guidance_contains_grounded_suggestions():
    context = ai_guidance_service.build_guidance_context(
        sample_profile(),
        sample_opportunity(),
    )

    guidance = ai_guidance_service.generate_basic_guidance(context)

    assert guidance["opportunity_id"] == "opportunity-test-001"
    assert guidance["opportunity_title"] == "Test Undergraduate Scholarship"
    assert guidance["guidance_type"] == "basic_fallback"
    assert guidance["missing_profile_information"] == []

    suggestions = " ".join(guidance["suggestions"])

    assert "2027-03-31" in suggestions
    assert "demo data" in suggestions.lower()
    assert "not marked verified" in suggestions.lower()

    assert "does not determine or guarantee eligibility" in (
        guidance["disclaimer"]
    )


def test_guidance_identifies_missing_profile_information():
    profile = sample_profile()
    profile["institution"] = None

    context = ai_guidance_service.build_guidance_context(
        profile,
        sample_opportunity(),
    )

    guidance = ai_guidance_service.generate_basic_guidance(context)

    assert "institution" in guidance["missing_profile_information"]
    assert any(
        "missing profile information" in suggestion.lower()
        for suggestion in guidance["suggestions"]
    )


def test_get_ai_guidance_returns_guidance(monkeypatch):
    monkeypatch.setattr(
        ai_guidance_service,
        "get_student_profile",
        lambda profile_id: sample_profile(),
    )

    monkeypatch.setattr(
        ai_guidance_service,
        "get_opportunity_by_id",
        lambda opportunity_id: sample_opportunity(),
    )

    guidance = ai_guidance_service.get_ai_guidance(
        "student-test-001",
        "opportunity-test-001",
    )

    assert guidance["guidance_type"] == "basic_fallback"
    assert guidance["opportunity_id"] == "opportunity-test-001"
    assert guidance["suggestions"]


def test_get_ai_guidance_missing_profile(monkeypatch):
    monkeypatch.setattr(
        ai_guidance_service,
        "get_student_profile",
        lambda profile_id: None,
    )

    guidance_opportunity_lookup_called = False

    def fake_get_opportunity(opportunity_id):
        nonlocal guidance_opportunity_lookup_called
        guidance_opportunity_lookup_called = True
        return sample_opportunity()

    monkeypatch.setattr(
        ai_guidance_service,
        "get_opportunity_by_id",
        fake_get_opportunity,
    )

    try:
        ai_guidance_service.get_ai_guidance(
            "missing-student",
            "opportunity-test-001",
        )
        assert False, "Expected ValueError for missing student profile."
    except ValueError as error:
        assert str(error) == "Student profile not found."

    assert guidance_opportunity_lookup_called is False


def test_get_ai_guidance_missing_opportunity(monkeypatch):
    monkeypatch.setattr(
        ai_guidance_service,
        "get_student_profile",
        lambda profile_id: sample_profile(),
    )

    monkeypatch.setattr(
        ai_guidance_service,
        "get_opportunity_by_id",
        lambda opportunity_id: None,
    )

    try:
        ai_guidance_service.get_ai_guidance(
            "student-test-001",
            "missing-opportunity",
        )
        assert False, "Expected ValueError for missing opportunity."
    except ValueError as error:
        assert str(error) == "Opportunity not found."


def test_guidance_route_returns_404_for_missing_profile(monkeypatch):
    def fake_guidance(profile_id, opportunity_id):
        raise ValueError("Student profile not found.")

    monkeypatch.setattr(
        ai_guidance_routes,
        "get_ai_guidance",
        fake_guidance,
    )

    response = client.get(
        "/ai-guidance/missing-student/opportunity-test-001"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student profile not found."


def test_guidance_route_returns_404_for_missing_opportunity(monkeypatch):
    def fake_guidance(profile_id, opportunity_id):
        raise ValueError("Opportunity not found.")

    monkeypatch.setattr(
        ai_guidance_routes,
        "get_ai_guidance",
        fake_guidance,
    )

    response = client.get(
        "/ai-guidance/student-test-001/missing-opportunity"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Opportunity not found."
