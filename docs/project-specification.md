# SentinelForge - Project Specification

**Version:** 0.1
**Status:** Initial specification
**Project Type:** Cybersecurity Engineering
**Primary Language:** Python

## 1. Project Overview

SentinelForge is an AI-aware enterprise threat detection,
investigation, and controlled response platform.

It aims to improve enterprise security visibility by
collecting information from endpoints, networks,
identities, applications, and AI-powered systems.

The platform will detect suspicious activities,
correlate related events into security incidents,
assist security investigations, and support controlled
incident-response automation.

## 2. Problem Statement

Organizations face increasingly sophisticated
cybersecurity threats involving compromised identities,
unauthorized access, malicious network activity,
data exfiltration, and attacks against AI applications.

AI-assisted techniques can accelerate and scale
these activities.

Security information is frequently distributed across
different monitoring and infrastructure systems.

This makes identifying relationships between security
events and responding effectively more challenging.

SentinelForge aims to provide a modular platform that
collects, normalizes, detects, correlates, investigates,
and responds to suspicious security activity.

## 3. Primary Objectives

1. Centralize security event collection.
2. Normalize events from different sources.
3. Detect suspicious behaviour using configurable rules.
4. Correlate related events into incidents.
5. Map relevant detections to MITRE ATT&CK.
6. Provide evidence-based security investigations.
7. Implement controlled incident-response automation.
8. Protect AI applications and agent interactions.
9. Evaluate detection effectiveness through testing.

## 4. Initial Enterprise Environment

The initial laboratory will simulate a fictional
organization named Acme Financial Services.

The environment will include:

- Employee Linux workstation
- Internal application and API
- Synthetic customer records
- AI-powered support assistant
- Network monitoring sensor
- Centralized security monitoring
- SentinelForge security services

The laboratory will use Docker-based isolation.

All identities, credentials, records, and attack
scenarios will be synthetic.

## 5. Project Scope

### In Scope

- Linux endpoint monitoring
- Network security monitoring
- Authentication event monitoring
- Application event monitoring
- Security event normalization
- Configurable threat detection
- Event correlation
- Incident investigation
- AI-assisted investigation
- Controlled response automation
- AI-agent security gateway
- Automated security testing
- Security reporting and dashboard

### Out of Scope Initially

- Production banking integration
- Guaranteed prevention of all cyberattacks
- Building an antivirus engine
- Developing a foundation AI model
- Unrestricted autonomous response
- Real customer information
- Unauthorized external security testing
- Enterprise-scale cloud deployment

## 6. Initial Technology Choices

| Area                  | Technology            |
| --------------------- | --------------------- |
| Programming           | Python                |
| Backend API           | FastAPI               |
| Data validation       | Pydantic              |
| Database              | PostgreSQL            |
| Containerization      | Docker                |
| Lab orchestration     | Docker Compose        |
| Endpoint monitoring   | Wazuh                 |
| Network detection     | Suricata              |
| Network analysis      | Zeek and Wireshark    |
| Detection rules       | Sigma                 |
| Threat mapping        | MITRE ATT&CK          |
| AI security reference | MITRE ATLAS and OWASP |
| Dashboard             | Streamlit             |
| Testing               | pytest                |
| CI/CD                 | GitHub Actions        |

These are proposed technologies. Their integration
will be introduced incrementally.

## 7. Core Architecture

The proposed platform consists of:

1. Security event sources
2. Event ingestion
3. Event normalization
4. Detection engine
5. Event correlation engine
6. Incident management
7. Threat intelligence mapping
8. AI investigation assistant
9. AI security gateway
10. Policy-controlled response engine
11. Security operations dashboard

## 8. Initial Security Scenarios

| ID    | Scenario                          | Expected Behaviour                |
| ----- | --------------------------------- | --------------------------------- |
| SF-01 | Repeated failed authentication    | Generate identity alert           |
| SF-02 | Suspicious successful login       | Flag unusual authentication       |
| SF-03 | Unexpected privileged access      | Detect privilege-related activity |
| SF-04 | Suspicious internal communication | Identify abnormal traffic         |
| SF-05 | Unusual data transfer             | Flag potential data exfiltration  |
| SF-06 | AI prompt injection               | Apply AI security controls        |
| SF-07 | Unauthorized AI tool invocation   | Reject prohibited action          |
| SF-08 | Multiple related events           | Correlate into an incident        |

All scenarios will be tested using authorized,
controlled laboratory simulations.

## 9. Security Principles

- Least privilege
- Defense in depth
- Secure defaults
- Input validation
- Event traceability
- Data minimization
- Human approval for containment
- Separation of AI recommendations and execution
- Auditable response operations

## 10. Development Milestones

M0 - Project definition and threat modelling

M1 - Security lab and event ingestion

M2 - Security data-source integration

M3 - Threat detection engine

M4 - Event correlation and incident management

M5 - Controlled security response automation

M6 - AI-assisted investigation

M7 - AI-agent security gateway

M8 - Testing, evaluation, and enterprise readiness

## 11. Success Criteria

The platform should demonstrate:

- Successful collection of security events
- Correct event normalization
- Detection of selected suspicious scenarios
- Correlation of related security events
- Evidence-based incident investigation
- Controlled and auditable response actions
- Rejection of unauthorized AI-agent actions
- Automated testing and regression validation

Evaluation metrics will include:

- Detection precision
- Detection recall
- False-positive rate
- Mean time to detect
- Mean time to contain
- Tested MITRE ATT&CK coverage
- Response success rate

## 12. Development Philosophy

SentinelForge will be developed using an
AI-assisted, learning-driven engineering approach.

The developer must understand the cybersecurity
concepts, architecture, implementation, and testing
associated with each milestone.

Existing security technologies will be integrated
where appropriate instead of unnecessarily
reimplementing established security capabilities.

Each milestone requires working functionality,
automated tests, evidence, and documentation
before progression.
