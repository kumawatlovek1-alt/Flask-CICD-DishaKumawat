"""
Automated unit tests for the Flask Backend API.
Run with: pytest -v test_app.py
"""

from app import app


def test_root_route():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "running"
    assert data["service"] == "flask-backend"
    assert "/health" in data["endpoints"]
    assert "/api/message" in data["endpoints"]


def test_health_route():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"
    assert "uptime_seconds" in data
    assert "timestamp" in data


def test_api_message_route():
    client = app.test_client()
    response = client.get("/api/message")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "success"
    assert "Hello from Flask Backend" in data["message"]
    assert data["author"] == "Disha Kumawat"
