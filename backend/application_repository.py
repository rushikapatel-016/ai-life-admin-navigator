
from database import get_connection


APPLICATION_STATUSES = {
    "saved",
    "preparing",
    "ready_to_apply",
    "submitted",
    "accepted",
    "rejected",
    "withdrawn",
}


def initialize_application_table():
    connection = get_connection()

    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS applications (
                id TEXT PRIMARY KEY,
                student_profile_id TEXT NOT NULL,
                opportunity_id TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'saved'
                    CHECK (
                        status IN (
                            'saved',
                            'preparing',
                            'ready_to_apply',
                            'submitted',
                            'accepted',
                            'rejected',
                            'withdrawn'
                        )
                    ),
                notes TEXT,
                saved_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                submitted_at TEXT,
                UNIQUE (student_profile_id, opportunity_id),
                FOREIGN KEY (student_profile_id)
                    REFERENCES student_profiles(id),
                FOREIGN KEY (opportunity_id)
                    REFERENCES opportunities(id)
            )
            """
        )

        connection.execute(
            """
            CREATE INDEX IF NOT EXISTS
            idx_applications_student
            ON applications(student_profile_id)
            """
        )

        connection.commit()

    finally:
        connection.close()


def create_application(application: dict):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO applications (
                id,
                student_profile_id,
                opportunity_id,
                status,
                notes,
                saved_at,
                updated_at,
                submitted_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                application["id"],
                application["student_profile_id"],
                application["opportunity_id"],
                application.get("status", "saved"),
                application.get("notes"),
                application["saved_at"],
                application["updated_at"],
                application.get("submitted_at"),
            ),
        )

        connection.commit()

    finally:
        connection.close()


def get_application_by_id(application_id: str):
    connection = get_connection()

    try:
        row = connection.execute(
            """
            SELECT *
            FROM applications
            WHERE id = ?
            """,
            (application_id,),
        ).fetchone()

        return dict(row) if row else None

    finally:
        connection.close()


def get_applications_by_student(student_profile_id: str):
    connection = get_connection()

    try:
        rows = connection.execute(
            """
            SELECT
                applications.*,
                opportunities.title AS opportunity_title,
                opportunities.provider AS opportunity_provider,
                opportunities.category AS opportunity_category,
                opportunities.deadline AS opportunity_deadline
            FROM applications
            JOIN opportunities
                ON applications.opportunity_id = opportunities.id
            WHERE applications.student_profile_id = ?
            ORDER BY applications.updated_at DESC
            """,
            (student_profile_id,),
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()


def update_application(application: dict):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE applications
            SET
                status = ?,
                notes = ?,
                updated_at = ?,
                submitted_at = ?
            WHERE id = ?
            """,
            (
                application["status"],
                application.get("notes"),
                application["updated_at"],
                application.get("submitted_at"),
                application["id"],
            ),
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


def delete_application(application_id: str):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            DELETE FROM applications
            WHERE id = ?
            """,
            (application_id,),
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()
