
from datetime import datetime, timezone
from uuid import uuid4

from application_repository import (
    APPLICATION_STATUSES,
    create_application,
    get_application_by_id,
    get_applications_by_student,
    update_application,
    delete_application,
)
from student_repository import get_student_profile
from opportunity_repository import get_opportunity_by_id


def get_current_timestamp():
    return datetime.now(timezone.utc).isoformat()


def save_opportunity_for_student(
    student_profile_id: str,
    opportunity_id: str,
    notes: str | None = None,
):
    student = get_student_profile(student_profile_id)

    if not student:
        raise ValueError("Student profile not found.")

    opportunity = get_opportunity_by_id(opportunity_id)

    if not opportunity:
        raise ValueError("Opportunity not found.")

    existing_applications = get_applications_by_student(
        student_profile_id
    )

    for application in existing_applications:
        if application["opportunity_id"] == opportunity_id:
            raise ValueError(
                "This opportunity is already being tracked."
            )

    timestamp = get_current_timestamp()

    application = {
        "id": str(uuid4()),
        "student_profile_id": student_profile_id,
        "opportunity_id": opportunity_id,
        "status": "saved",
        "notes": notes,
        "saved_at": timestamp,
        "updated_at": timestamp,
        "submitted_at": None,
    }

    create_application(application)

    return get_application_by_id(application["id"])


def list_student_applications(student_profile_id: str):
    student = get_student_profile(student_profile_id)

    if not student:
        raise ValueError("Student profile not found.")

    return get_applications_by_student(student_profile_id)


def update_application_details(
    application_id: str,
    status: str | None = None,
    notes: str | None = None,
):
    application = get_application_by_id(application_id)

    if not application:
        raise ValueError("Application tracking record not found.")

    if status is not None and status not in APPLICATION_STATUSES:
        raise ValueError("Invalid application status.")

    if status is not None:
        application["status"] = status

    if notes is not None:
        application["notes"] = notes

    if application["status"] == "submitted":
        if not application.get("submitted_at"):
            application["submitted_at"] = get_current_timestamp()
    elif application["status"] != "accepted":
        application["submitted_at"] = None

    application["updated_at"] = get_current_timestamp()

    update_application(application)

    return get_application_by_id(application_id)


def remove_application(application_id: str):
    application = get_application_by_id(application_id)

    if not application:
        raise ValueError("Application tracking record not found.")

    return delete_application(application_id)
