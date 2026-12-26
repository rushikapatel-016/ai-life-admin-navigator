
from student_repository import get_student_profile
from opportunity_repository import get_opportunity_by_id


PROFILE_FIELDS_FOR_GUIDANCE = [
    "country",
    "state",
    "education_level",
    "degree",
    "field_of_study",
    "institution",
    "current_year",
    "graduation_year",
    "academic_score",
    "academic_score_type",
]


def identify_missing_profile_information(profile: dict) -> list[str]:
    """
    Identify profile fields that are not provided.

    This is a guidance feature only. It does not determine eligibility.
    """

    missing_fields = []

    for field_name in PROFILE_FIELDS_FOR_GUIDANCE:
        if profile.get(field_name) is None:
            missing_fields.append(field_name)

    return missing_fields


def build_guidance_context(profile: dict, opportunity: dict) -> dict:
    """
    Build a structured context using existing database information.

    No eligibility decision is made here.
    """

    return {
        "student": {
            field_name: profile.get(field_name)
            for field_name in PROFILE_FIELDS_FOR_GUIDANCE
        },
        "opportunity": {
            "id": opportunity.get("id"),
            "title": opportunity.get("title"),
            "provider": opportunity.get("provider"),
            "category": opportunity.get("category"),
            "description": opportunity.get("description"),
            "location": opportunity.get("location"),
            "deadline": opportunity.get("deadline"),
            "eligibility_criteria": opportunity.get(
                "eligibility_criteria",
                [],
            ),
            "funding_amount": opportunity.get("funding_amount"),
            "verification_status": opportunity.get(
                "verification_status",
            ),
            "is_demo": opportunity.get("is_demo", True),
        },
    }


def generate_basic_guidance(context: dict) -> dict:
    """
    Generate deterministic guidance from available information.

    This is the initial provider-independent fallback.
    It is not an LLM response.
    """

    student = context["student"]
    opportunity = context["opportunity"]

    missing_fields = [
        field_name
        for field_name, value in student.items()
        if value is None
    ]

    suggestions = []

    if missing_fields:
        suggestions.append(
            "Complete the missing profile information to improve "
            "personalized guidance."
        )

    if opportunity.get("deadline"):
        suggestions.append(
            f"Review the opportunity deadline: "
            f"{opportunity['deadline']}."
        )
    else:
        suggestions.append(
            "Confirm the application deadline from the official source."
        )

    if opportunity.get("eligibility_criteria"):
        suggestions.append(
            "Review each listed eligibility criterion carefully."
        )
    else:
        suggestions.append(
            "Detailed eligibility criteria are not available in the "
            "catalog. Check the official opportunity source."
        )

    if opportunity.get("is_demo"):
        suggestions.append(
            "This is demo data. Do not treat it as a real opportunity."
        )

    if opportunity.get("verification_status") != "verified":
        suggestions.append(
            "The opportunity is not marked verified. Confirm its "
            "details with the official provider."
        )

    return {
        "opportunity_id": opportunity["id"],
        "opportunity_title": opportunity["title"],
        "guidance_type": "basic_fallback",
        "missing_profile_information": missing_fields,
        "suggestions": suggestions,
        "context": context,
        "disclaimer": (
            "This guidance does not determine or guarantee eligibility. "
            "Eligibility decisions remain with the deterministic "
            "eligibility engine. Verify opportunity details with "
            "the official provider."
        ),
    }


def get_ai_guidance(profile_id: str, opportunity_id: str) -> dict:
    """
    Retrieve existing records and generate grounded guidance.
    """

    profile = get_student_profile(profile_id)

    if not profile:
        raise ValueError("Student profile not found.")

    opportunity = get_opportunity_by_id(opportunity_id)

    if not opportunity:
        raise ValueError("Opportunity not found.")

    context = build_guidance_context(
        profile=profile,
        opportunity=opportunity,
    )

    return generate_basic_guidance(context)
