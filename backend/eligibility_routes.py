
from fastapi import APIRouter, HTTPException

from student_models import StudentProfile
from student_repository import get_student_profile
from opportunity_repository import get_opportunity_by_id
from eligibility_engine import evaluate_eligibility


router = APIRouter(
    prefix="/eligibility",
    tags=["Eligibility"],
)


@router.post("/{profile_id}/{opportunity_id}")
def check_eligibility(profile_id: str, opportunity_id: str):

    # Retrieve student profile
    profile_data = get_student_profile(profile_id)

    if not profile_data:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found.",
        )

    profile = StudentProfile(**profile_data)

    # Retrieve opportunity from the SQLite catalog
    opportunity = get_opportunity_by_id(opportunity_id)

    if not opportunity:
        raise HTTPException(
            status_code=404,
            detail="Opportunity not found.",
        )

    # Only structured requirements can be evaluated reliably.
    requirements = opportunity.get("requirements", {})

    if not isinstance(requirements, dict) or not requirements:
        return {
            "profile_id": profile_id,
            "opportunity_id": opportunity["id"],
            "opportunity_title": opportunity["title"],
            "eligibility_status": "Uncertain",
            "status": "Uncertain",
            "message": (
                "This opportunity does not yet have structured eligibility "
                "requirements. Eligibility cannot be reliably determined."
            ),
            "requirement_results": [],
            "failed_requirements": [],
            "missing_information": [],
            "uncertain_requirements": [
                "Structured eligibility requirements are unavailable."
            ],
        }

    # Convert structured requirements into engine format
    formatted_requirements = {}

    for field_name, value in requirements.items():
        if isinstance(value, dict):
            formatted_requirements[field_name] = value
        else:
            formatted_requirements[field_name] = {
                "type": "equals",
                "value": value,
            }

    # Evaluate eligibility
    result = evaluate_eligibility(
        profile=profile,
        requirements=formatted_requirements,
    )

    # Add opportunity details
    result["opportunity_id"] = opportunity["id"]
    result["opportunity_title"] = opportunity["title"]

    return result
