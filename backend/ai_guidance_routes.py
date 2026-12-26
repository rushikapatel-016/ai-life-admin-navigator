
from fastapi import APIRouter, HTTPException

from ai_guidance_service import get_ai_guidance


router = APIRouter(
    prefix="/ai-guidance",
    tags=["AI Guidance"],
)


@router.get("/{profile_id}/{opportunity_id}")
def generate_opportunity_guidance(
    profile_id: str,
    opportunity_id: str,
):
    try:
        return get_ai_guidance(
            profile_id=profile_id,
            opportunity_id=opportunity_id,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )
