from datetime import datetime, timezone

from database import get_connection


def get_utc_timestamp():
    return datetime.now(timezone.utc).isoformat()


def get_opportunity_for_check(opportunity_id):
    connection = get_connection()

    try:
        row = connection.execute(
            """
            SELECT id, source_url, is_demo
            FROM opportunities
            WHERE id = ?
            """,
            (opportunity_id,),
        ).fetchone()

        if row is None:
            raise ValueError("Opportunity not found.")

        opportunity = dict(row)

        if opportunity["is_demo"]:
            raise ValueError("Demo opportunities cannot be source-checked.")

        if not opportunity["source_url"]:
            raise ValueError("Opportunity has no source URL.")

        return opportunity

    finally:
        connection.close()


def record_check_attempt(opportunity_id):
    get_opportunity_for_check(opportunity_id)

    connection = get_connection()

    try:
        connection.execute(
            """
            UPDATE opportunities
            SET last_check_attempted_at = ?
            WHERE id = ?
            """,
            (get_utc_timestamp(), opportunity_id),
        )

        connection.commit()

    finally:
        connection.close()


def record_check_success(opportunity_id):
    get_opportunity_for_check(opportunity_id)

    timestamp = get_utc_timestamp()

    connection = get_connection()

    try:
        connection.execute(
            """
            UPDATE opportunities
            SET
                last_check_attempted_at = ?,
                last_successful_verification_at = ?,
                source_check_status = 'success',
                source_check_error = NULL,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (timestamp, timestamp, opportunity_id),
        )

        connection.commit()

    finally:
        connection.close()


def record_check_failure(opportunity_id, error_message):
    get_opportunity_for_check(opportunity_id)

    timestamp = get_utc_timestamp()

    safe_error_message = str(error_message).strip()[:500]

    connection = get_connection()

    try:
        connection.execute(
            """
            UPDATE opportunities
            SET
                last_check_attempted_at = ?,
                source_check_status = 'failed',
                source_check_error = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (timestamp, safe_error_message, opportunity_id),
        )

        connection.commit()

    finally:
        connection.close()


def get_freshness_state(opportunity_id):
    connection = get_connection()

    try:
        row = connection.execute(
            """
            SELECT
                id,
                source_check_interval_days,
                last_check_attempted_at,
                last_successful_verification_at,
                source_check_status,
                source_check_error,
                is_demo
            FROM opportunities
            WHERE id = ?
            """,
            (opportunity_id,),
        ).fetchone()

        if row is None:
            raise ValueError("Opportunity not found.")

        opportunity = dict(row)

    finally:
        connection.close()

    if opportunity["is_demo"]:
        freshness = "demo"
    elif not opportunity["last_successful_verification_at"]:
        freshness = "never_verified"
    else:
        last_verified = datetime.fromisoformat(
            opportunity["last_successful_verification_at"]
        )

        if last_verified.tzinfo is None:
            last_verified = last_verified.replace(
                tzinfo=timezone.utc
            )

        age_days = (
            datetime.now(timezone.utc) - last_verified
        ).total_seconds() / 86400

        if age_days > opportunity["source_check_interval_days"]:
            freshness = "stale"
        else:
            freshness = "fresh"

    return {
        "opportunity_id": opportunity["id"],
        "freshness": freshness,
        "source_check_status": opportunity["source_check_status"],
        "source_check_interval_days": opportunity[
            "source_check_interval_days"
        ],
        "last_check_attempted_at": opportunity[
            "last_check_attempted_at"
        ],
        "last_successful_verification_at": opportunity[
            "last_successful_verification_at"
        ],
        "source_check_error": opportunity["source_check_error"],
    }
