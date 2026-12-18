# SentinelForge - Threat Model

## 1. Purpose

This document identifies threats against the simulated enterprise, its
preventive access controls, monitoring and investigation services, and
containment mechanisms. It establishes security requirements before the
corresponding components are implemented.

The model is intentionally scoped to a Docker-based laboratory using
synthetic identities, credentials, records, and attack scenarios.

## 2. Assets to Protect

| Asset | Description | Security Priority |
| --- | --- | --- |
| Employee identities | Synthetic accounts, credentials, and sessions | Critical |
| Device and workload identities | Simulated endpoints and services | High |
| Internal applications | Company APIs and services | High |
| Customer records | Synthetic confidential information | Critical |
| Database sessions | Connections and operations against the simulated database | Critical |
| Policy definitions | Authorization rules and versions | Critical |
| Policy enforcement state | Applied policy and revocation state at PEPs | Critical |
| Network infrastructure | Internal communications and test connections | High |
| Security events | Collected monitoring information | High |
| Incident database | Alerts and investigation evidence | High |
| AI assistant | Read-only investigation functionality | High |
| Response engine | Security action execution | Critical |
| API credentials | Service authentication secrets | Critical |
| Audit records | Policy, investigation, and response history | High |

## 3. Threat Actors and Sources

1. External attacker using phishing or compromised credentials.
2. Attacker operating through an already compromised account.
3. Malicious or compromised internal user.
4. Attacker attempting unauthorized application or database access.
5. Attacker attempting bulk retrieval or data export.
6. Attacker attempting to abuse stale or unavailable policy state.
7. Attacker attempting to manipulate monitoring evidence or logs.
8. Malicious instructions embedded in logs or documents.
9. Attacker attempting to manipulate AI-agent behavior.
10. Attacker attempting to compromise SentinelForge, a PEP, PDP, or response
    component.
11. Benign failures such as clock skew, network partitions, or unavailable
    services that can create misleading security signals.

These are threat scenarios and failure conditions, not assumptions that a
particular attack will always occur.

## 4. Threat Scenarios and Required Controls

### T01 - Credential or Session Compromise

**Threat:** An attacker obtains a synthetic employee credential or session.

**Potential impact:** Unauthorized application, database, or export access.

**Required controls:**

- Authentication and authorization monitoring.
- Session and device context at enforcement points.
- Suspicious login and session-use detection.
- Session revocation through an authenticated control path.
- Controlled account restriction.

### T02 - Unauthorized Privilege or Resource Access

**Threat:** A principal requests an operation beyond its permissions.

**Potential impact:** Unauthorized access, modification, or disclosure.

**Required controls:**

- PEP before the protected operation executes.
- Deterministic PDP decision using identity, device, resource, action,
  permissions, and policy context.
- Least privilege and deny-by-default behavior for sensitive resources.
- Application and database authorization demonstrations.
- Auditable allow and deny decisions.

### T03 - Policy Bypass or Stale Enforcement State

**Threat:** A PEP uses stale, tampered, or incomplete policy, or a request
avoids the enforcement boundary.

**Potential impact:** Unauthorized access despite an intended policy.

**Required controls:**

- Authenticated and integrity-protected policy distribution.
- Policy version reporting and freshness checks.
- Protected operation boundaries that cannot be bypassed by the client.
- Fail-closed or approved emergency behavior for sensitive resources when
  policy is unavailable.
- High-risk policy changes require human approval and audit records.

### T04 - Suspicious Internal Network Activity

**Threat:** A compromised system communicates with unexpected internal
services.

**Potential impact:** Reconnaissance, lateral movement, or access to protected
resources.

**Required controls:**

- Endpoint and network monitoring.
- Communication and session correlation.
- Controlled network blocking for approved laboratory actions.
- Avoid treating a shared IP address as conclusive identity evidence.

### T05 - Unusual Bulk Retrieval or Data Export

**Threat:** A legitimate or compromised identity retrieves or exports an
unusual volume of synthetic customer records.

**Potential impact:** Simulated data disclosure or loss of data minimization.

**Required controls:**

- Data-access and export PEPs.
- Least-privilege query and export permissions.
- Policy limits for bulk retrieval and controlled exports.
- Monitoring of resource, session, identity, device, and volume context.
- Explainable alerts and evidence preservation.

### T06 - Coordinated Multi-Identity Activity

**Threat:** Multiple accounts or sessions coordinate suspicious access or
retrieval activity.

**Potential impact:** Evasion of per-account thresholds and broader access.

**Required controls:**

- Correlation across identities, devices, sessions, resources, and time.
- Detection rules that do not rely exclusively on usernames or IP addresses.
- Investigation of shared infrastructure as context rather than proof.
- Evidence-linked explanations for coordination findings.

### T07 - Data Minimization or Raw Evidence Failure

**Threat:** Logs or raw events contain credentials, tokens, personal data, or
customer records and are retained or exposed unnecessarily.

**Potential impact:** Secondary disclosure through monitoring systems.

