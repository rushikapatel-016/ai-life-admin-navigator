
from student_models import StudentProfile
from eligibility_engine import evaluate_eligibility


# Demo student profile
student = StudentProfile(
    id="student-demo-001",
    full_name="Demo Student",
    country="India",
    state="Gujarat",
    education_level="undergraduate",
    degree="Bachelor of Engineering",
    field_of_study="Computer Engineering",
    institution="Demo Engineering College",
    current_year=4,
    graduation_year=2027,
    academic_score=9.0,
    academic_score_type="cgpa",
)


# Test 1: Student satisfies all requirements
requirements = {
    "country": {
        "type": "equals",
        "value": "India",
    },
    "education_level": {
        "type": "equals",
        "value": "undergraduate",
    },
    "current_year": {
        "type": "minimum",
        "value": 3,
    },
    "academic_score": {
        "type": "minimum",
        "value": 8.0,
    },
}


result = evaluate_eligibility(student, requirements)

print("\nTEST 1: Eligible Student")
print(result)

assert result["eligibility_status"] == "Eligible"


# Test 2: Student fails a mandatory requirement
requirements = {
    "country": {
        "type": "equals",
        "value": "USA",
    },
}

result = evaluate_eligibility(student, requirements)

print("\nTEST 2: Ineligible Student")
print(result)

assert result["eligibility_status"] == "Ineligible"


# Test 3: Student profile has missing information
student_with_missing_info = student.model_copy(
    update={"country": None}
)

requirements = {
    "country": {
        "type": "equals",
        "value": "India",
    },
}

result = evaluate_eligibility(
    student_with_missing_info,
    requirements,
)

print("\nTEST 3: Missing Information")
print(result)

assert result["eligibility_status"] == "Needs Information"


print("\nAll 3 eligibility tests passed successfully!")
