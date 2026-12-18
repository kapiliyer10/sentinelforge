# SentinelForge - System Architecture

## 1. Architecture Overview

SentinelForge is a modular security architecture with four cooperating
planes:

1. **Preventive security plane** - evaluates and enforces access decisions
   before protected operations execute.
2. **Monitoring plane** - collects authentication, authorization, endpoint,
   network, application, database, and AI activity.
3. **Detection and investigation plane** - analyzes events asynchronously,
   correlates evidence, and supports read-only investigation.
4. **Containment and recovery plane** - executes approved, deterministic,
   auditable laboratory response actions.

The planes are connected by validated events and auditable control messages,
but the central analytics engine is not placed in the request-time path for
every access request.

## 2. Architectural Decisions

### 2.1 Local enforcement, asynchronous analytics

Protected resources use local or near-resource Policy Enforcement Points
(PEPs). A PEP evaluates routine requests using appropriately distributed
policy and, where needed, calls a Policy Decision Point (PDP) close to the
resource or service boundary.

Authorization decisions and relevant context are emitted asynchronously to
SentinelForge for monitoring, detection, and investigation. This keeps
routine authorization fast and limits the effect of analytics availability on
normal operations.

### 2.2 Central policy intent with distributed policy state

Policy definitions and high-risk changes have a controlled management path.
Enforcement components receive versioned policy updates and report their
applied policy version. High-risk policy changes and session revocations must
propagate through an auditable channel.

Open Policy Agent (OPA) is a candidate PDP/policy engine. It is not yet
implemented or selected as a mandatory dependency.

### 2.3 Explicit failure behavior

Each protected resource must define its behavior when a PDP or policy update
service is unavailable:

- Low-risk, non-sensitive operations may use a bounded last-known-good policy
  cache when its freshness and integrity are established.
- Sensitive data access, bulk retrieval, exports, privilege changes, and other
  high-impact operations should fail closed or require an approved emergency
  path.
- A policy failure must be observable and auditable; it must not be silently
  converted into an allow decision.

The exact policy is a milestone design decision for each resource class.

## 3. Major Components

### 3.1 Protected resources

These include the simulated application/API, database, AI assistant, and
laboratory endpoints. They own the operation boundary at which access must be
checked.

### 3.2 Policy Enforcement Points (PEPs)

PEPs sit immediately before sensitive application, API, database, export, or
endpoint operations. They collect the request context, ask for a policy
decision, enforce allow/deny or step-up behavior, and emit an authorization
decision event.

PEPs must not infer that an identity is compromised solely because of a shared
IP address, an unusual location, or a username string. They should use the
available identity, session, device, resource, permission, and policy context.

### 3.3 Policy Decision Points (PDPs)

PDPs evaluate policy using inputs such as:

- Authenticated identity and session.
- Device or workload identity and posture where available.
- Requested action and resource.
- Granted permissions and role or attribute relationships.
- Data classification and export context.
- Policy version and risk signals.

PDPs return deterministic decisions and policy reasons suitable for audit.
They should be deployable near enforcement points for routine requests.

### 3.4 Policy management and distribution

This control-plane component will publish versioned policy, validate changes,
and distribute updates to enforcement components. High-risk changes require
human approval. Policy updates need integrity, provenance, rollback, and
stale-policy handling.

### 3.5 Event sources and local collectors

Sources include:

- Linux endpoints.
- Network monitoring sensors.
- Identity and authentication systems.
- Application and API services.
- Database activity sources.
- AI-powered applications and tool gateways.

Collectors should perform appropriate local buffering and validation without
turning source timestamps into SentinelForge ingestion timestamps.

### 3.6 Event ingestion and normalization

Ingestion receives untrusted source data, validates it, and converts it to the
common `SecurityEvent` model. The normalized model has a SentinelForge-owned
UUID4 `event_id`, an optional `source_event_id`, a source-reported
`occurred_at`, and a SentinelForge-controlled `ingested_at`.

Events may be delayed or out of order. Source clock quality must be treated as
an evidence concern, not as a reason to discard events solely because their
occurred time precedes ingestion time.

### 3.7 Monitoring and event transport

The monitoring path transports authentication and authorization decisions and
activity events to the detection and storage systems asynchronously. It must
preserve provenance, support backpressure and failure reporting, and avoid
exposing raw sensitive evidence unnecessarily.

### 3.8 Detection engine

The detection engine evaluates configurable rules for suspicious access,
failed authentication, privilege activity, network behavior, unusual bulk
retrieval, and AI security scenarios. It produces explainable findings tied to
event evidence and rule versions.

### 3.9 Correlation engine

The correlation engine identifies relationships across:

