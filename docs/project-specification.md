# SentinelForge - Project Specification

**Version:** 0.2  
**Status:** Expanded initial specification  
**Project Type:** Cybersecurity Engineering  
**Primary Language:** Python

## 1. Project Overview

SentinelForge is an AI-aware enterprise security platform for a simulated
enterprise. It combines four connected capabilities:

1. Preventive security through policy-controlled access enforcement.
2. Continuous monitoring of identities, devices, applications, networks, and
   databases.
3. Threat detection and investigation using normalized evidence and event
   correlation.
4. Containment and recovery through approved, auditable laboratory actions.

The platform is intended to demonstrate selected security controls, not to
guarantee prevention of all data breaches or replace a complete commercial
security product.

## 2. Problem Statement

Organizations need to prevent unauthorized access before sensitive operations
execute while also detecting suspicious activity that bypasses or abuses
preventive controls. Security information is distributed across identity,
endpoint, network, application, database, and AI systems, making it difficult
to understand relationships between access decisions and later activity.

SentinelForge addresses this problem through local policy enforcement, common
security events, asynchronous monitoring and correlation, evidence-based
investigation, and controlled response.

## 3. Primary Objectives

1. Enforce least-privilege access before protected operations execute.
2. Centralize policy definitions while distributing routine enforcement.
3. Normalize events from multiple enterprise sources.
4. Continuously monitor authentication, authorization, endpoint, network,
   application, and database activity.
5. Detect suspicious access patterns, unusual bulk retrieval, and potentially
   coordinated activity across multiple identities.
6. Correlate activity across users, devices, sessions, resources, and network
   context without treating a shared IP or username as conclusive identity
   evidence.
7. Preserve evidence and explain detection decisions.
8. Support approved containment and recovery actions in the simulated lab.
9. Protect AI applications and agent interactions.
10. Evaluate control and detection effectiveness through automated testing.

## 4. Initial Enterprise Environment

The initial laboratory simulates a fictional organization named Acme
Financial Services. It includes:

- Synthetic employee identities and sessions.
- An employee Linux workstation.
- An internal application and API.
- A simulated database containing synthetic customer records.
- An AI-powered support assistant.
- A network monitoring sensor.
- Centralized security monitoring and SentinelForge services.

The environment uses Docker-based isolation. All identities, credentials,
records, attack scenarios, and response targets are synthetic.

## 5. Security Capability Scope

### 5.1 Preventive Security

The platform will introduce Policy Enforcement Points (PEPs) at protected
application, API, and database operation boundaries. PEPs will request a
decision from a Policy Decision Point (PDP) before sensitive operations
execute.

Policy decisions will consider, as applicable:

- Identity and session context.
- Device and workload context.
- Requested resource and operation.
- Granted permissions and least-privilege policy.
- Data classification and minimization rules.
- Export or bulk-access restrictions.
- Relevant risk and policy state.

Open Policy Agent (OPA) is an option for policy evaluation and will be
evaluated before adoption. The platform must support application-level and
database-level authorization demonstrations without sending every request to
the central analytics engine.

### 5.2 Continuous Monitoring

Monitoring will cover:

- Authentication and authorization decisions.
- Linux endpoint activity.
- Network connections and flows.
- Application and API activity.
- Database sessions, queries, and controlled exports.
- AI-agent and tool authorization activity.

Events will support correlation across identities, devices, sessions,
resources, and network activity.

### 5.3 Threat Detection and Investigation

Initial detection and investigation scenarios include:

- Repeated failed authentication.
- Suspicious successful login.
- Unexpected privileged access.
- Suspicious internal communication.
- Unusual bulk data retrieval or transfer.
- Potentially coordinated activity across multiple accounts.
- AI prompt injection and unauthorized AI tool invocation.

Detection decisions must reference observable evidence and explain the rule or
correlation that produced them. IP addresses and usernames are context, not
proof of identity or compromise.

### 5.4 Containment and Recovery

The simulated response layer may demonstrate:

- Session revocation.
- Restriction of compromised synthetic accounts.
- Termination of simulated database sessions.
- Blocking of controlled test network connections.
- Isolation of simulated endpoints.
- Audited response execution and rollback where appropriate.

Sensitive response actions require deterministic policy checks and human
approval. AI recommendations cannot authorize or execute containment.

## 6. Explicit Scope Boundaries

### In Scope

- The four security capabilities described above.
- Docker-based simulated enterprise controls.
- Synthetic employees, credentials, sessions, and customer records.
- Security event normalization using the completed Pydantic model.
- Selected authorization, monitoring, detection, investigation, and response
  demonstrations.
- Reuse of established security technologies where appropriate.

### Out of Scope Initially

- Production banking integration.
- Real customer or employee information.
- A complete commercial DLP product.
- Guaranteed prevention of all cyberattacks or data breaches.
- Unrestricted autonomous response.
- Unauthorized external security testing.
- Enterprise-scale cloud deployment.
- Complete implementation of every future policy, data source, or response
  integration.

## 7. Proposed Technology Choices

| Area | Technology |
| --- | --- |
| Programming | Python |
| Backend API | FastAPI |
| Data validation | Pydantic |
| Policy evaluation candidate | Open Policy Agent, subject to evaluation |
| Database | PostgreSQL |
| Containerization | Docker |
| Lab orchestration | Docker Compose |
| Endpoint monitoring | Wazuh |
| Network detection | Suricata |
| Network analysis | Zeek and Wireshark |
| Detection rules | Sigma-inspired rules |
| Threat mapping | MITRE ATT&CK |
| AI security references | MITRE ATLAS and OWASP |
| Dashboard | Streamlit |
| Testing | pytest |
| CI/CD | GitHub Actions |

