from __future__ import annotations

from fastapi.testclient import TestClient

from natural_language_data_analyst.api import app


def test_healthz_returns_service_name() -> None:
    client = TestClient(app)

    response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "natural-language-data-analyst"}


def test_readiness_is_explicit_about_scope() -> None:
    client = TestClient(app)

    response = client.get("/readiness")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ready"
    assert "skeleton" in body["implemented_scope"]
