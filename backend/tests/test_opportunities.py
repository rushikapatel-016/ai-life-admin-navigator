
import sqlite3

import pytest
from fastapi.testclient import TestClient

import main
import opportunity_routes


@pytest.fixture
def client(tmp_path, monkeypatch):
    database_path = tmp_path / "test_navigator.db"

    def test_connection():
        connection = sqlite3.connect(database_path)
        connection.row_factory = sqlite3.Row
        return connection

    monkeypatch.setattr(
        opportunity_routes,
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


def test_create_opportunity(client):
    response = client.post(
        "/opportunities/",
        json=sample_opportunity(),
    )

    assert response.status_code == 200
    assert response.json()["id"] == "test-scholarship-001"


def test_list_opportunities(client):
    client.post("/opportunities/", json=sample_opportunity())

    response = client.get("/opportunities/")

    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_search_opportunities(client):
    client.post("/opportunities/", json=sample_opportunity())

    response = client.get(
        "/opportunities/?search=Test Education"
    )

    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_filter_by_category(client):
    client.post("/opportunities/", json=sample_opportunity())

    response = client.get(
        "/opportunities/?category=scholarship"
    )

    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_duplicate_opportunity_id(client):
    client.post("/opportunities/", json=sample_opportunity())

    response = client.post(
        "/opportunities/",
        json=sample_opportunity(),
    )

    assert response.status_code == 409


def test_invalid_opportunity_data(client):
    invalid_data = sample_opportunity()
    invalid_data["title"] = "X"

    response = client.post(
        "/opportunities/",
        json=invalid_data,
    )

    assert response.status_code == 422
