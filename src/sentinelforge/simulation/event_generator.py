"""Generate synthetic security events for the SentinelForge laboratory."""

from datetime import datetime, timezone

from sentinelforge.models.security_event import SecurityEvent

SCHEMA_VERSION = "1.0"


def _utc_now() -> datetime:
    """Return a timezone-aware UTC timestamp for a synthetic event."""

    return datetime.now(timezone.utc)


def _authentication_event(
    *,
    username: str,
    source_ip: str,
    outcome: str,
    description: str,
    hostname: str,
    severity: str,
    attributes: dict[str, object],
    occurred_at: datetime | None = None,
) -> SecurityEvent:
    """Create a validated synthetic authentication event."""

    event_time = occurred_at or _utc_now()
    return SecurityEvent.model_validate(
        {
            "schema_version": SCHEMA_VERSION,
            "occurred_at": event_time,
            "event_source": "linux_auth",
            "hostname": hostname,
            "event_type": "authentication",
            "severity": severity,
            "description": description,
            "username": username,
            "source_ip": source_ip,
            "action": "login",
            "outcome": outcome,
            "attributes": attributes,
        }
    )


def generate_normal_authentication() -> SecurityEvent:
    """Generate a benign authentication event for a synthetic employee."""

    return _authentication_event(
        username="alice.synthetic",
        source_ip="192.0.2.10",
        outcome="success",
        description="Normal synthetic employee authentication",
        hostname="workstation-01",
        severity="low",
        attributes={
            "device_context": "expected",
            "device_id": "device-workstation-01",
            "login_time_context": "normal",
        },
    )


def generate_failed_authentication() -> SecurityEvent:
    """Generate a failed authentication event for a synthetic employee."""

    return _authentication_event(
        username="bob.synthetic",
        source_ip="192.0.2.11",
        outcome="failure",
        description="Synthetic employee authentication failed",
        hostname="workstation-02",
        severity="medium",
        attributes={
            "device_context": "expected",
            "device_id": "device-workstation-02",
            "login_time_context": "normal",
        },
    )


def generate_suspicious_successful_authentication() -> SecurityEvent:
    """Generate a successful login with unusual synthetic context."""

    return _authentication_event(
        username="carol.synthetic",
        source_ip="192.0.2.12",
        outcome="success",
        description="Synthetic successful login with unusual context",
        hostname="workstation-unfamiliar",
        severity="medium",
        attributes={
            "device_context": "unfamiliar",
            "device_id": "device-unfamiliar-01",
            "login_time_context": "unusual",
            "observed_hour_utc": 3,
        },
        occurred_at=datetime(2026, 1, 15, 3, 15, tzinfo=timezone.utc),
    )


def generate_unusual_network_connection() -> SecurityEvent:
    """Generate an observed connection to a synthetic unusual destination."""

    occurred_at = _utc_now()
    return SecurityEvent.model_validate(
        {
            "schema_version": SCHEMA_VERSION,
            "occurred_at": occurred_at,
            "event_source": "suricata",
            "hostname": "workstation-02",
            "event_type": "network_connection",
            "severity": "medium",
            "description": "Synthetic workstation connection to an unusual destination",
            "source_ip": "192.0.2.20",
            "destination_ip": "198.51.100.42",
            "action": "connection",
            "outcome": "observed",
            "attributes": {"protocol": "tcp", "synthetic": True},
        }
    )


__all__ = [
    "generate_failed_authentication",
    "generate_normal_authentication",
    "generate_suspicious_successful_authentication",
    "generate_unusual_network_connection",
]
