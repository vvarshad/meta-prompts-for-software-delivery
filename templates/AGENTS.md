# AI Agent Operating Directives (AGENTS.md Template)

> [!IMPORTANT]
> **CRITICAL NOTIFICATION TO AI AGENTS:** You are operating in an enterprise-grade repository. You MUST strictly adhere to the rules, commands, and architectural constraints defined in this file. Read this file before executing any task.

## 1. Project Overview & Architecture
*Provide a brief summary of the project's purpose and its structural model (e.g., Clean Architecture, Hexagonal, Monolithic, Microservices) so the AI maintains codebase design patterns.*
- **Backend Stack:** [E.g., Kotlin 1.9, Spring Boot 3.2, Java 21]
- **Frontend Stack:** [E.g., React 18, TypeScript 5, Tailwind CSS]
- **Database / Storage:** [E.g., PostgreSQL 16, Redis]
- **Architectural Style:** [E.g., Hexagonal Architecture (Ports and Adapters) / Domain-Driven Design (DDD)]
- **Core Abstractions:** [E.g., Domain models must have zero dependencies on external frameworks, databases, or libraries.]

## 2. Development & Operational Commands
*Specify the exact commands needed to install dependencies, run locally, test, lint, and format. AI agents will run these commands during execution and verification phases.*
- **Install Dependencies:** `[E.g., npm install]`
- **Run Locally (Dev Server):** `[E.g., npm run dev]`
- **Execute Tests:** `[E.g., npm run test]`
- **Lint Code:** `[E.g., npm run lint]`
- **Format Code:** `[E.g., npm run format]`

## 3. Coding Style & Conventions
*Detail the syntax patterns, framework preferences, and language conventions that this codebase enforces.*
- **Backend Conventions:**
  - [E.g., Use functional or object-oriented design standards.]
  - [E.g., Always use async/await for asynchronous workflows instead of nested callbacks.]
- **Frontend Conventions:**
  - [E.g., Use strict functional components and custom React hooks only. No class components.]
  - [E.g., Keep state management centralized and separated from the presentation layer.]
- **Language / Typings:**
  - [E.g., Enforce strict TypeScript types. Prefer immutable bindings (`const` / `readonly`).]

## 4. The Halting Protocol (Ambiguity & Scope Rules)
*Explicit instructions telling the AI when it MUST stop coding and ask for human verification to avoid costly errors.*
- **YAGNI (You Aren't Gonna Need It):** Implement *only* the requested features. Do not add speculative code, extra configuration parameters, or unrequested abstractions.
- **Ambiguity Escalation:** If a requirements document (PRD) is ambiguous, lacks edge-case logic, or contradicts this file, **STOP**. Do not guess the user's intent. Ask the user for clarification.
- **Dependency Restriction:** Never install external libraries or add new package dependencies without explicit developer approval.

## 5. Testing & Quality Gates
*Define the testing expectations, coverage targets, and test setup.*
- **Test-Driven Execution:** Enforce that tests are written alongside or before the implementation code.
- **Coverage SLA:** [E.g., Minimum 90% branch and instruction coverage on service and domain files.]
- **Boundary & Hostile Testing:** Explicitly test for network timeouts, bad inputs, SQL injection attempts, null references, and timezone offsets (always use UTC).

## 6. Security, Privacy & Pitfalls
*Prevent security leaks and common coding bugs.*
- **PII & Secret Logging:** NEVER log passwords, tokens, API keys, or Personally Identifiable Information (PII). Use custom masking utilities for logs.
- **Float Precision:** NEVER use floating-point types (`float` or `double`) for exact numeric or currency calculations. [E.g., Use JavaScript `BigInt` or Java `BigDecimal`].
- **Input Sanitization:** Treat all external API inputs, webhooks, and request parameters as hostile and validate them strictly at the boundary.

## 7. Workflow & Git Conventions
- **Commit Format:** Enforce [Conventional Commits](https://www.conventionalcommits.org/) (e.g., `feat(ledger): add idempotency validation`).
- **Minimal Changes:** Do not rewrite whole files or reformat unrelated code. Make focused, surgical modifications.
