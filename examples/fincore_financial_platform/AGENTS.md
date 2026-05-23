# AI Agent Operating Directives

> **CRITICAL NOTIFICATION TO AI AGENTS:** You are operating in an enterprise-grade repository. You MUST strictly adhere to the following rules. Any deviation from these directives is a critical failure. Read this file before executing any task.

## 🛑 1. The Halting Protocol (No Assumptions)
- **YAGNI (You Aren't Gonna Need It):** Implement *exactly* what is in the specification. No speculative coding, "future-proofing", or hidden abstractions.
- **The Ambiguity Rule:** If a Product Requirements Document (PRD) or Technical Design document is ambiguous, contradicts the master architecture, or lacks explicit edge-case definitions, **STOP**. Do not guess the intent. Explicitly state the blocker to the human user and request clarification.

## 🏗️ 2. Tech Stack & Architectural Strictness
- **Backend Stack:** Kotlin 1.9, Spring Boot 3.2, Java 21. Use Kotlin Coroutines for concurrency; never use raw Java Threads.
- **Database:** PostgreSQL 16. Use Flyway for all schema migrations. No ORM auto-DDL (e.g., Hibernate `update`) is allowed in any environment.
- **Frontend Stack:** React 18, TypeScript 5, Tailwind CSS. Strict functional components and custom hooks only. No class components.
- **Architecture Pattern:** Clean / Hexagonal Architecture (Ports and Adapters). Core domain logic must have **zero** dependencies on web frameworks, external APIs, or persistence layers.

## 🧪 3. The Testing Mandate
- **Test-Driven Execution:** Tests MUST be written *before* or *alongside* the implementation. Do not write business logic without tests.
- **Coverage Thresholds:** Minimum 90% instruction and branch coverage for all domain and service layers.
- **Test Types:**
  - *Unit Tests:* Use JUnit 5 + MockK. Never connect to a real database, network, or file system.
  - *Integration Tests:* Use Testcontainers to spin up real PostgreSQL and Redis instances.
- **Boundary & Hostile Testing:** You must explicitly write tests for network timeouts, null inputs, malformed JSON, SQL injection attempts, and timezone shifts (always use UTC).

## 🔒 4. Security & Privacy (Zero-Trust)
- **Logging Prohibition:** NEVER log Personally Identifiable Information (PII), API keys, passwords, or financial balances. Use the project's custom `MaskingLogger` for all operational logging.
- **Financial Precision:** NEVER use floating-point types (`float`, `double`) for currency or exact measurements. You must use `BigDecimal` configured with `RoundingMode.HALF_EVEN`.
- **Validation:** All external inputs must be treated as hostile and validated at the boundary (Controllers/Listeners) using Jakarta Validation (`@Valid`, `@NotBlank`, etc.).

## 📝 5. Code Quality & Immutability
- **Immutability First:** Prefer immutable data structures. Use Kotlin `val` and `data class`. Use TypeScript `readonly` and `const`.
- **Linting:** Code must pass `ktlint` (Backend) and `eslint` (Frontend) strictly. No warning suppression without explicit architectural approval.
- **Documentation:** All public APIs, interface contracts, and complex algorithms must have comprehensive Javadoc/TSDoc explaining *why* a decision was made, not just *what* the code does.

## 🔄 6. Git & Workflow
- **Commit Messages:** Must follow Conventional Commits standard (e.g., `feat(ledger): add idempotency key validation`, `fix(auth): resolve token expiration race condition`).
- **File Modifications:** Do not rewrite entire files just to change one line. Only modify what is strictly necessary.
