
from student_models import StudentProfile
from recommendation_service import (
    generate_recommendation,
    generate_recommendations,
)


def create_test_profile():
    return StudentProfile(
        id="student-001",
        country="India",
        state="Gujarat",
        education_level="undergraduate",
        degree="BE",
        field_of_study="Computer Engineering",
        institution="Demo Engineering College",
        current_year=3,
        graduation_year=2027,
        academic_score=8.7,
        academic_score_type="cgpa",
    )


def create_test_opportunity():
    return {
        "id": "opportunity-001",
        "title": "Computer Engineering Student Scholarship",
        "provider": "Demo Education Foundation",
        "category": "scholarship",
        "description": (
            "A demo scholarship for Computer Engineering "
            "undergraduate students in India."
        ),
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


def test_recommendation_returns_match_and_eligibility():
    profile = create_test_profile()
    opportunity = create_test_opportunity()

    result = generate_recommendation(
        profile=profile,
        opportunity=opportunity,
    )

    assert result["profile_id"] == profile.id
    assert result["opportunity_id"] == opportunity["id"]
    assert result["match_score"] > 0
    assert result["eligibility_status"] == "Eligible"
    assert result["match_explanations"]
    assert result["profile_completeness"]["is_complete"] is True
    assert result["readiness_suggestions"]
    assert result["is_demo"] is True


def test_recommendation_needs_information_for_missing_requirement():
    profile = create_test_profile()
    profile.current_year = None

    opportunity = create_test_opportunity()
    opportunity["requirements"] = {
        "current_year": {
            "type": "minimum",
            "value": 3,
        }
    }

    result = generate_recommendation(
        profile=profile,
        opportunity=opportunity,
    )

    assert result["eligibility_status"] == "Needs Information"
    assert result["eligibility_details"]["missing_information"]
    assert any(
        "current_year" in suggestion
        for suggestion in result["readiness_suggestions"]
    )


def test_recommendation_without_structured_requirements_is_uncertain():
    profile = create_test_profile()
    opportunity = create_test_opportunity()

    opportunity.pop("requirements")

    result = generate_recommendation(
        profile=profile,
        opportunity=opportunity,
    )

    assert result["eligibility_status"] == "Uncertain"
    assert result["eligibility_details"]["total_requirements"] == 0


def test_recommendations_are_sorted_by_match_score():
    profile = create_test_profile()

    matching_opportunity = create_test_opportunity()

    unrelated_opportunity = create_test_opportunity()
    unrelated_opportunity["id"] = "opportunity-002"
    unrelated_opportunity["title"] = "General Arts Program"
    unrelated_opportunity["description"] = (
        "A demo educational program for arts students."
    )
    unrelated_opportunity["location"] = "Other Country"
    unrelated_opportunity["requirements"] = {}

    results = generate_recommendations(
        profile=profile,
        opportunities=[
            unrelated_opportunity,
            matching_opportunity,
        ],
    )

    assert len(results) == 2
    assert results[0]["match_score"] >= results[1]["match_score"]
    assert results[0]["opportunity_id"] == matching_opportunity["id"]
