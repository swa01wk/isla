# ADR-030: Telemetry with OpenTelemetry everywhere; Jaeger, Prometheus, Loki and Grafana locally; CloudWatch and X-Ray on AWS; no third-party APM

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · Decided by the tech lead (Stage 2b)

**Context.** PROCESS.md (*Observability*) asks for OpenTelemetry traces from frontend to backend to agent to database with one trace ID per request, structured JSON logs with trace and request IDs and redacted PII, rate-errors-duration metrics for every endpoint and job, agent telemetry per run, and SLO alerts on error-budget burn. NFR-04 needs p50, p95 and failure counts per journey; NFR-09 and NFR-25 forbid PII and private values in logs and traces; NFR-12 forbids covert tracking. ADR-002 named "OpenTelemetry collector exporting to Amazon CloudWatch" for AWS; ADR-024 named "OpenTelemetry collector + Jaeger" for the local stack. Neither chose metrics, logs, dashboards or alert tooling, and the local stack had nowhere to keep metrics or logs.

**Decision.**
- **Instrumentation (both phases):** OpenTelemetry SDKs only.
  - Python processes: the OTel SDK with FastAPI, SQLAlchemy, psycopg and httpx instrumentation, plus manual spans for jobs, outbox relay, harness steps, tool calls and model calls.
  - Next.js server: the OTel Node SDK.
  - Browser: no telemetry SDK. The web client sends a W3C `traceparent` on every API call, so a user action and its server work share one trace. Web vitals and client errors go to a first-party endpoint (OBSERVABILITY.md), never to a third party.
  - Trace context is carried through outbox events and job payloads (NFR-25).
- **Phase L (Docker Compose):** OpenTelemetry Collector (contrib distribution) → **Jaeger v2** (traces), **Prometheus** (metrics) and **Loki** (logs), with **Grafana** for dashboards and alert rules. Dashboards and alert rules are files in the repo, provisioned at start-up, so the alert logic is tested locally before AWS.
- **Phase A (AWS):** one AWS Distro for OpenTelemetry (ADOT) collector service per environment, receiving OTLP from every task over the private network:
  - traces → AWS X-Ray (viewed in CloudWatch);
  - metrics → CloudWatch through the embedded metric format;
  - logs → CloudWatch Logs through the ECS `awslogs` driver (stdout JSON), so a collector outage loses no logs.
  - Dashboards and alarms are Terraform (ADR-023); alarms notify on-call through Amazon SNS email.
- **Redaction in two layers:** an allow-list of log fields and span attributes in the SDK wrapper, then a collector processor that drops or hashes any attribute not on the allow-list (OBSERVABILITY.md, *PII redaction*).
- **Sampling:** 100% of traces in the pilot (volume is small); the availability probe (ADR-028) is sampled at 10%.
- **No third-party APM or error tracker** (Datadog, New Relic, Sentry and similar): telemetry would leave our boundary, some processors store data outside India, and the pilot does not need them.

**Alternatives.**
- *Grafana Cloud or Datadog for both phases:* one tool everywhere, but a third-party processor for data that includes pseudonymous IDs and request metadata, and a monthly fee. Rejected for the pilot.
- *Amazon Managed Prometheus and Managed Grafana in Phase A:* same tools as local, but a minimum monthly cost per workspace user and more moving parts than CloudWatch. Revisit if CloudWatch metric costs grow past the estimate in TECH_STACK.md.
- *Jaeger only, locally:* traces only; developers could not test metrics or alert rules before AWS. Rejected.

**Consequences.** Alert rules exist twice: PromQL locally and CloudWatch metric math in Terraform. Both are generated from one rule table in OBSERVABILITY.md and checked by a test that the two sets name the same alerts with the same thresholds. Metric cardinality must stay low, because CloudWatch charges per metric.

**Verification.** M0 walking skeleton: one request shows one trace from web to database in Jaeger with logs linked by trace ID; a redaction test seeds synthetic PII and a ₹620 ceiling and scans Jaeger, Loki and Prometheus (NFR-08, NFR-09). Cut-over: the same test against X-Ray and CloudWatch Logs.

**Rollback.** Exporters are collector configuration; moving to another backend changes the collector, not the code.
