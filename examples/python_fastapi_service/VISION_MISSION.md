# Product Vision & Mission - PyStream

> **Note to Developers/AI Agents:** This document serves as the absolute north star for all product decisions, requirements gathering, and architectural trade-offs.

## 🌍 Vision
To provide the fastest, most reliable, and secure real-time data ingestion and event-streaming service for enterprise IoT fleets.

## 🎯 Mission
Our product, **PyStream**, is a high-performance event-ingestion microservice. Our mission is to ingest JSON payload streams from millions of concurrent IoT devices, validate payload schemas in real time, and route them to Apache Kafka/Redpanda with sub-10ms processing latency and zero message loss.

## 👥 Target Audience & User Personas
- **Fleet Operators:** Need high-level dashboard visualizations of message rates, device connections, and processing delays.
- **Embedded Software Engineers:** Integrate fleet devices with PyStream using optimized gRPC or WebSocket protocols.
- **Data Analysts:** Rely on the integrity and schema-conformance of messages loaded into the data lake.

## 📈 Key Business Metrics (KPIs)
- **Ingestion Scale:** Support up to 50,000 requests per second at peak.
- **Processing Latency:** Median end-to-end ingestion latency under 5ms.
- **Reliability:** 99.99% successful message routing rate.

## 🛡️ Core Product Principles
1. **Schema Strictness:** Any message failing structural validation must be immediately routed to a dead-letter queue (DLQ) with schema violation metadata.
2. **Backpressure Awareness:** If downstream brokers (Kafka) throttle ingestion, the service must apply backpressure to clients rather than memory-buffering payloads indefinitely.
3. **Auditability:** Every ingestion pipeline must generate distinct audit logs for billing and fleet usage tracing.

## 🚫 Non-Goals
- We are *not* building a data warehouse or long-term storage engine (hot storage ingestion only).
- We are *not* handling device authentication setup (auth tokens are validated via an external Auth service).
