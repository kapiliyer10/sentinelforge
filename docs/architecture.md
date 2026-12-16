# SentinelForge - System Architecture

## 1. Architecture Overview

SentinelForge follows a modular architecture.

The system collects security events from multiple
enterprise sources, normalizes the information,
detects suspicious activities, correlates related
events, and supports controlled incident response.

## 2. Major Components

### 2.1 Event Sources

- Linux endpoints
- Network monitoring sensors
- Enterprise applications
- Identity and authentication systems
- AI-powered applications

### 2.2 Event Ingestion

Responsibilities:

- Receive security events.
- Validate incoming data.
- Handle malformed events.
- Forward valid events for normalization.

Technology: Python and FastAPI.

### 2.3 Event Normalization

Responsibilities:

- Convert source-specific events into a common schema.
- Normalize timestamps.
- Validate event fields.
- Preserve original event evidence.

Technology: Python and Pydantic.

### 2.4 Detection Engine

Responsibilities:

- Apply configurable security rules.
- Identify suspicious activity.
- Assign severity and confidence.
- Generate detection alerts.

Technology: Python and Sigma-inspired detection rules.

### 2.5 Correlation Engine

Responsibilities:

- Identify relationships between alerts.
- Detect suspicious sequences of activity.
- Group related events into incidents.
- Maintain incident timelines.

Technology: Python.

### 2.6 Incident Management

Responsibilities:

- Store incidents.
- Maintain event evidence.
- Track incident status.
- Support investigation and reporting.

Technology: PostgreSQL.

### 2.7 AI Investigation Assistant

Responsibilities:

- Summarize incident evidence.
- Explain suspicious activity.
- Suggest investigation steps.
- Produce evidence-based recommendations.

Security restriction:
The initial assistant has read-only access.
It cannot execute response actions.

### 2.8 AI Security Gateway

Responsibilities:

- Validate AI-agent tool requests.
- Enforce tool permissions.
- Reject unauthorized operations.
- Record security decisions.

All authorization decisions must be deterministic.

### 2.9 Response Engine

Responsibilities:

- Receive approved response requests.
- Validate authorization and policy.
- Execute permitted laboratory actions.
- Record response results.
- Support rollback where possible.

Human approval is required for containment actions.

### 2.10 Dashboard

Responsibilities:

- Display security alerts.
- Display incidents and timelines.
- Show investigation results.
- Display response history.
- Generate operational reports.

Initial technology: Streamlit.

## 3. Event Processing Flow

1. Enterprise systems generate security events.
2. Event sources forward information to ingestion.
3. Ingestion validates incoming events.
4. Normalization converts events into a common schema.
5. Detection rules evaluate normalized events.
6. Detection results are passed to correlation.
7. Correlated events create or update incidents.
8. Incident information is stored.
9. The AI assistant can analyse incident evidence.
10. Authorized analysts review recommendations.
11. Approved actions are passed to the response engine.
12. Response results are recorded.

## 4. Security Boundaries

The architecture separates:

1. Enterprise laboratory environment.
2. Event collection and normalization.
3. Detection and incident management.
4. AI investigation services.
5. Response execution.
6. Analyst-facing interfaces.

Data crossing these boundaries must be validated.

AI-generated recommendations must never independently
authorize response operations.

## 5. Data Storage

PostgreSQL will initially store:

- Normalized events
- Detection alerts
- Security incidents
- Incident evidence references
- Investigation records
- Response approvals
- Response execution history
- Audit records

Original source evidence should be preserved
where practical.

## 6. Failure Handling

The architecture must account for:

- Invalid events.
- Missing event fields.
- Duplicate events.
- Database unavailability.
- Detection processing failures.
- AI service unavailability.
- Unauthorized response requests.
- Response execution failures.

Failures must be logged and must not silently
appear as successful security operations.

## 7. Deployment Architecture

Initial deployment:

- Docker Compose
- Isolated laboratory network
- Separate application services
- PostgreSQL database
- Security monitoring containers

Additional deployment environments may be introduced
after the initial platform is validated.

## 8. Architecture Evolution

The architecture will evolve incrementally.

New components and integrations will be introduced
only when required by an approved milestone.

Architecture changes must be documented with their
design rationale and trade-offs.
