# SentinelForge - Agent Instructions

## 1. Project Objective

Build SentinelForge, an AI-aware enterprise threat detection,
investigation, and controlled response platform.

The project focuses on:

- Enterprise cybersecurity monitoring
- Threat detection and event correlation
- Security investigation
- Security automation
- AI application and agent security
- Automated security validation

## 2. Development Rules

1. Implement one milestone at a time.
2. Never skip an incomplete milestone.
3. Do not implement the entire application at once.
4. Explain unfamiliar cybersecurity concepts.
5. Explain architectural decisions and trade-offs.
6. Write tests for every significant feature.
7. Prefer modular, maintainable Python code.
8. Avoid unnecessary dependencies.
9. Document assumptions and limitations.
10. Do not mark work complete without test evidence.

## 3. Learning Requirements

For every implementation task, explain:

- The problem being solved.
- Relevant cybersecurity concepts.
- Architecture and data flow.
- Important functions and code changes.
- Security implications.
- Testing strategy.
- Potential weaknesses and improvements.

The developer is learning cybersecurity while building
this project. Do not assume advanced security knowledge.

## 4. Security Requirements

- Use an isolated laboratory environment.
- Use synthetic identities and data.
- Never target systems without authorization.
- Never expose credentials or secrets.
- Follow least-privilege principles.
- Treat collected logs and external content as untrusted.
- Maintain an auditable record of response actions.
- Require approval for containment actions.
- AI investigation must initially be read-only.
- AI must not independently authorize security actions.

## 5. Testing Requirements

Include appropriate:

- Unit tests
- Integration tests
- Negative tests
- Regression tests

Validate both expected detections and benign activity.

Measure false positives and false negatives where applicable.

## 6. Coding Standards

- Python with type hints.
- Clear naming conventions.
- Small, focused functions.
- Appropriate exception handling.
- Structured logging.
- Input validation.
- Meaningful documentation.
- No hardcoded secrets.

## 7. Git Practices

- Use meaningful commit messages.
- Keep changes focused.
- Do not commit credentials, local environments,
  generated caches, or sensitive data.
- Review changes before committing.

## 8. Important Development Instruction

Before implementing any task:

1. Read the relevant project documentation.
2. Explain the proposed implementation.
3. Identify dependencies and security considerations.
4. Present a testing strategy.

Do not proceed to unrelated features.

The developer must understand the implementation
before a milestone can be considered complete.
