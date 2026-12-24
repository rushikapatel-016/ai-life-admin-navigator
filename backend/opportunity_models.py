
from datetime import date
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, HttpUrl


class OpportunityCategory(str, Enum):
    SCHOLARSHIP = "scholarship"
    INTERNSHIP = "internship"
    GRANT = "grant"
    COMPETITION = "competition"
    EDUCATIONAL_PROGRAM = "educational_program"


class VerificationStatus(str, Enum):
    DEMO = "demo"
    VERIFIED = "verified"
    NEEDS_REVIEW = "needs_review"
    EXPIRED = "expired"


class Opportunity(BaseModel):
    id: str = Field(..., min_length=1)
    title: str = Field(..., min_length=3, max_length=200)
    provider: str = Field(..., min_length=2, max_length=200)
    category: OpportunityCategory
    description: str = Field(..., min_length=10)
    location: Optional[str] = None
    deadline: Optional[date] = None
    source_url: Optional[HttpUrl] = None
    eligibility_criteria: list[str] = Field(default_factory=list)
    funding_amount: Optional[str] = None
    verification_status: VerificationStatus = VerificationStatus.NEEDS_REVIEW
    is_demo: bool = True
