# AI Agent Operating Directives - PyStream

> **CRITICAL NOTIFICATION TO AI AGENTS:** You are operating in an enterprise-grade repository. You MUST strictly adhere to the following rules. Any deviation from these directives is a critical failure. Read this file before executing any task.

## 1. Project Overview & Architecture
- **Backend Stack:** Python 3.11+, FastAPI, Pydantic v2, Ruff. Use `asyncio` for all network I/O.
- **Database / Brokers:** Redis (caching), Apache Kafka / Redpanda (streaming queue).
- **Architectural Style:** Clean Architecture. Core business logic (domain layer) must remain separate from FastAPI endpoints and Kafka router implementations.

## 2. Development & Operational Commands
- **Install Dependencies:** `pip install -r requirements.txt` (or `poetry install`)
- **Run Locally (Dev Server):** `fastapi dev main.py` or `uvicorn main:app --reload`
- **Execute Tests:** `pytest`
- **Lint Code:** `ruff check .`
- **Format Code:** `ruff format .`

## 3. Coding Style & Conventions
- Enforce strict PEP 8 compliance.
- Use Pydantic models for all request/response body schemas and setting configurations. Enforce strict type validation (`strict=True`).
- All asynchronous functions must use native `async` and `await`. Never use blocking library calls inside asynchronous code paths (use `run_in_executor` if blocking calls are unavoidable).

## 4. The Halting Protocol (No Assumptions)
- **YAGNI:** Implement *only* the requirements defined in the spec.
- **Ambiguity Rule:** If an ingestion schema definition or routing logic is unclear, **STOP** and ask the human user. Do not make assumptions on event structures.
- **Dependencies:** Never add new PyPI dependencies to `pyproject.toml` or `requirements.txt` without human consent.

## 5. Testing & Quality Gates
- **Test-Driven:** Implement pytest unit and integration tests for every new event router or schema validator.
- **Coverage Threshold:** Enforce a minimum of 90% code coverage.
- **Hostile Inputs:** Write tests for malformed JSON, schema mismatches, oversized payloads, network disconnects, and Kafka producer timeouts.

## 6. Security, Privacy & Pitfalls
- **No Sensitive Log Ingestion:** Never log payloads containing raw user authentication headers or private device keys.
- **Precision Numeric Types:** Use the Python `decimal.Decimal` module for any coordinate calculations or float math where accuracy is critical.
- **Boundary Validation:** Every endpoint must validate input payloads using Pydantic validators before invoking domain use-cases.

## 7. Workflow & Git
- **Commit Format:** Conventional Commits (e.g., `feat(ingest): add schema validation middleware`).
- **Focused Edits:** Perform clean, minimal modifications. Do not touch files unrelated to the task at hand.
