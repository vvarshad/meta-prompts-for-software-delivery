# Product Vision & Mission Template

> [!NOTE]
> **Instructions for the developer:** This file serves as the product-level single source of truth for your repository. AI agents will read this file first to understand your business goals, target audience, key metrics, and scope boundaries before proposing specifications, designs, or code changes. Fill in the sections below with your project's specific details.

## 🌍 Vision
*Describe the ultimate long-term aspiration of the product. Where does it want to be in the future, and what is the overarching dream?*
- **[Insert Vision Statement]**
  *Example:* To build the most resilient, developer-friendly, and secure enterprise financial orchestration platform that automates high-volume ledger transactions with zero reconciliation errors.

## 🎯 Mission
*Define the current core purpose of the product. What does it do, who does it serve, and how does it achieve its goals today?*
- **[Insert Mission Statement]**
  *Example:* Our product, **[AppName]**, is a centralized ledger and API gateway integrating multiple banking providers and payment gateways. Our mission is to provide 99.999% uptime, guarantee ACID compliance on all financial ledgers, and offer a frictionless developer experience for downstream B2B consumers.

## 👥 Target Audience & User Personas
*Identify the primary users, integrators, or operational teams who interact with this product, as this helps the AI design appropriate user experiences and interfaces.*
- **[Persona Name, e.g., Operations Team]**: [What they need from the product, e.g., Real-time dashboards, audit trails, and zero-latency reporting on reconciliation states.]
- **[Persona Name, e.g., B2B Developer]**: [What they need from the product, e.g., Stable, backward-compatible APIs with predictable rate limits and clear documentation.]

## 📈 Key Business Metrics (KPIs)
*List the core measurable metrics that define product success. AI agents will use these to optimize performance trade-offs.*
- **[KPI Name, e.g., Transaction Throughput]**: [Target value / SLA, e.g., Support 10,000 TPS during peak load without degradation.]
- **[KPI Name, e.g., Latency]**: [Target value / SLA, e.g., End-to-end ledger settlement in under 500ms.]
- **[KPI Name, e.g., Error Rate]**: [Target value / SLA, e.g., < 0.01% API failure rate.]

## 🛡️ Core Product Principles
*State the fundamental rules that must never be violated when designing features or writing code.*
1. **[Principle Name, e.g., Security First]**: [Details, e.g., PII and PCI data must be tokenized at the edge. Plain-text financial data is strictly prohibited in logs, telemetry, or unencrypted storage.]
2. **[Principle Name, e.g., Idempotency by Default]**: [Details, e.g., Every state-mutating API MUST be idempotent. Clients must supply an `Idempotency-Key` header.]
3. **[Principle Name, e.g., Graceful Degradation]**: [Details, e.g., If downstream APIs fail, the system must queue, retry with exponential backoff, and explicitly alert, rather than dropping requests.]

## 🚫 Non-Goals (What we are NOT building)
*Define what the product is explicitly NOT building. This is crucial for stopping AI agents from over-engineering or introducing out-of-scope features.*
- We are *not* building [e.g., a consumer-facing retail banking application].
- We are *not* supporting [e.g., cryptocurrency or unregulated asset classes].
- We are *not* integrating with [e.g., custom identity providers (we strictly rely on enterprise SSO/OIDC)].
