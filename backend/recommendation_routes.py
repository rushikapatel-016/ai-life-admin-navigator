
from fastapi import APIRouter, HTTPException

from student_models import StudentProfile
from student_repository import get_student_profile
from opportunity_repository import get_all_opportunities
from recommendation_service import generate_recommendations


router = APIRouter(
    prefix="/recommendations",
    tags=["Personalized Recommendations"],
)


@router.get("/{profile_id}")
def read_recommendations(profile_id: str):

    profile_data = get_student_profile(profile_id)

    if not profile_data:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found.",
        )

    profile = StudentProfile(**profile_data)

    opportunities = get_all_opportunities()

    recommendations = generate_recommendations(
        profile=profile,
        opportunities=opportunities,
    )

    return {
        "profile_id": profile_id,
        "total_opportunities": len(recommendations),
        "recommendations": recommendations,
        "message": (
            "Recommendations are ranked using explainable rules. "
            "Match scores do not guarantee eligibility."
        ),
    }
