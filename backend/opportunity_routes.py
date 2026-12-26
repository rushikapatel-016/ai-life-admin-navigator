from fastapi import APIRouter, HTTPException

from opportunity_repository import (
    get_all_opportunities,
    get_opportunity_by_id,
)

from source_freshness_service import get_freshness_state


router = APIRouter(
    prefix="/opportunities",
    tags=["Opportunities"],
)


@router.get("/")
def list_opportunities(category: str = "", search: str = ""):
    opportunities = get_all_opportunities()

    if category:
        opportunities = [
            opportunity
            for opportunity in opportunities
            if opportunity.get("category", "").lower() == category.lower()
        ]

    if search:
        search_text = search.lower()

        opportunities = [
            opportunity
            for opportunity in opportunities
            if search_text in opportunity.get("title", "").lower()
            or search_text in opportunity.get("description", "").lower()
            or search_text in opportunity.get("provider", "").lower()
        ]

    return opportunities


@router.get("/{opportunity_id}/freshness")
def read_opportunity_freshness(opportunity_id: str):
    try:
        return get_freshness_state(opportunity_id)

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error),
        )


@router.get("/{opportunity_id}")
def read_opportunity(opportunity_id: str):
    opportunity = get_opportunity_by_id(opportunity_id)

    if not opportunity:
        raise HTTPException(
            status_code=404,
            detail="Opportunity not found.",
        )

    return opportunity
