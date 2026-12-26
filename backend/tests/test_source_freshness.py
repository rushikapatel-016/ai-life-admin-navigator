import sqlite3
from datetime import datetime, timedelta, timezone

import pytest

import source_freshness_service as freshness


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    database_path = tmp_path / "freshness_test.db"

    def test_connection():
        connection = sqlite3.connect(database_path)
        connection.row_factory = sqlite3.Row
        return connection

    monkeypatch.setattr(
        freshness,
        "get_connection",
        test_connection,
    )

    connection = test_connection()

    connection.execute(
        """
        CREATE TABLE opportunities (
            id TEXT PRIMARY KEY,
            source_url TEXT,
            is_demo INTEGER NOT NULL DEFAULT 0,
            source_check_interval_days INTEGER NOT NULL DEFAULT 30,
            last_check_attempted_at TEXT,
            last_successful_verification_at TEXT,
            source_check_status TEXT NOT NULL DEFAULT 'never_checked',
            source_check_error TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    connection.execute(
        """
        INSERT INTO opportunities (id, source_url, is_demo)
        VALUES ('real-test-001', 'https://example.com/opportunity', 0)
        """
    )

    connection.execute(
        """
        INSERT INTO opportunities (id, source_url, is_demo)
        VALUES ('demo-test-001', NULL, 1)
        """
    )

    connection.execute(
        """
        INSERT INTO opportunities (id, source_url, is_demo)
        VALUES ('missing-url-001', NULL, 0)
        """
    )

    connection.commit()
    connection.close()

    return test_connection


def get_record(test_database, opportunity_id):
    connection = test_database()

    try:
        row = connection.execute(
            "SELECT * FROM opportunities WHERE id = ?",
            (opportunity_id,),
        ).fetchone()

        return dict(row)

    finally:
        connection.close()


def test_record_check_attempt(test_database):
    freshness.record_check_attempt("real-test-001")

    record = get_record(test_database, "real-test-001")

    assert record["last_check_attempted_at"] is not None
    assert record["last_successful_verification_at"] is None


def test_record_check_success(test_database):
    freshness.record_check_success("real-test-001")

    record = get_record(test_database, "real-test-001")

    assert record["last_check_attempted_at"] is not None
    assert record["last_successful_verification_at"] is not None
    assert record["source_check_status"] == "success"
    assert record["source_check_error"] is None


def test_failure_preserves_previous_success(test_database):
    freshness.record_check_success("real-test-001")

    record_before = get_record(test_database, "real-test-001")
    previous_success = record_before["last_successful_verification_at"]

    freshness.record_check_failure(
        "real-test-001",
        "Source request timed out.",
    )

    record_after = get_record(test_database, "real-test-001")

    assert record_after["last_check_attempted_at"] is not None
    assert (
        record_after["last_successful_verification_at"]
        == previous_success
    )
    assert record_after["source_check_status"] == "failed"
    assert record_after["source_check_error"] == "Source request timed out."


def test_demo_opportunity_cannot_be_checked(test_database):
    with pytest.raises(ValueError, match="Demo opportunities"):
        freshness.record_check_success("demo-test-001")


def test_opportunity_without_source_url_cannot_be_checked(test_database):
    with pytest.raises(ValueError, match="no source URL"):
        freshness.record_check_success("missing-url-001")


def test_missing_opportunity_raises_error(test_database):
    with pytest.raises(ValueError, match="Opportunity not found"):
        freshness.record_check_success("missing-opportunity")


def test_unverified_opportunity_is_never_verified(test_database):
    state = freshness.get_freshness_state("real-test-001")

    assert state["freshness"] == "never_verified"
    assert state["source_check_status"] == "never_checked"


def test_demo_freshness_is_demo(test_database):
    state = freshness.get_freshness_state("demo-test-001")

    assert state["freshness"] == "demo"


def test_old_successful_verification_is_stale(test_database):
    old_timestamp = (
        datetime.now(timezone.utc) - timedelta(days=45)
    ).isoformat()

    connection = test_database()

    try:
        connection.execute(
            """
            UPDATE opportunities
            SET last_successful_verification_at = ?,
                source_check_status = 'success'
            WHERE id = ?
            """,
            (old_timestamp, "real-test-001"),
        )

        connection.commit()

    finally:
        connection.close()

    state = freshness.get_freshness_state("real-test-001")

    assert state["freshness"] == "stale"


def test_recent_successful_verification_is_fresh(test_database):
    recent_timestamp = (
        datetime.now(timezone.utc) - timedelta(days=5)
    ).isoformat()

    connection = test_database()

    try:
        connection.execute(
            """
            UPDATE opportunities
            SET last_successful_verification_at = ?,
                source_check_status = 'success'
            WHERE id = ?
            """,
            (recent_timestamp, "real-test-001"),
        )

        connection.commit()

    finally:
        connection.close()

    state = freshness.get_freshness_state("real-test-001")

    assert state["freshness"] == "fresh"
