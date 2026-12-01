from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_reports_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_info_includes_service_and_version() -> None:
    response = client.get("/info")

    assert response.status_code == 200
    body = response.json()
    assert body["service"] == "run-it-like-it-matters"
    assert body["version"] == "1.0.0"
    assert "python_version" in body
