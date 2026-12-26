
from student_models import StudentProfile
from eligibility_engine import evaluate_eligibility


def create_test_profile(**overrides):
    data = {
        "id": "test-student-001",
        "country": "India",
        "education_level": "undergraduate",
        "degree": "Bachelor of Engineering",
        "field_of_study": "Computer Engineering",
        "current_year": 4,
        "graduation_year": 2027,
        "academic_score": 9.0,
        "academic_score_type": "cgpa",
    }

    data.update(overrides)

    return StudentProfile(**data)


def test_all_requirements_satisfied():
    profile = create_test_profile()

    requirements = {
        "country": {"type": "equals", "value": "India"},
        "education_level": {
            "type": "equals",
            "value": "undergraduate",
        },
        "field_of_study": {
            "type": "equals",
            "value": "technology",
        },
        "academic_score": {"type": "minimum", "value": 8.0},
    }

    result = evaluate_eligibility(profile, requirements)

    assert result["eligibility_status"] == "Eligible"
    assert result["failed_requirements"] == []


def test_mandatory_requirement_failed():
    profile = create_test_profile()

    requirements = {
        "country": {"type": "equals", "value": "USA"},
    }

    result = evaluate_eligibility(profile, requirements)

    assert result["eligibility_status"] == "Ineligible"
    assert len(result["failed_requirements"]) == 1


def test_missing_profile_information():
    profile = create_test_profile(country=None)

    requirements = {
        "country": {"type": "equals", "value": "India"},
    }

    result = evaluate_eligibility(profile, requirements)

    assert result["eligibility_status"] == "Needs Information"
    assert len(result["missing_information"]) == 1


def test_unsupported_requirement_field():
    profile = create_test_profile()

    requirements = {
        "age": {"type": "minimum", "value": 18},
    }

    result = evaluate_eligibility(profile, requirements)

    assert result["eligibility_status"] == "Uncertain"
    assert len(result["uncertain_requirements"]) == 1


def test_mixed_failed_and_missing_requirements():
    profile = create_test_profile(country=None)

    requirements = {
        "education_level": {
            "type": "equals",
            "value": "phd",
        },
        "country": {
            "type": "equals",
            "value": "India",
        },
    }

    result = evaluate_eligibility(profile, requirements)

    assert result["eligibility_status"] == "Ineligible"
    assert len(result["failed_requirements"]) == 1
    assert len(result["missing_information"]) == 1


def test_multiple_requirements_evaluated():
    profile = create_test_profile()

    requirements = {
        "country": {"type": "equals", "value": "India"},
        "education_level": {
            "type": "equals",
            "value": "undergraduate",
        },
        "field_of_study": {
            "type": "equals",
            "value": "technology",
        },
        "academic_score": {"type": "minimum", "value": 8.0},
    }

    result = evaluate_eligibility(profile, requirements)

    assert result["total_requirements"] == 4
    assert len(result["requirement_results"]) == 4


if __name__ == "__main__":
    test_all_requirements_satisfied()
    test_mandatory_requirement_failed()
    test_missing_profile_information()
    test_unsupported_requirement_field()
    test_mixed_failed_and_missing_requirements()
    test_multiple_requirements_evaluated()

    print("All 6 comprehensive eligibility tests passed successfully!")
