from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from collection_service import collect_opportunities
from source_registry import get_registered_source


router = APIRouter(
    prefix="/collection",
    tags=["Opportunity Collection"],
)


class CollectionRequest(BaseModel):
    source_id: str = Field(
        ...,
        min_length=2,
        max_length=100,
    )
    records: list[dict] = Field(
        ...,
        max_length=500,
    )


@router.post("/run")
def run_collection(request: CollectionRequest):
    source = get_registered_source(request.source_id)

    if source is None:
        raise HTTPException(
            status_code=404,
            detail="Local data source is not registered.",
        )

    try:
        return collect_opportunities(
            source_id=request.source_id,
            records=request.records,
        )
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Collection failed: {error}",
        )