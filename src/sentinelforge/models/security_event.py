"""Pydantic model for normalized SentinelForge security events."""

from __future__ import annotations

from datetime import datetime, timezone
from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    IPvAnyAddress,
    field_validator,
)


class EventSource(StrEnum):
    """Supported systems that can produce normalized events."""

    LINUX_AUTH = "linux_auth"
    WAZUH = "wazuh"
    SURICATA = "suricata"
    ENTERPRISE_APPLICATION = "enterprise_application"
    AI_GATEWAY = "ai_gateway"


class EventType(StrEnum):
    """Initial activity categories in the common event schema."""

    AUTHENTICATION = "authentication"
    NETWORK_CONNECTION = "network_connection"
    PROCESS_ACTIVITY = "process_activity"
    PRIVILEGE_CHANGE = "privilege_change"
    DATA_ACCESS = "data_access"
    AI_TOOL_INVOCATION = "ai_tool_invocation"


class Severity(StrEnum):
    """Normalized severity levels for the initial event model."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class SecurityEventPayload(BaseModel):
    """Validated event fields that may be supplied by an event source."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    schema_version: str = Field(min_length=1, max_length=32)
    source_event_id: str | None = Field(default=None, min_length=1, max_length=256)
    occurred_at: datetime
    event_source: EventSource
    hostname: str | None = Field(default=None, min_length=1, max_length=255)
    event_type: EventType
    severity: Severity
    description: str | None = Field(default=None, min_length=1, max_length=4096)
    username: str | None = Field(default=None, min_length=1, max_length=256)
    source_ip: IPvAnyAddress | None = None
    destination_ip: IPvAnyAddress | None = None
    action: str | None = Field(default=None, min_length=1, max_length=256)
    outcome: str | None = Field(default=None, min_length=1, max_length=256)
    resource: str | None = Field(default=None, min_length=1, max_length=1024)
    attributes: dict[str, object] | None = None
    raw_event: dict[str, object] | None = Field(
        default=None,
        description=(
            "Original evidence; synthetic lab data only until redaction is "
            "implemented."
        ),
    )

    @field_validator("occurred_at")
    @classmethod
    def require_timezone_aware_timestamp(cls, value: datetime) -> datetime:
        """Reject timestamps whose UTC offset cannot be determined."""

        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("timestamp must be timezone-aware")
        return value

    @field_validator("schema_version")
    @classmethod
    def validate_schema_version(cls, value: str) -> str:
        """Require a simple dotted numeric schema version, such as ``1.0``."""

        parts = value.split(".")
        if len(parts) != 2 or not all(part.isdigit() for part in parts):
            raise ValueError("schema_version must use the '<major>.<minor>' format")
        return value

    @field_validator("attributes", "raw_event")
    @classmethod
    def validate_evidence_keys(
        cls, value: dict[str, object] | None
    ) -> dict[str, object] | None:
        """Keep evidence mappings JSON-compatible and prevent blank keys."""

        if value is not None:
            for key, item in value.items():
                if not key.strip():
                    raise ValueError("evidence keys must not be blank")
                cls.validate_json_value(item)
        return value

    @classmethod
    def validate_json_value(cls, value: object) -> None:
        """Reject non-JSON values in source-specific evidence."""

        if value is None or isinstance(value, (str, int, float, bool)):
            return
        if isinstance(value, list):
            for item in value:
                cls.validate_json_value(item)
            return
        if isinstance(value, dict):
            for key, item in value.items():
                if not isinstance(key, str) or not key.strip():
                    raise ValueError("evidence keys must be non-blank strings")
                cls.validate_json_value(item)
            return
        raise ValueError("evidence values must be JSON-compatible")


class SecurityEvent(SecurityEventPayload):
    """A validated, normalized security event with server-owned fields.

    Source-specific evidence belongs in ``attributes`` or ``raw_event`` rather
    than as new top-level fields. This keeps the common schema stable while
    retaining evidence for later investigation.
    """

    event_id: UUID = Field(default_factory=uuid4)
    ingested_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    @field_validator("ingested_at")
    @classmethod
    def require_timezone_aware_ingestion_timestamp(
        cls, value: datetime
    ) -> datetime:
        """Reject ingestion timestamps whose UTC offset cannot be determined."""

        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("timestamp must be timezone-aware")
        return value


__all__ = [
    "EventSource",
    "EventType",
    "SecurityEvent",
    "SecurityEventPayload",
    "Severity",
]