These are proposed technologies. Integration will be introduced incrementally
and must not add dependencies without an approved milestone need.

## 8. Core Architecture

1. Protected resources and data stores.
2. Policy Enforcement Points.
3. Policy Decision Points and policy distribution.
4. Event sources and local collectors.
5. Event ingestion and normalization.
6. Monitoring and event transport.
7. Detection and correlation engines.
8. Incident management and evidence storage.
9. AI investigation assistant.
10. AI security gateway.
11. Policy-controlled response and recovery engine.
12. Analyst dashboard and audit reporting.

Routine authorization is enforced locally or near the protected resource
using appropriately distributed policy. The central analytics path receives
authorization and activity events asynchronously for monitoring, detection,
and investigation. High-risk policy changes and session revocations must
propagate to enforcement components through an auditable control path.

## 9. Security Principles

- Least privilege and deny-by-default for sensitive operations.
- Local, fast enforcement for routine authorization decisions.
- Asynchronous analytics separate from the request-time authorization path.
- Explicit policy-service failure behavior, especially for sensitive data.
- Defense in depth and input validation.
- Data minimization and controlled export.
- Identity decisions based on multiple signals, not only IP addresses or
  usernames.
- Evidence preservation with documented provenance.
- Deterministic policy enforcement.
- Human approval for sensitive containment and policy changes.
- Separation of AI recommendations from authorization and execution.
- No claim of guaranteed breach prevention.

## 10. Initial Security Scenarios

| ID | Scenario | Expected behaviour |
| --- | --- | --- |
| SF-01 | Repeated failed authentication | Generate identity alert |
| SF-02 | Suspicious successful login | Flag unusual authentication |
| SF-03 | Unexpected privileged access | Detect privilege-related activity |
| SF-04 | Suspicious internal communication | Identify abnormal traffic |
| SF-05 | Unusual data transfer | Flag potential data exfiltration |
| SF-06 | AI prompt injection | Apply AI security controls |
| SF-07 | Unauthorized AI tool invocation | Reject prohibited action |
| SF-08 | Multiple related events | Correlate into an incident |
| SF-09 | Unauthorized sensitive operation | PEP blocks or requests PDP decision |
| SF-10 | Unusual bulk retrieval | Apply access restriction and generate evidence |

All scenarios use authorized, controlled laboratory simulations.

## 11. Implementation Status

### Implemented

- Project and laboratory design documentation.
- Pydantic V2 `SecurityEvent` model.
- Generated SentinelForge UUID4 event identifiers.
- UTC default ingestion timestamps with timezone validation.
- Event classification, IP, evidence, and top-level field validation.
- Unit tests for the current event model.

### Planned

- Docker laboratory services.
- Event ingestion and source adapters.
- Authorization event collection.
- First PEP/PDP demonstration for an application or API.
- Distributed policy configuration and failure behavior.
- Detection, correlation, incident storage, and selected response actions.

### Future Enhancements

- Broader policy coverage and policy lifecycle management.
- Additional data classification and export controls.
- More complete database authorization demonstrations.
- Expanded identity, device posture, and session risk signals.
- Production-grade scale, availability, and integration hardening.

## 12. Milestone Plan

M0 - Project definition and threat modelling.

M1 - Security event data-model foundation and laboratory definition.
  The normalized Pydantic model and tests are complete. Ingestion integration
  remains planned.

M2 - Security lab services, event ingestion, and initial source integration.

M3 - Preventive access-control prototype: PEP/PDP boundary for one protected
  application or API, including policy-service failure behavior.

M4 - Database and application authorization demonstrations, least privilege,
  and controlled data-access/export restrictions.

M5 - Continuous monitoring, authorization-event collection, and normalized
  event transport.

M6 - Threat detection and investigation engine, including suspicious access,
  bulk retrieval, and multi-identity correlation.

M7 - Incident management, evidence explanation, and AI-assisted read-only
  investigation.

M8 - Controlled containment and recovery automation with approval, auditing,
  and rollback demonstrations.

M9 - AI-agent security gateway and tool authorization.

M10 - Evaluation, regression testing, security validation, and enterprise
  readiness review.

Each milestone requires working functionality, tests, evidence, and updated
documentation before progression.

## 13. Success Criteria

The platform should demonstrate:

- A protected operation evaluated by a local or near-resource PEP/PDP path.
- Safe behavior when policy services are unavailable.
- Successful collection and normalization of synthetic events.
- Monitoring of authentication and authorization decisions.
- Detection of selected suspicious scenarios with explainable evidence.
- Correlation across identities, devices, sessions, resources, and network
  context.
- Controlled and auditable containment actions with human approval.
- Rejection of unauthorized AI-agent actions.
- Automated testing and regression validation.

Evaluation metrics may include authorization decision latency, policy failure
behavior, detection precision and recall, false-positive rate, mean time to
detect, mean time to contain, tested ATT&CK coverage, and response success
rate.

## 14. Development Philosophy

SentinelForge will be developed using an AI-assisted, learning-driven,
incremental approach. Existing security technologies will be integrated where
appropriate instead of unnecessarily reimplementing established capabilities.
The architecture must evolve through focused milestones rather than attempting
to implement all four capabilities at once.
