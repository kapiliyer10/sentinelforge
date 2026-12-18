"""Unit tests for the normalized security event model."""

from datetime import datetime, timezone
from uuid import UUID

import pytest
from pydantic import ValidationError

from sentinelforge.models.security_event import SecurityEvent

BASE_EVENT = {
    "schema_version": "1.0",
    "occurred_at": "2026-01-15T12:00:00Z",
    "ingested_at": "2026-01-15T12:00:05+00:00",
    "event_source": "linux_auth",
    "event_type": "authentication",
    "severity": "medium",
}


def test_valid_authentication_event() -> None:
    event = SecurityEvent.model_validate(
        {
            **BASE_EVENT,
            "username": "alice",
            "source_ip": "192.0.2.10",
            "action": "login",
            "outcome": "failure",
            "attributes": {"authentication_method": "password", "attempt": 2},
        }
    )

    assert event.event_type.value == "authentication"
    assert str(event.source_ip) == "192.0.2.10"


def test_event_id_is_generated_as_a_uuid() -> None:
    event = SecurityEvent.model_validate(BASE_EVENT)

    assert isinstance(event.event_id, UUID)


def test_event_instances_receive_different_ids() -> None:
    first = SecurityEvent.model_validate(BASE_EVENT)
    second = SecurityEvent.model_validate(BASE_EVENT)

    assert first.event_id != second.event_id


def test_source_event_id_is_optional_and_preserved() -> None:
    without_source_id = SecurityEvent.model_validate(BASE_EVENT)
    with_source_id = SecurityEvent.model_validate(
        {**BASE_EVENT, "source_event_id": "sshd-42"}
    )

    assert without_source_id.source_event_id is None
    assert with_source_id.source_event_id == "sshd-42"


def test_ingested_at_is_generated_as_utc_when_omitted() -> None:
    event = SecurityEvent.model_validate(BASE_EVENT)

    assert event.ingested_at.tzinfo is not None
    assert event.ingested_at.utcoffset() == timezone.utc.utcoffset(event.ingested_at)


def test_valid_network_event_supports_ipv6() -> None:
    event = SecurityEvent.model_validate(
        {
            **BASE_EVENT,
            "event_source": "suricata",
            "event_type": "network_connection",
            "severity": "high",
            "source_ip": "2001:db8::10",
            "destination_ip": "2001:db8::20",
            "action": "connection",
            "outcome": "observed",
        }
    )

    assert event.destination_ip is not None
    assert event.destination_ip.version == 6


def test_missing_required_field_is_rejected() -> None:
    event_data = {
        key: value for key, value in BASE_EVENT.items() if key != "schema_version"
    }

    with pytest.raises(ValidationError):
        SecurityEvent.model_validate(event_data)


@pytest.mark.parametrize("field", ["source_ip", "destination_ip"])
def test_invalid_ip_is_rejected(field: str) -> None:
    with pytest.raises(ValidationError):
        SecurityEvent.model_validate({**BASE_EVENT, field: "not-an-ip"})


def test_naive_timestamp_is_rejected() -> None:
    with pytest.raises(ValidationError, match="timezone-aware"):
        SecurityEvent.model_validate(
            {**BASE_EVENT, "occurred_at": datetime(2026, 1, 15, 12, 0)}
        )


def test_ingested_at_before_occurred_at_is_accepted() -> None:
    event = SecurityEvent.model_validate(
        {
            **BASE_EVENT,
            "occurred_at": datetime(2026, 1, 15, 12, 1, tzinfo=timezone.utc),
            "ingested_at": datetime(2026, 1, 15, 12, 0, tzinfo=timezone.utc),
        }
    )

    assert event.ingested_at < event.occurred_at


def test_naive_ingested_at_is_rejected() -> None:
    with pytest.raises(ValidationError, match="timezone-aware"):
        SecurityEvent.model_validate(
            {**BASE_EVENT, "ingested_at": datetime(2026, 1, 15, 12, 0)}
        )


@pytest.mark.parametrize(
    "field,value", [("severity", "urgent"), ("event_type", "file_delete")]
)
def test_unsupported_classification_is_rejected(field: str, value: str) -> None:
    with pytest.raises(ValidationError):
        SecurityEvent.model_validate({**BASE_EVENT, field: value})


def test_unexpected_top_level_field_is_rejected() -> None:
    with pytest.raises(ValidationError, match="extra_field"):
        SecurityEvent.model_validate({**BASE_EVENT, "extra_field": "blocked"})


def test_optional_fields_default_to_none() -> None:
    event = SecurityEvent.model_validate(BASE_EVENT)

    assert event.hostname is None
    assert event.username is None
    assert event.raw_event is None


def test_source_specific_evidence_is_allowed_in_controlled_mapping() -> None:
    event = SecurityEvent.model_validate(
        {**BASE_EVENT, "raw_event": {"program": "sshd", "port": 22}}
    )

    assert event.raw_event == {"program": "sshd", "port": 22}
