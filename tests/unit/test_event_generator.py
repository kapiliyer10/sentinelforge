"""Tests for synthetic SentinelForge security event generation."""

from datetime import timezone
from uuid import UUID

import pytest

from sentinelforge.models.security_event import SecurityEvent
from sentinelforge.simulation.event_generator import (
    generate_failed_authentication,
    generate_normal_authentication,
    generate_suspicious_successful_authentication,
    generate_unusual_network_connection,
)

SCENARIOS = [
    generate_normal_authentication,
    generate_failed_authentication,
    generate_suspicious_successful_authentication,
    generate_unusual_network_connection,
]


@pytest.mark.parametrize("generate_event", SCENARIOS)
def test_scenarios_return_validated_security_events(generate_event) -> None:
    event = generate_event()

    assert isinstance(event, SecurityEvent)
    assert isinstance(event.event_id, UUID)
    assert event.occurred_at.tzinfo is not None
    assert event.ingested_at.tzinfo is not None


def test_normal_authentication_scenario() -> None:
    event = generate_normal_authentication()

    assert event.event_type.value == "authentication"
    assert event.outcome == "success"
    assert event.username == "alice.synthetic"
    assert event.hostname == "workstation-01"
    assert event.attributes == {
        "device_context": "expected",
        "device_id": "device-workstation-01",
        "login_time_context": "normal",
    }
    assert event.destination_ip is None


def test_failed_authentication_scenario() -> None:
    event = generate_failed_authentication()

    assert event.event_type.value == "authentication"
    assert event.outcome == "failure"
    assert event.username == "bob.synthetic"


def test_suspicious_successful_authentication_scenario() -> None:
    event = generate_suspicious_successful_authentication()

    assert event.event_type.value == "authentication"
    assert event.outcome == "success"
    assert event.username == "carol.synthetic"
    assert event.hostname == "workstation-unfamiliar"
    assert event.attributes == {
        "device_context": "unfamiliar",
        "device_id": "device-unfamiliar-01",
        "login_time_context": "unusual",
        "observed_hour_utc": 3,
    }


def test_normal_and_suspicious_successful_logins_have_different_contexts() -> None:
    normal = generate_normal_authentication()
    suspicious = generate_suspicious_successful_authentication()

    assert normal.outcome == suspicious.outcome == "success"
    assert normal.attributes != suspicious.attributes


def test_unusual_network_connection_scenario() -> None:
    event = generate_unusual_network_connection()

    assert event.event_type.value == "network_connection"
    assert event.outcome == "observed"
    assert str(event.destination_ip) == "198.51.100.42"


def test_generated_event_ids_are_unique() -> None:
    events = [generate_event() for generate_event in SCENARIOS]

    assert len({event.event_id for event in events}) == len(events)


def test_generated_timestamps_are_timezone_aware_utc() -> None:
    event = generate_normal_authentication()

    assert event.occurred_at.utcoffset() == timezone.utc.utcoffset(event.occurred_at)
    assert event.ingested_at.utcoffset() == timezone.utc.utcoffset(event.ingested_at)


def test_generated_events_round_trip_through_pydantic() -> None:
    event = generate_unusual_network_connection()
    validated_event = SecurityEvent.model_validate(event.model_dump())

    assert validated_event == event


def test_optional_fields_remain_unset_when_not_needed() -> None:
    event = generate_failed_authentication()

    assert event.source_event_id is None
    assert event.resource is None
    assert event.raw_event is None
