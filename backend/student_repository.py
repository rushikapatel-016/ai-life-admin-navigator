
import json

from database import get_connection


def initialize_student_table():
    connection = get_connection()

    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS student_profiles (
                id TEXT PRIMARY KEY,
                full_name TEXT,
                country TEXT,
                state TEXT,
                education_level TEXT,
                degree TEXT,
                field_of_study TEXT,
                institution TEXT,
                current_year INTEGER,
                graduation_year INTEGER,
                academic_score REAL,
                academic_score_type TEXT,
                created_at TEXT,
                updated_at TEXT
            )
            """
        )

        connection.commit()

    finally:
        connection.close()


def create_student_profile(profile: dict):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO student_profiles (
                id,
                full_name,
                country,
                state,
                education_level,
                degree,
                field_of_study,
                institution,
                current_year,
                graduation_year,
                academic_score,
                academic_score_type,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                profile["id"],
                profile.get("full_name"),
                profile.get("country"),
                profile.get("state"),
                profile.get("education_level"),
                profile.get("degree"),
                profile.get("field_of_study"),
                profile.get("institution"),
                profile.get("current_year"),
                profile.get("graduation_year"),
                profile.get("academic_score"),
                profile.get("academic_score_type"),
                profile.get("created_at"),
                profile.get("updated_at"),
            ),
        )

        connection.commit()

    finally:
        connection.close()


def get_student_profile(profile_id: str):
    connection = get_connection()

    try:
        row = connection.execute(
            """
            SELECT *
            FROM student_profiles
            WHERE id = ?
            """,
            (profile_id,),
        ).fetchone()

        return dict(row) if row else None

    finally:
        connection.close()


def update_student_profile(profile: dict):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE student_profiles
            SET
                full_name = ?,
                country = ?,
                state = ?,
                education_level = ?,
                degree = ?,
                field_of_study = ?,
                institution = ?,
                current_year = ?,
                graduation_year = ?,
                academic_score = ?,
                academic_score_type = ?,
                updated_at = ?
            WHERE id = ?
            """,
            (
                profile.get("full_name"),
                profile.get("country"),
                profile.get("state"),
                profile.get("education_level"),
                profile.get("degree"),
                profile.get("field_of_study"),
                profile.get("institution"),
                profile.get("current_year"),
                profile.get("graduation_year"),
                profile.get("academic_score"),
                profile.get("academic_score_type"),
                profile.get("updated_at"),
                profile["id"],
            ),
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()