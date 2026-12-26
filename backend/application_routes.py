
from fastapi import APIRouter, HTTPException, status

from application_models import ApplicationCreate, ApplicationUpdate
from application_service import (
    save_opportunity_for_student,
    list_student_applications,
    update_application_details,
    remove_application,
)

router = APIRouter(
    prefix="/applications",
    tags=["Application Tracking"],
)


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_application_route(application: ApplicationCreate):
    try:
        return save_opportunity_for_student(
            student_profile_id=application.student_profile_id,
            opportunity_id=application.opportunity_id,
            notes=application.notes,
        )

    except ValueError as error:
        message = str(error)

        if "already being tracked" in message:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=message,
            )

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=message,
        )


@router.get("/student/{student_profile_id}")
def get_student_applications_route(student_profile_id: str):
    try:
        return list_student_applications(student_profile_id)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )


@router.put("/{application_id}")
def update_application_route(
    application_id: str,
    application: ApplicationUpdate,
):
    try:
        return update_application_details(
            application_id=application_id,
            status=application.status.value
            if application.status
            else None,
            notes=application.notes,
        )

    except ValueError as error:
        message = str(error)

        if "Invalid application status" in message:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=message,
            )

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=message,
        )


@router.delete("/{application_id}")
def delete_application_route(application_id: str):
    try:
        remove_application(application_id)

        return {
            "message": "Application tracking record deleted successfully."
        }

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )
