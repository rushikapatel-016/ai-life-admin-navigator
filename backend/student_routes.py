import sqlite3
from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException

from student_models import StudentProfile
from student_repository import (
    create_student_profile,
    get_student_profile,
    update_student_profile,
)

router = APIRouter(
    prefix="/students",
    tags=["Student Profiles"],
)


def serialize_profile(profile: StudentProfile):
    data = profile.model_dump(mode="json")

    now = datetime.now(timezone.utc).isoformat()

    data["created_at"] = now
    data["updated_at"] = now

    return data


@router.post("/", response_model=StudentProfile, status_code=201)
def create_profile(profile: StudentProfile):
    data = serialize_profile(profile)

    try:
        create_student_profile(data)

    except (sqlite3.IntegrityError, ValueError) as error:
        raise HTTPException(
            status_code=409,
            detail="A student profile with this ID already exists.",
        ) from error

    return data


@router.get("/{profile_id}", response_model=StudentProfile)
def read_profile(profile_id: str):
    profile = get_student_profile(profile_id)

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found.",
        )

    return profile


@router.put("/{profile_id}", response_model=StudentProfile)
def update_profile(profile_id: str, profile: StudentProfile):
    existing_profile = get_student_profile(profile_id)

    if not existing_profile:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found.",
        )

    if profile.id != profile_id:
        raise HTTPException(
            status_code=400,
            detail="Profile ID in the URL must match the profile ID in the request.",
        )

    data = profile.model_dump(mode="json")

    data["created_at"] = existing_profile["created_at"]
    data["updated_at"] = datetime.now(timezone.utc).isoformat()

    update_student_profile(data)

    return data


@router.get("/{profile_id}/completeness")
def get_profile_completeness(profile_id: str):
    profile = get_student_profile(profile_id)

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found.",
        )

    required_fields = [
        "country",
        "education_level",
        "degree",
        "field_of_study",
        "current_year",
        "graduation_year",
        "academic_score",
        "academic_score_type",
    ]

    missing_fields = []

    for field in required_fields:
        value = profile.get(field)

        if value is None or value == "":
            missing_fields.append(field)

    total_required_fields = len(required_fields)
    completed_fields = total_required_fields - len(missing_fields)

    completeness_percentage = round(
        (completed_fields / total_required_fields) * 100
    )

    return {
        "profile_id": profile_id,
        "total_required_fields": total_required_fields,
        "completed_fields": completed_fields,
        "missing_fields": missing_fields,
        "completeness_percentage": completeness_percentage,
        "is_complete": len(missing_fields) == 0,
    }