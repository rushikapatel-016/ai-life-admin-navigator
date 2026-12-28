
from fastapi.testclient import TestClient

from main import app
from database import get_connection

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "AI Life-Admin Navigator API is running",
        "version": "0.5.0",
    }


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "AI Life-Admin Navigator API",
    }


def test_database_connection():
    connection = get_connection()

    assert connection is not None

    connection.close()