**Required controls:**

- Synthetic data only in the initial lab.
- Source-specific collection allowlists and redaction before real integration.
- Restricted access, encryption, retention limits, and audit logging.
- Treat logs and raw evidence as untrusted content.
- Do not expose raw payloads in error messages or AI prompts unnecessarily.

### T08 - Security Log or Evidence Manipulation

**Threat:** An attacker modifies, deletes, replays, or fabricates event and
policy decision records.

**Potential impact:** Loss of investigation evidence or false decisions.

**Required controls:**

- Restricted write and delete access.
- Protected audit trails.
- Event provenance and source identifiers.
- Integrity validation and append-oriented storage where practical.
- Duplicate and out-of-order event handling.

### T09 - Prompt Injection and Malicious Evidence

**Threat:** Malicious instructions appear in logs, documents, or event content
processed by the AI investigation assistant.

**Potential impact:** Manipulated analysis, disclosure, or attempted
unauthorized action.

**Required controls:**

- Treat collected content as evidence, not instructions.
- Separate system policy from event text.
- Read-only initial AI access.
- Deterministic validation for every tool or response request.
- Human approval for sensitive actions.

### T10 - Unauthorized AI Tool Execution

**Threat:** An AI agent requests a tool or operation outside its permissions.

**Potential impact:** Unauthorized access, disclosure, or system modification.

**Required controls:**

- Deterministic tool and resource allowlists.
- PEP/PDP checks for tool operations.
- Action validation and scope limits.
- Human approval for sensitive operations.
- Decision and execution audit records.

### T11 - Response Engine Abuse or Misuse

**Threat:** An attacker or faulty recommendation triggers account restriction,
session termination, network blocking, or endpoint isolation without proper
authorization.

**Potential impact:** Disruption of legitimate laboratory services or loss of
evidence.

**Required controls:**

- Separate response credentials and roles.
- Deterministic authorization and human approval.
- Explicit action scope and target validation.
- Auditable execution results.
- Rollback where technically supported.
- Lab-only containment targets.

### T12 - Availability, Clock, and Policy-Service Failure

**Threat:** Clock drift, network partitions, unavailable PDPs, or unavailable
event storage create false denials, false allows, or misleading timelines.

**Potential impact:** Access disruption, unsafe sensitive-resource behavior, or
incorrect investigation conclusions.

**Required controls:**

- Timezone-aware timestamps and source-clock quality indicators.
- No requirement that source event time precede ingestion time.
- Explicit per-resource policy failure behavior.
- Fail-closed or approved emergency paths for sensitive operations.
- Health monitoring and auditable failure events.

## 5. Trust Boundaries

The system maintains separate trust boundaries between:

1. Simulated enterprise systems and protected resources.
2. PEPs and the protected operations they guard.
3. PEPs, PDPs, and policy-management services.
4. Security event ingestion and source systems.
5. Detection, correlation, and incident storage.
6. AI investigation services and collected evidence.
7. Response execution and the systems it can affect.
8. Analyst interfaces and administrative control paths.

Information and commands crossing these boundaries must be authenticated,
validated, authorized, and auditable according to their risk.

## 6. Security Design Principles

- Defense in depth.
- Least privilege and data minimization.
- Local enforcement for routine authorization.
- Asynchronous monitoring and analytics.
- Deterministic policy evaluation.
- Explicit safe behavior during policy-service failure.
- Input validation and secure defaults.
- Evidence provenance and protected audit records.
- Multi-signal identity and activity analysis.
- Separation of duties and human oversight.
- AI recommendations are never authorization.
- No claim of guaranteed breach prevention.

## 7. Laboratory Safety

- Use Docker-based isolated environments.
- Use synthetic accounts, credentials, and records.
- Test only authorized systems.
- Never use real employee credentials or customer information.
- Avoid exposing test services publicly.
- Do not perform uncontrolled external attack simulations.
- Confine response actions to simulated laboratory targets.

## 8. Implementation Status

### Implemented

- Initial threat model and laboratory safety boundaries.
- Validated normalized `SecurityEvent` model and tests.

### Planned

- PEP/PDP prototype and policy failure behavior.
- Authorization and data-access monitoring.
- Application and database authorization controls.
- Detection, correlation, incident management, and response controls.

### Future Enhancements

- Broader identity and device-posture signals.
- Expanded policy lifecycle and distribution assurance.
- More complete data classification and export policy.
- Production-scale threat modelling and resilience review.

## 9. Limitations and Open Questions

This is not a complete assessment of a real financial institution. Further
threat modelling is required when adding data sources, policy engines, AI
capabilities, and response integrations.

Open design questions include:

- Which resource classes fail closed when PDP services are unavailable?
- What policy cache freshness and emergency approval process are acceptable?
- Which PEP/PDP boundary should be implemented first?
- What identity and device signals are available in the laboratory?
- Which synthetic data fields require export restrictions?
- What event integrity and retention mechanism is sufficient for the lab?
- How will policy and response actions be tested for safe rollback?
