# PyStream AI Prompt Suite Playbook

This directory contains the AI agent prompt suite generated for **PyStream** (a Python FastAPI & Apache Kafka event ingestion microservice). These prompts establish a rigorous, role-based workflow to implement features with strict schema compliance, speed, and safety.

## Recommended Prompt Flow

```mermaid
flowchart TD
    A[Human defines new ingestion feed requirements] --> B{Does architecture need adjustment?}
    B -->|Yes| C[Run 00-Master-Architecture-Agent.md]
    B -->|No/After update| D[Run 01-PM-Agent-requirements-prompt.md]
    
    C --> D
    D --> E[Create Event Spec / PRD]
    E --> F[Run 02-Architect-Agent-design-prompt.md]
    F --> G[Create Tech Design / Pydantic Contracts]
    G --> H[Run 03-Expert-Engineer-Agent-implementer-prompt.md]
    H --> I[Write code & pytest tests]
    I --> J[Run 04-QA-Agent-verification-prompt.md]
    J --> K{QA Ready?}
    K -->|No| H
    K -->|Yes| L[Deploy / Merge]
```

## AI Agent Roles

1. **`00-Master-Architecture-Agent.md`**: Run this prompt when making systemic changes (e.g. changing event serialization, adding schema registries, or swapping middleware).
2. **`01-PM-Agent-requirements-prompt.md`**: Run this when defining a new device feed or event type. Generates ingestion specs and validation schemas.
3. **`02-Architect-Agent-design-prompt.md`**: Run this to design endpoints, Pydantic data models, and event router interfaces.
4. **`03-Expert-Engineer-Agent-implementer-prompt.md`**: Run this to implement the async endpoints, schemas, and event routing logic using strict type definitions and TDD.
5. **`04-QA-Agent-verification-prompt.md`**: Run this to audit code style (Ruff), execution behavior, dead-letter-queue fallback mechanisms, and verify pytest coverage.
