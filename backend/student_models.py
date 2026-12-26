
from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class EducationLevel(str, Enum):
    HIGH_SCHOOL = "high_school"
    DIPLOMA = "diploma"
    UNDERGRADUATE = "undergraduate"
    POSTGRADUATE = "postgraduate"
    PHD = "phd"
    OTHER = "other"


class AcademicScoreType(str, Enum):
    CGPA = "cgpa"
    PERCENTAGE = "percentage"
    OTHER = "other"


class StudentProfile(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    id: str = Field(..., min_length=1, max_length=100)
    full_name: Optional[str] = Field(default=None, max_length=150)
    country: Optional[str] = Field(default=None, max_length=100)
    state: Optional[str] = Field(default=None, max_length=100)

    education_level: Optional[EducationLevel] = None
    degree: Optional[str] = Field(default=None, max_length=150)
    field_of_study: Optional[str] = Field(default=None, max_length=150)
    institution: Optional[str] = Field(default=None, max_length=200)

    current_year: Optional[int] = Field(default=None, ge=1, le=10)
    graduation_year: Optional[int] = Field(default=None, ge=2000, le=2100)

    academic_score: Optional[float] = Field(default=None, ge=0)
    academic_score_type: Optional[AcademicScoreType] = None

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
