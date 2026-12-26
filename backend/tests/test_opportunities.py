
import json
import sqlite3

import pytest
from fastapi.testclient import TestClient

import main
import opportunity_repository


@pytest.fixture
def client(tmp_path, monkeypatch):
    database_path = tmp_path / "test_navigator.db"

    def test_connection():
        connection = sqlite3.connect(database_path)
        connection.row_factory = sqlite3.Row
        return connection

    monkeypatch.setattr(
        opportunity_repository,
        "get_connection",
        test_connection,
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

    return TestClient(main.app)


def sample_opportunity():
    return {
        "id": "test-scholarship-001",
        "title": "Test Undergraduate Scholarship",
        "provider": "Test Education Foundation",
        "category": "scholarship",
        "description": "A test scholarship record for API verification.",
        "location": "India",
        "deadline": "2027-03-31",
        "source_url": "https://example.com/test-scholarship",
        "eligibility_criteria": ["Must be an undergraduate student"],
        "funding_amount": "Test funding",
        "verification_status": "demo",
        "is_demo": True,
    }


def insert_opportunity(data):
    connection = opportunity_repository.get_connection()

    try:
        connection.execute(
            """
            INSERT INTO opportunities (
                id,
                title,
                provider,
                category,
                description,
                location,
                deadline,
                source_url,
                eligibility_criteria,
                funding_amount,
                verification_status,
                is_demo
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["id"],
                data["title"],
                data["provider"],
                data["category"],
                data["description"],
                data["location"],
                data["deadline"],
                data["source_url"],
                json.dumps(data["eligibility_criteria"]),
                data["funding_amount"],
                data["verification_status"],
                int(data["is_demo"]),
            ),
        )

        connection.commit()

    finally:
        connection.close()


def test_list_opportunities(client):
    insert_opportunity(sample_opportunity())

    response = client.get("/opportunities/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["id"] == "test-scholarship-001"


def test_get_opportunity_by_id(client):
    insert_opportunity(sample_opportunity())

    response = client.get(
        "/opportunities/test-scholarship-001"
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Test Undergraduate Scholarship"


def test_get_missing_opportunity(client):
    response = client.get(
        "/opportunities/nonexistent-opportunity"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Opportunity not found."


def test_search_opportunities(client):
    insert_opportunity(sample_opportunity())

    response = client.get(
        "/opportunities/?search=Test Education"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_filter_by_category(client):
    insert_opportunity(sample_opportunity())

    response = client.get(
        "/opportunities/?category=scholarship"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_list_opportunities_empty(client):
    response = client.get("/opportunities/")

    assert response.status_code == 200
    assert response.json() == []
