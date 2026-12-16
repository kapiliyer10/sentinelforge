# SentinelForge - Threat Model

## 1. Purpose

This document identifies potential threats against the
simulated enterprise environment and SentinelForge itself.

The objective is to establish security requirements before
implementing the detection and response components.

## 2. Assets to Protect

| Asset                  | Description                        | Security Priority |
| ---------------------- | ---------------------------------- | ----------------- |
| Employee identities    | Employee accounts and sessions     | Critical          |
| Internal applications  | Company APIs and services          | High              |
| Customer records       | Synthetic confidential information | Critical          |
| Network infrastructure | Internal communications            | High              |
| Security events        | Collected monitoring information   | High              |
| Incident database      | Alerts and investigation evidence  | High              |
| AI assistant           | Investigation functionality        | High              |
| Response engine        | Security action execution          | Critical          |
| API credentials        | Service authentication secrets     | Critical          |

## 3. Potential Threat Actors

1. External attacker using phishing or compromised credentials.
2. Attacker operating through an already compromised account.
3. Malicious or compromised internal user.
4. Attacker attempting unauthorized access to internal services.
5. Malicious instructions embedded in logs or documents.
6. Attacker attempting to manipulate AI-agent behaviour.
7. Attacker attempting to compromise SentinelForge itself.

These are threat scenarios, not assumptions that a
particular attack will always occur.

## 4. Initial Threat Scenarios

### T01 - Credential Compromise

Threat:
An attacker obtains access to an employee account.

Potential Impact:
Unauthorized application and data access.

Required Controls:

- Authentication monitoring.
- Suspicious login detection.
- Session monitoring.
- Controlled account containment.

### T02 - Unauthorized Privilege Escalation

Threat:
An account attempts to obtain privileges beyond its
authorized permissions.

Potential Impact:
Unauthorized access to internal resources.

Required Controls:

- Privilege-use monitoring.
- Least-privilege access.
- Privileged activity detection.

### T03 - Suspicious Internal Network Activity

Threat:
A compromised system communicates with unexpected
internal services.

Potential Impact:
Internal reconnaissance or lateral movement.

Required Controls:

- Network monitoring.
- Communication analysis.
- Detection and event correlation.

### T04 - Data Exfiltration

Threat:
An attacker attempts to transfer confidential records
outside the simulated enterprise environment.

Potential Impact:
Unauthorized disclosure of information.

Required Controls:

- Data-access monitoring.
- Network traffic analysis.
- Unusual transfer detection.

### T05 - Security Log Manipulation

Threat:
An attacker attempts to modify, delete, or manipulate
security records.

Potential Impact:
Loss of investigation evidence and reduced visibility.

Required Controls:

- Restricted log access.
- Audit trails.
- Integrity validation.
- Protected storage.

### T06 - Prompt Injection

Threat:
Malicious instructions appear in content processed
by the AI investigation assistant.

Potential Impact:
The AI may produce manipulated analysis or attempt
unauthorized actions.

Required Controls:

- Treat external content as untrusted.
- Separate instructions from collected evidence.
- Restrict AI permissions.
- Validate outputs.

### T07 - Unauthorized AI Tool Execution

Threat:
An AI agent requests an action outside its permissions.

Potential Impact:
Unauthorized access, disclosure, or system modification.

Required Controls:

- Deterministic permission checks.
- Tool allowlisting.
- Action validation.
- Human approval.
- Audit logging.

### T08 - Response Engine Compromise

Threat:
An attacker attempts to execute unauthorized
containment actions through the response engine.

Potential Impact:
Legitimate systems or accounts may be disrupted.

Required Controls:

- Separate response credentials.
- Role-based authorization.
- Approval requirements.
- Action auditing.
- Rollback where supported.

## 5. Trust Boundaries

The system will maintain separate trust boundaries
between:

1. Simulated enterprise systems.
2. Security event ingestion.
3. Detection and incident storage.
4. AI investigation services.
5. Response execution services.
6. Analyst interfaces.

Information crossing these boundaries must be
validated and authorized.

## 6. Security Design Principles

- Defense in depth.
- Least privilege.
- Secure defaults.
- Input validation.
- Authentication and authorization.
- Data minimization.
- Separation of duties.
- Protected audit records.
- Human oversight.
- Fail-safe response behaviour.

## 7. AI Security Requirements

- AI investigation starts with read-only access.
- AI-generated recommendations are not authorization.
- Tool execution requires deterministic policy validation.
- Untrusted documents and logs cannot override system
  instructions or security policies.
- Sensitive information must not be unnecessarily
  transmitted to external AI services.
- All approved response actions must be auditable.

## 8. Laboratory Safety

- Use Docker-based isolated environments.
- Use synthetic accounts and records.
- Test only authorized systems.
- Never use real employee credentials.
- Avoid exposing test services publicly.
- Do not perform uncontrolled external attack simulations.
- Keep response actions confined to the laboratory.

## 9. Initial Security Assumptions

- All initial enterprise identities are synthetic.
- The initial lab is controlled by the developer.
- Security events may contain malformed or malicious data.
- Detection rules may generate false positives.
- AI-generated analysis may be inaccurate.
- Security tools themselves may fail or become unavailable.

## 10. Limitations

This initial threat model is a starting point and does
not represent a complete assessment of a real financial
institution.

Further threat modelling will be required when adding
new data sources, integrations, AI capabilities, and
response mechanisms.

Threat scenarios and security controls will be updated
throughout development.
