
import sqlite3

import pytest
from fastapi.testclient import TestClient

import collection_repository
import collection_deduplication_service
import source_registry
from collection_service import collect_opportunities
from main import app


client = TestClient(app)


@pytest.fixture
def collection_database(tmp_path, monkeypatch):
    database_path = tmp_path / "collection_test.db"

    def test_connection():
        connection = sqlite3.connect(database_path)
        connection.row_factory = sqlite3.Row
        return connection

    monkeypatch.setattr(
        collection_repository,
        "get_connection",
        test_connection,
    )

    monkeypatch.setattr(
        collection_deduplication_service,
        "get_all_opportunities",
        lambda: [],
    )

    connection = test_connection()

    connection.execute(
        """
        CREATE TABLE opportunities (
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
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    connection.commit()
    connection.close()

    return database_path


def valid_record():
    return {
        "external_record_id": "scholarship-001",
        "title": "Test Undergraduate Scholarship",
        "provider": "Test Education Foundation",
        "category": "scholarship",
        "description": "A test scholarship opportunity for undergraduate students.",
        "location": "India",
        "deadline": "2027-03-31",
        "source_url": "https://example.com/scholarship",
        "eligibility_criteria": [
            "Must be an undergraduate student"
        ],
        "funding_amount": "Test funding",
    }


def test_collection_accepts_valid_record(collection_database):
    result = collect_opportunities(
        source_id="test-source",
        records=[valid_record()],
    )

    assert result["records_received"] == 1
    assert result["records_accepted"] == 1
    assert result["records_rejected"] == 0


def test_collection_rejects_invalid_record(collection_database):
    record = valid_record()
    record["title"] = "X"

    result = collect_opportunities(
        source_id="test-source",
        records=[record],
    )

    assert result["records_rejected"] == 1
    assert result["records_accepted"] == 0


def test_collected_record_is_not_demo(collection_database):
    collect_opportunities(
        source_id="test-source",
        records=[valid_record()],
    )

    connection = sqlite3.connect(collection_database)

    try:
        row = connection.execute(
            "SELECT is_demo, verification_status FROM opportunities"
        ).fetchone()

        assert row[0] == 0
        assert row[1] == "needs_review"

    finally:
        connection.close()


def test_collection_generates_stable_opportunity_id(
    collection_database,
):
    first = collect_opportunities(
        source_id="test-source",
        records=[valid_record()],
    )

    assert first["records_accepted"] == 1

    second = collect_opportunities(
        source_id="test-source",
        records=[valid_record()],
    )

    assert second["records_accepted"] == 0
    assert second["records_rejected"] == 1


def test_duplicate_records_in_same_batch_are_counted(
    collection_database,
):
    record = valid_record()

    result = collect_opportunities(
        source_id="test-source",
        records=[
            record,
            record,
        ],
    )

    assert result["records_received"] == 2
    assert result["records_accepted"] == 1
    assert result["records_duplicate"] == 1
    assert result["records_rejected"] == 0


def test_approved_registered_source_can_collect(
    collection_database,
):
    response = client.post(
        "/collection/run",
        json={
            "source_id": "m6-test-source",
            "records": [valid_record()],
        },
    )

    assert response.status_code == 200
    assert response.json()["records_accepted"] == 1


def test_unregistered_source_is_blocked():
    response = client.post(
        "/collection/run",
        json={
            "source_id": "unknown-source",
            "records": [valid_record()],
        },
    )

    assert response.status_code == 404
    assert "not registered" in response.json()["detail"]


def test_list_sources_returns_registered_sources():
    response = client.get("/sources/")

    assert response.status_code == 200

    data = response.json()

    assert data["total_sources"] == 1
    assert len(data["sources"]) == 1

    source = data["sources"][0]

    assert source["source_id"] == "m6-test-source"
    assert source["source_name"] == "M6 Local Test Data"
    assert source["collection_method"] == "manual_test_payload"
    assert source["notes"] == "Local development and pipeline testing only."


def test_get_registered_source_details():
    response = client.get("/sources/m6-test-source")

    assert response.status_code == 200

    data = response.json()

    assert data["source_id"] == "m6-test-source"
    assert data["source_name"] == "M6 Local Test Data"
    assert data["collection_method"] == "manual_test_payload"
    assert data["notes"] == "Local development and pipeline testing only."


def test_get_unknown_source_returns_404():
    response = client.get("/sources/unknown-source")

    assert response.status_code == 404
    assert response.json()["detail"] == "Local data source not found."
