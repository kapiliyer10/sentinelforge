"""Request and response schemas for the SentinelForge API."""

from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field

from sentinelforge.models.security_event import SecurityEventPayload


class EventIngestionRequest(SecurityEventPayload):
    """Client-supplied fields for event ingestion.

    Canonical ``event_id`` and ``ingested_at`` are intentionally absent. The
    inherited ``extra=\"forbid\"`` configuration rejects attempts to provide
    either server-owned field.
    """


class EventIngestionResponse(BaseModel):
    """Acknowledgement for a validated but not persisted event."""

    event_id: UUID
    status: Literal["validated"]
    persisted: Literal[False] = Field(
        default=False,
        description="Persistent storage is not implemented in this milestone.",
    )


class HealthResponse(BaseModel):
    """Application health response."""

    status: Literal["healthy"]
