from fastapi import APIRouter, HTTPException

from source_registry import (
    SOURCE_REGISTRY,
    get_registered_source,
)


router = APIRouter(
    prefix="/sources",
    tags=["Local Data Source Registry"],
)


@router.get("/")
def list_sources():
    sources = []

    for source in SOURCE_REGISTRY.values():
        sources.append({
            "source_id": source.source_id,
            "source_name": source.source_name,
            "collection_method": source.collection_method,
            "notes": source.notes,
        })

    return {
        "total_sources": len(sources),
        "sources": sources,
    }


@router.get("/{source_id}")
def get_source_details(source_id: str):
    source = get_registered_source(source_id)

    if source is None:
        raise HTTPException(
            status_code=404,
            detail="Local data source not found.",
        )

    return {
        "source_id": source.source_id,
        "source_name": source.source_name,
        "collection_method": source.collection_method,
        "notes": source.notes,
    }