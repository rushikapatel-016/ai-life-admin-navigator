
from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class ApplicationStatus(str, Enum):
    SAVED = "saved"
    PREPARING = "preparing"
    READY_TO_APPLY = "ready_to_apply"
    SUBMITTED = "submitted"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    WITHDRAWN = "withdrawn"


class ApplicationCreate(BaseModel):
    student_profile_id: str = Field(..., min_length=1)
    opportunity_id: str = Field(..., min_length=1)
    notes: Optional[str] = Field(default=None, max_length=5000)


class ApplicationUpdate(BaseModel):
    status: Optional[ApplicationStatus] = None
    notes: Optional[str] = Field(default=None, max_length=5000)


class ApplicationResponse(BaseModel):
    id: str
    student_profile_id: str
    opportunity_id: str
    status: ApplicationStatus
    notes: Optional[str] = None
    saved_at: datetime
    updated_at: datetime
    submitted_at: Optional[datetime] = None


class ApplicationListItem(ApplicationResponse):
    opportunity_title: str
    opportunity_provider: str
    opportunity_category: str
    opportunity_deadline: Optional[str] = None
