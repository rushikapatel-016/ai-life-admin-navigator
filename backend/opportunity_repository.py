import json

from database import get_connection


FRESHNESS_COLUMNS = {
    "source_check_interval_days": "INTEGER NOT NULL DEFAULT 30",
    "last_check_attempted_at": "TEXT",
    "last_successful_verification_at": "TEXT",
    "source_check_status": "TEXT NOT NULL DEFAULT 'never_checked'",
    "source_check_error": "TEXT",
}


def initialize_opportunity_table():
    connection = get_connection()

    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS opportunities (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                provider TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                location TEXT,
                deadline TEXT,
                source_url TEXT,
                eligibility_criteria TEXT NOT NULL DEFAULT '[]',
                funding_amount TEXT,
                verification_status TEXT NOT NULL DEFAULT 'needs_review',
                is_demo INTEGER NOT NULL DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                source_check_interval_days INTEGER NOT NULL DEFAULT 30,
                last_check_attempted_at TEXT,
                last_successful_verification_at TEXT,
                source_check_status TEXT NOT NULL DEFAULT 'never_checked',
                source_check_error TEXT
            )
            """
        )

        existing_columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(opportunities)"
            ).fetchall()
        }

        for column_name, column_definition in FRESHNESS_COLUMNS.items():
            if column_name not in existing_columns:
                connection.execute(
                    f"ALTER TABLE opportunities ADD COLUMN "
                    f"{column_name} {column_definition}"
                )

        connection.commit()

    finally:
        connection.close()


def get_all_opportunities():
    connection = get_connection()

    try:
        rows = connection.execute(
            "SELECT * FROM opportunities ORDER BY deadline"
        ).fetchall()

        opportunities = []

        for row in rows:
            opportunity = dict(row)

            if "eligibility_criteria" in opportunity:
                try:
                    opportunity["eligibility_criteria"] = json.loads(
                        opportunity["eligibility_criteria"]
                    )
                except (TypeError, json.JSONDecodeError):
                    opportunity["eligibility_criteria"] = []

            opportunity["is_demo"] = bool(opportunity["is_demo"])

            opportunities.append(opportunity)

        return opportunities

    finally:
        connection.close()


def get_opportunity_by_id(opportunity_id: str):
    connection = get_connection()

    try:
        row = connection.execute(
            "SELECT * FROM opportunities WHERE id = ?",
            (opportunity_id,),
        ).fetchone()

        if not row:
            return None

        opportunity = dict(row)

        try:
            opportunity["eligibility_criteria"] = json.loads(
                opportunity["eligibility_criteria"]
            )
        except (TypeError, json.JSONDecodeError):
            opportunity["eligibility_criteria"] = []

        opportunity["is_demo"] = bool(opportunity["is_demo"])

        return opportunity

    finally:
        connection.close()
