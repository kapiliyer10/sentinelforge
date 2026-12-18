"""Integration tests for the FastAPI event ingestion API."""

from uuid import UUID

from fastapi.testclient import TestClient

from sentinelforge.api.main import app
from sentinelforge.simulation.event_generator import (
    generate_normal_authentication,
)

client = TestClient(app)

BASE_EVENT = {
    "schema_version": "1.0",
    "occurred_at": "2026-01-15T12:00:00Z",
    "event_source": "linux_auth",
    "event_type": "authentication",
    "severity": "medium",
    "username": "alice.synthetic",
    "source_ip": "192.0.2.10",
    "action": "login",
    "outcome": "success",
}


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_valid_event_submission_returns_canonical_id_and_not_persisted() -> None:
    response = client.post("/api/v1/events", json=BASE_EVENT)

    body = response.json()
    assert response.status_code == 200
    assert body["status"] == "validated"
    assert body["persisted"] is False
    assert UUID(body["event_id"]).version == 4


def test_invalid_event_submission_is_rejected_without_payload_echo() -> None:
    response = client.post(
        "/api/v1/events", json={**BASE_EVENT, "source_ip": "not-an-ip"}
    )

    assert response.status_code == 422
    assert "not-an-ip" not in response.text


def test_missing_required_field_is_rejected() -> None:
    response = client.post(
        "/api/v1/events",
        json={key: value for key, value in BASE_EVENT.items() if key != "event_type"},
    )

    assert response.status_code == 422


def test_invalid_ip_address_is_rejected() -> None:
    response = client.post(
        "/api/v1/events", json={**BASE_EVENT, "destination_ip": "invalid"}
    )

    assert response.status_code == 422


def test_invalid_timestamp_is_rejected() -> None:
    response = client.post(
        "/api/v1/events",
        json={**BASE_EVENT, "occurred_at": "2026-01-15T12:00:00"},
    )

    assert response.status_code == 422


def test_unsupported_event_type_and_severity_are_rejected() -> None:
    for field, value in (("event_type", "file_delete"), ("severity", "urgent")):
        response = client.post(
            "/api/v1/events", json={**BASE_EVENT, field: value}
        )

        assert response.status_code == 422


def test_unexpected_field_is_rejected() -> None:
    response = client.post(
        "/api/v1/events", json={**BASE_EVENT, "unexpected": "blocked"}
    )

    assert response.status_code == 422


def test_client_cannot_supply_event_id_or_ingested_at() -> None:
    supplied_event_id = "00000000-0000-4000-8000-000000000001"
    supplied_ingested_at = "2026-01-15T12:00:01Z"

    for field, value in (
        ("event_id", supplied_event_id),
        ("ingested_at", supplied_ingested_at),
    ):
        response = client.post(
            "/api/v1/events", json={**BASE_EVENT, field: value}
        )

        assert response.status_code == 422
        assert value not in response.text


def test_canonical_ids_are_generated_for_separate_requests() -> None:
    first = client.post("/api/v1/events", json=BASE_EVENT)
    second = client.post("/api/v1/events", json=BASE_EVENT)

    assert first.status_code == second.status_code == 200
    assert first.json()["event_id"] != second.json()["event_id"]


def test_synthetic_generator_event_can_be_ingested() -> None:
    generated_event = generate_normal_authentication()
    payload = generated_event.model_dump(
        mode="json", exclude={"event_id", "ingested_at"}
    )

    response = client.post("/api/v1/events", json=payload)

    assert response.status_code == 200
    assert response.json()["event_id"] != str(generated_event.event_id)


def test_optional_fields_can_be_omitted() -> None:
    response = client.post("/api/v1/events", json=BASE_EVENT)

    assert response.status_code == 200
