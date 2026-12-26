
from student_models import StudentProfile


REQUIRED_PROFILE_FIELDS = [
    "country",
    "education_level",
    "degree",
    "field_of_study",
    "current_year",
    "graduation_year",
    "academic_score",
    "academic_score_type",
]


def calculate_profile_completeness(profile: StudentProfile):
    missing_fields = []

    for field in REQUIRED_PROFILE_FIELDS:
        value = getattr(profile, field)

        if value is None or value == "":
            missing_fields.append(field)

    total_fields = len(REQUIRED_PROFILE_FIELDS)
    completed_fields = total_fields - len(missing_fields)

    percentage = round(
        (completed_fields / total_fields) * 100,
        2,
    )

    return {
        "profile_id": profile.id,
        "total_required_fields": total_fields,
        "completed_fields": completed_fields,
        "missing_fields": missing_fields,
        "completeness_percentage": percentage,
        "is_complete": len(missing_fields) == 0,
    }
