# FinCore AI Prompt Suite Playbook

This directory contains a project-specific AI agent prompt suite generated for **FinCore** (an enterprise-grade JVM & React financial orchestration platform). These prompts establish a highly disciplined, role-based workflow ensuring Clean/Hexagonal Architecture boundaries, strict security compliance, and comprehensive testing.

---

## Recommended Prompt Flow

The diagram below outlines how the core and specialist agents collaborate to deliver a feature end-to-end.

```mermaid
flowchart TD
    A[Human defines new feature requirements] --> B{Does architecture need adjustment?}
    B -->|Yes| C[Run 00-Master-Architecture-Agent.md]
    B -->|No/After update| D[Run 01-PM-Agent-requirements-prompt.md]
    
    C --> D
    D --> E[Create Feature Spec / PRD]
    
    E --> F{Requires Security Review?}
    F -->|Yes| G[Run 06-Security-Compliance-Specialist-Agent.md]
    F -->|No| H{Requires Downstream Bank API?}
    G --> H
    
    H -->|Yes| I[Run 05-Provider-Integration-Specialist-Agent.md]
    H -->|No| J[Run 02-Architect-Agent-design-prompt.md]
    I --> J
    
    J --> K[Create Technical Design TDD / Contracts]
    K --> L[Run 03-Expert-Engineer-Agent-implementer-prompt.md]
    L --> M[Write code, Flyway migrations, and tests]
    
    M --> N[Run 04-QA-Agent-verification-prompt.md]
    N --> O{QA Ready?}
    O -->|No| L
    O -->|Yes| P[Deploy / Merge]
```

---

## AI Agent Roles

### Core Prompts
1. **`00-Master-Architecture-Agent.md`**: Run this prompt when making systemic, global architectural changes (e.g. altering Clean Architecture packaging standards, changing tech stacks, or adjusting global security/PII policies).
2. **`01-PM-Agent-requirements-prompt.md`**: Run this to write B2B API specs, reconciliation rules, transaction schemas, and BDD acceptance criteria.
3. **`02-Architect-Agent-design-prompt.md`**: Run this to design the Hexagonal component structures (Ports & Adapters), PostgreSQL DDLs, and idempotency state machines.
4. **`03-Expert-Engineer-Agent-implementer-prompt.md`**: Run this to write Kotlin/Spring Boot backend code, React frontend hooks/components, and run TDD testing (JUnit 5, MockK, Testcontainers).
5. **`04-QA-Agent-verification-prompt.md`**: Run this to run pre-release audits on coverage, hostile bounds (timeouts, SQL injection), UTC timezone validation, and masking logger compliance.

### Specialist Prompts
6. **`05-Provider-Integration-Specialist-Agent.md`**: Run this specialist prompt when integrating third-party bank APIs, webhooks, or payment gateways. It specializes in exponential backoffs, circuit breakers, rate limits, and external error code mapping.
7. **`06-Security-Compliance-Specialist-Agent.md`**: Run this specialist prompt to audit sensitive routes, verify edge tokenization of PII/PCI, check RBAC scopes, and ensure compliance with SOC2 data handling guidelines.

---

## Documentation Architecture & Ownership

The table below maps which agents are responsible for reading, creating, or updating project documentation:

| Document Category | Target Path | Owner Agent | Reader Agents |
| :--- | :--- | :--- | :--- |
| **Global Architecture** | `docs/architecture/` | `00-Master-Architecture-Agent.md` | All Agents |
| **Feature Spec / PRD** | `docs/specs/` | `01-PM-Agent-requirements-prompt.md` | `02`, `03`, `05`, `06` |
| **Tech Design (TDD)** | `docs/designs/` | `02-Architect-Agent-design-prompt.md` | `03`, `04`, `06` |
| **Provider Designs** | `docs/designs/integrations/` | `05-Provider-Integration-Specialist-Agent.md` | `02`, `03`, `04` |
| **Security Audits** | `docs/security/` | `06-Security-Compliance-Specialist-Agent.md` | `00`, `02`, `04` |
| **QA Audit Reports** | `docs/qa/` | `04-QA-Agent-verification-prompt.md` | `03`, Human |

---

## Operating Guidelines for Human Operators

1. **Keep Context Clean:** When invoking an agent, ensure only the relevant files specified in the **Mandatory Context** section of that agent's prompt are passed in the session.
2. **Obey the Halting Protocol:** If an agent raises a blocker or identifies ambiguity in a specification, do not urge it to "try its best". Resolve the design ambiguity or update the upstream document first.
3. **Run Specialist Prompts Early:** If a feature involves external bank endpoints or touches PII (like bank account details), run `05` and `06` immediately after the PM requirements are drafted. Do not wait for implementation to verify security.
4. **Never Skip QA Verification:** Before merging any feature branch, execute the `04-QA-Agent` verification and ensure all requirements are marked as `PASSED`.
