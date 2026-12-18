# SentinelForge - Requirements

## 1. Purpose and Scope

This document translates the expanded SentinelForge objective into focused
requirements for the simulated enterprise. It covers preventive security,
continuous monitoring, threat detection and investigation, and containment and
recovery.

The initial implementation uses Docker isolation and synthetic identities,
credentials, customer records, and attack scenarios. These requirements do
not authorize integration with real banking infrastructure or real personal
data.

Requirement status:

- **Implemented** means the current repository already provides the behavior.
- **Planned** means the behavior is approved for a future milestone.
- **Future** means it is intentionally deferred until the core design is
  validated.

## 2. Preventive Security Requirements

| ID | Requirement | Status |
| --- | --- | --- |
| PREV-001 | A PEP must enforce a decision before a protected sensitive operation executes. | Planned |
| PREV-002 | A PDP must evaluate identity, device or workload, resource, action, permissions, and applicable policy. | Planned |
| PREV-003 | Routine authorization must use local or near-resource enforcement and must not depend on the central analytics engine for every request. | Planned |
| PREV-004 | Policy decisions must be deterministic and auditable. | Planned |
| PREV-005 | The design must support application-level and database-level authorization demonstrations. | Planned |
| PREV-006 | Sensitive operations must follow least privilege and deny-by-default principles. | Planned |
| PREV-007 | Bulk retrieval and data export must be subject to selected policy restrictions. | Planned |
| PREV-008 | High-risk policy changes and session revocations must propagate to enforcement components through an authenticated, auditable path. | Planned |
| PREV-009 | Each protected resource must define behavior when policy services are unavailable. Sensitive operations should fail closed or use an explicitly approved emergency path. | Planned |
| PREV-010 | Open Policy Agent should be evaluated as a candidate policy engine before a dependency is selected. | Planned |

## 3. Continuous Monitoring Requirements

| ID | Requirement | Status |
| --- | --- | --- |
| MON-001 | The platform must monitor authentication decisions. | Planned |
| MON-002 | The platform must monitor authorization decisions, including allow, deny, policy version, and relevant reason data where appropriate. | Planned |
| MON-003 | The platform must collect endpoint, network, application, and database activity in the simulated lab. | Planned |
| MON-004 | Monitoring must support activity across multiple synthetic identities. | Planned |
| MON-005 | Events must support correlation across users, devices, sessions, resources, and network activity. | Planned |
| MON-006 | Source event time and SentinelForge ingestion time must remain distinct. Late or out-of-order events must be representable. | Implemented in the event model |
| MON-007 | Untrusted event data must be validated before entering the common event structure. | Implemented in the event model; ingestion integration planned |

## 4. Threat Detection and Investigation Requirements

| ID | Requirement | Status |
| --- | --- | --- |
| DET-001 | The platform must detect suspicious access patterns. | Planned |
| DET-002 | The platform must identify unusual bulk data retrieval. | Planned |
| DET-003 | The platform must identify potentially coordinated activity across multiple accounts. | Planned |
| DET-004 | Detection decisions must preserve supporting evidence and explain the rule or correlation that produced the finding. | Planned |
| DET-005 | Detection must use multiple contextual signals and must not treat a shared IP address or username as definitive proof of compromise. | Planned |
| DET-006 | Raw evidence must be treated as untrusted content and must not override security policy or AI instructions. | Planned |
| DET-007 | The initial AI investigation capability must be read-only and must not authorize response actions. | Planned |

## 5. Containment and Recovery Requirements

| ID | Requirement | Status |
| --- | --- | --- |
| RESP-001 | The platform must support revoking synthetic compromised sessions. | Planned |
| RESP-002 | The platform must support restricting synthetic compromised accounts. | Planned |
| RESP-003 | The platform must support terminating simulated database sessions. | Planned |
| RESP-004 | The platform must support blocking controlled test network connections. | Planned |
| RESP-005 | The platform must support isolating simulated endpoints. | Planned |
| RESP-006 | Every response action must record the request, authorization, approval, target, result, and timestamp. | Planned |
| RESP-007 | Sensitive response actions must require human approval and deterministic policy enforcement. | Planned |
| RESP-008 | Rollback must be supported where an action is technically reversible, and rollback outcomes must be audited. | Planned |
| RESP-009 | Response execution must be confined to authorized laboratory targets. | Planned |

## 6. Data Protection Requirements

| ID | Requirement | Status |
| --- | --- | --- |
| DATA-001 | The initial environment must use synthetic identities, credentials, and customer records. | Implemented as a project scope constraint |
| DATA-002 | Collection and exposure must follow data minimization. | Planned |
| DATA-003 | Raw events must be filtered and redacted before real log integration. | Planned |
| DATA-004 | The system must not claim to provide complete commercial DLP coverage. | Implemented as a scope constraint |
| DATA-005 | Selected application and database access/export controls must be demonstrated. | Planned |
| DATA-006 | Access to raw evidence, policy, and response records must be restricted and auditable. | Planned |

## 7. Cross-Cutting Requirements

| ID | Requirement | Status |
| --- | --- | --- |
| X-001 | Policy and response control paths must be authenticated and integrity-protected. | Planned |
| X-002 | Policy-service failure behavior must be explicit and tested for sensitive resources. | Planned |
| X-003 | Event, policy, detection, and response failures must not be silently recorded as success. | Planned |
| X-004 | The architecture must preserve provenance for source events and policy decisions. | Planned |
| X-005 | New capabilities must be introduced one milestone at a time with tests and evidence. | Implemented as a development rule |
| X-006 | The platform must not claim guaranteed prevention of all data breaches. | Implemented as a project principle |

## 8. Requirement-to-Milestone Mapping

| Milestone | Primary requirement groups |
| --- | --- |
| M0 | Threat model, scope, laboratory safety, and requirements |
| M1 | Common event model and validation |
| M2 | Laboratory services, ingestion, and initial source collection |
| M3 | PREV-001 through PREV-004 and PREV-009 for one protected application/API |
| M4 | PREV-005 through PREV-008, DATA-005, and selected export controls |
| M5 | MON-001 through MON-005 and authorization-event transport |
| M6 | DET-001 through DET-005 and evidence-linked investigation |
| M7 | DET-006, DET-007, incident management, and read-only AI assistance |
| M8 | RESP-001 through RESP-009 |
| M9 | AI-agent policy and tool authorization |
| M10 | Cross-cutting validation, evaluation, regression, and readiness |

## 9. Open Design Questions

- Which PEP/PDP implementation boundary provides the clearest first
  demonstration?
- Should OPA be embedded, deployed as a local sidecar, or evaluated through a
  separate service in the lab?
- Which sensitive resources fail closed during policy-service unavailability?
- How are emergency policy decisions approved, time-limited, and audited?
- Which device, workload, and session signals can the synthetic lab provide?
- Which database queries or exports constitute bulk access for the initial
  demonstration?
- What policy version and revocation propagation latency is acceptable?
- What raw-evidence filtering and redaction rules are required before any real
  logs could be considered?
- Which containment actions are reversible in the simulated environment?
