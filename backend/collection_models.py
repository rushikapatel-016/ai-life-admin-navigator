
from datetime import date
from typing import Optional

from pydantic import BaseModel, Field, HttpUrl


class CollectedOpportunity(BaseModel):
    source_id: str = Field(..., min_length=2, max_length=100)

    external_record_id: str = Field(
        ...,
        min_length=1,
        max_length=200,
    )

    title: str = Field(..., min_length=3, max_length=200)

    provider: str = Field(..., min_length=2, max_length=200)

    category: str

    description: str = Field(..., min_length=10)

    location: Optional[str] = None

    deadline: Optional[date] = None

    source_url: HttpUrl

    application_url: Optional[HttpUrl] = None

    eligibility_criteria: list[str] = Field(
        default_factory=list
    )

    funding_amount: Optional[str] = None

    source_last_updated: Optional[date] = None


class CollectionResult(BaseModel):
    source_id: str

    records_received: int = 0

    records_accepted: int = 0

    records_rejected: int = 0

    records_duplicate: int = 0

    message: str = Field(
        default="Collection completed."
    )

    errors: list[str] = Field(
        default_factory=list
    )
