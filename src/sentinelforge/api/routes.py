"""HTTP routes for the SentinelForge API."""

from fastapi import APIRouter, status

from sentinelforge.api.schemas import (
    EventIngestionRequest,
    EventIngestionResponse,
    HealthResponse,
)
from sentinelforge.models.security_event import SecurityEvent

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """Report that the application process is responding."""

    return HealthResponse(status="healthy")


@router.post(
    "/api/v1/events",
    response_model=EventIngestionResponse,
    status_code=status.HTTP_200_OK,
)
def ingest_event(event_request: EventIngestionRequest) -> EventIngestionResponse:
    """Validate and acknowledge an event without persisting it."""

    canonical_event = SecurityEvent.model_validate(event_request.model_dump())
    return EventIngestionResponse(
        event_id=canonical_event.event_id,
        status="validated",
    )