- Users and other identity references.
- Devices and workloads.
- Sessions and authorization decisions.
- Resources and data-access operations.
- Network activity and time windows.

No single IP address or username is treated as definitive proof of identity or
compromise.

### 3.10 Incident management and evidence storage

PostgreSQL is planned to store normalized events, decisions, alerts,
incidents, investigation records, response approvals, response history, and
audit records. Raw evidence requires data minimization and redaction before
real log integration.

### 3.11 AI investigation assistant

The initial assistant has read-only access to approved evidence. It may
summarize findings and suggest investigation steps, but its output is not an
authorization decision and cannot independently execute response actions.

### 3.12 Response and recovery engine

The response engine receives approved requests and performs only permitted
laboratory actions, such as revoking synthetic sessions, restricting test
accounts, terminating simulated database sessions, blocking controlled test
connections, or isolating simulated endpoints. It records the request,
approval, execution result, and rollback information where applicable.

### 3.13 Dashboard and audit reporting

The dashboard will display policy decisions, alerts, incidents, evidence,
investigation recommendations, response approvals, and response history.

## 4. Data Flow

### 4.1 Preventive access flow

1. A principal requests an operation on a protected resource.
2. The local PEP gathers identity, session, device, resource, action, and
   policy context.
3. The appropriate PDP evaluates the request.
4. The PEP enforces the deterministic decision before the operation executes.
5. The decision and relevant context are emitted asynchronously for monitoring.
6. High-risk decisions or policy failures may create investigation signals.

The central analytics engine is not required for every routine request.

### 4.2 Monitoring and investigation flow

1. Sources and PEPs produce activity and authorization events.
2. Collectors forward untrusted data to ingestion.
3. Ingestion validates and normalizes events.
4. Monitoring transports accepted events asynchronously.
5. Detection rules evaluate individual events and patterns.
6. Correlation groups related evidence across identities, devices, sessions,
   resources, and network activity.
7. Findings are stored as alerts or incidents with explanatory evidence.
8. Analysts review findings; the AI assistant may provide read-only support.

### 4.3 Containment and recovery flow

1. A detection or analyst creates a response recommendation.
2. A deterministic policy check validates the requested action and scope.
3. A human approves actions requiring approval.
4. The response engine performs the confined laboratory action.
5. The result and audit record are stored.
6. A supported rollback is performed when appropriate and recorded.

## 5. Security Boundaries

The architecture separates:

1. Simulated enterprise resources.
2. PEPs and local policy enforcement.
3. PDPs and policy management.
4. Event collection and normalization.
5. Detection, correlation, and incident storage.
6. AI investigation services.
7. Response execution.
8. Analyst-facing interfaces.

Data crossing each boundary must be validated and authorized. Policy updates,
session revocations, and response commands require authenticated, integrity-
protected control paths.

## 6. Failure Handling

The architecture must account for:

- Invalid or malicious event data.
- Source clock skew and delayed events.
- Duplicate or out-of-order events.
- PDP, policy distribution, or event transport unavailability.
- Stale or unverifiable policy caches.
- Database unavailability.
- Detection or correlation failures.
- AI service unavailability or manipulated evidence.
- Unauthorized or failed response requests.
- Partial containment and rollback failure.

Failures must be visible and must not silently appear as successful
authorization or response operations.

## 7. Data Protection and Authorization Controls

Preventive controls will demonstrate least privilege, application and
database authorization, controlled data access, and selected export
restrictions. Data should be minimized at collection and exposure points.

The platform will not implement a complete DLP product. It will demonstrate
selected controls such as limiting bulk retrieval, requiring authorization for
exports, and recording policy decisions and attempted violations.

## 8. Deployment Architecture

Initial deployment uses Docker Compose with:

- An isolated laboratory network.
- Separate application, database, monitoring, policy, and response services
  as milestones require.
- Synthetic data and identities only.
- Restricted service credentials and least-privilege communication.

No real banking systems or public production services are part of the initial
deployment.

## 9. Implementation Status and Evolution

### Implemented

- The Pydantic V2 normalized `SecurityEvent` model and unit tests.
- UUID4 generation for canonical event IDs.
- UTC ingestion timestamp defaults and timezone validation.
- Initial documentation and threat-model foundation.

### Planned

- Docker laboratory and ingestion services.
- Initial PEP/PDP prototype.
- Authorization event monitoring.
- Application and database access controls.
- Detection, correlation, incident storage, and controlled response.

### Future

- Broader policy lifecycle management and distribution.
- Additional identity and device-posture signals.
- More complete recovery automation.
- Production-scale resilience and integration hardening.

New components must be introduced only through an approved milestone.
