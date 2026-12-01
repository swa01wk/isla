# Architecture decision records

One ADR per significant choice, written when the choice is made. Template: docs/PROCESS.md, Templates → ADR.

## Index

| ADR | Decision | Status | Date | Decided by | Agent decision |
| --- | --- | --- | --- | --- | --- |
| [ADR-001](ADR-001-modular-monolith-workers-postgres-outbox.md) | Modular monolith with separate service identities, workers and a PostgreSQL outbox | Accepted | 2026-11-30 | Tech lead | — |
| [ADR-002](ADR-002-cloud-aws-mumbai.md) | Host the pilot on AWS in Asia Pacific (Mumbai), ap-south-1 | Accepted; phased by ADR-024; WAF placement amended by ADR-034 | 2026-11-30 | Product owner | — |
| [ADR-003](ADR-003-postgresql-on-rds.md) | Amazon RDS for PostgreSQL 17, with a schema per domain and a role per service identity | Accepted | 2026-11-30 | Product owner | — |
| [ADR-004](ADR-004-application-stack.md) | Next.js web app, FastAPI backend and Python workers in one repository | Accepted | 2026-11-30 | Tech lead | — |
| [ADR-005](ADR-005-postgres-job-queue-leases-fencing.md) | Background work on a PostgreSQL job queue with leases, fencing tokens and receipt reconciliation | Accepted | 2026-11-30 | Tech lead | #5 |
| [ADR-006](ADR-006-guest-identity-and-sign-in.md) | Guest identity and sign-in: in-house invite sessions with a personal recovery link; email magic links for account holders | Accepted | 2026-11-30 | Product owner | — |
| [ADR-007](ADR-007-venue-catalogue-and-osm-routing.md) | Venue data: an operator-curated catalogue, self-hosted OSRM on OpenStreetMap, and Google Maps URLs for outbound links | Accepted; amended by ADR-026 | 2026-11-30 | Product owner | — |
| [ADR-008](ADR-008-sse-streams-agui-and-approval-binding.md) | Server-Sent Events for workspace and run streams, AG-UI events, runs started by API commands, and approvals bound by server-issued action grants | Accepted | 2026-11-30 | Tech lead | #9 |
| [ADR-009](ADR-009-notifications-email-channel.md) | External notifications by opted-in email through Amazon SES; in-product inbox first | Accepted | 2026-11-30 | Tech lead | — |
| [ADR-010](ADR-010-research-separation-and-consent-filter.md) | Research runs behind a consent filter, in separate processes, schemas, buckets and keys | Accepted | 2026-11-30 | Tech lead | — |
| [ADR-011](ADR-011-first-party-product-analytics.md) | First-party product analytics: events from authoritative triggers through the outbox into PostgreSQL | Accepted | 2026-11-30 | Tech lead | — |
| [ADR-012](ADR-012-money-time-and-identifiers.md) | Money, time and identifier conventions in data and contracts | Accepted | 2026-11-30 | Tech lead | — |
| [ADR-013](ADR-013-authoritative-state-and-transactions.md) | Authoritative state lives in the control plane; one transaction per command; agents write only candidates | Accepted | 2026-11-30 | Tech lead | #1 |
| [ADR-014](ADR-014-harness-interface-and-checkpoints.md) | A thin, provider-neutral harness with step-boundary checkpoints and no delegation in the pilot | Accepted | 2026-11-30 | Tech lead | #2 |
| [ADR-015](ADR-015-contract-schemas-and-versioning.md) | JSON Schema 2020-12 and OpenAPI 3.1 for every contract; semantic versions; additive changes within a major | Accepted | 2026-11-30 | Tech lead | #3 |
| [ADR-016](ADR-016-tool-gateway-and-isolation.md) | A tool gateway that authorises every call in code, backed by database grants; pasted links fetched by an isolated service | Accepted | 2026-11-30 | Tech lead | #4 |
| [ADR-017](ADR-017-context-freshness-retrieval-memory.md) | Fresh, version-stamped context per inference; no shared agent memory; private values never reach a model except the owner's own note | Accepted | 2026-11-30 | Tech lead | #6 |
| [ADR-018](ADR-018-model-routing-budgets-residency.md) | Claude on Amazon Bedrock through the India geographic inference profile; capability routing, reserved budgets and in-region fallback | Superseded in part by ADR-025 (provider) | 2026-11-30 | Product owner | #7 |
| [ADR-019](ADR-019-artifacts-identity-provenance-verification.md) | Immutable, hashed artifacts with provenance; separate service identities; verifiers the agent cannot change | Accepted | 2026-11-30 | Tech lead | #8 |
| [ADR-020](ADR-020-substitutes-found-in-code.md) | Substitutes are found and validated in code over the catalogue; the model chooses among safe candidates and explains | Accepted | 2026-11-30 | Tech lead | — |
| [ADR-021](ADR-021-operational-security-retention-slos-dr.md) | Operations baseline: kill switches, retention by data class, availability and recovery targets, restore drills | Accepted; access-log retention added 2026-12-01 (Stage 2b) | 2026-11-30 | Tech lead | #10 |
| [ADR-022](ADR-022-initial-budget-caps.md) | Initial cost caps, allocations and review capacity for agent runs (Q-34) | Accepted (revised for GPT-6 Luna) | 2026-12-01 | Tech lead | — |
| [ADR-023](ADR-023-infrastructure-as-code-terraform.md) | Infrastructure as code with Terraform, one state per AWS account | Accepted; applies from the AWS phase | 2026-12-01 | Tech lead | — |
| [ADR-024](ADR-024-local-first-mvp-aws-target.md) | Build and run the initial MVP locally with Docker Compose; AWS stays the production target before recruiting | Accepted; local object storage amended by ADR-031 | 2026-12-01 | Product owner | — |
| [ADR-025](ADR-025-model-provider-gpt-6-luna.md) | Model provider: OpenAI GPT-6 Luna through the OpenAI API, `store: false`, data controls before participant data | Accepted | 2026-12-01 | Product owner | #7 |
| [ADR-026](ADR-026-maps-leaflet-osm-now-google-later.md) | Map display with Leaflet and OpenStreetMap tiles now; a planned switch to Google Maps | Accepted; tile source set by ADR-035 | 2026-12-01 | Product owner | — |
| [ADR-027](ADR-027-accessibility-and-client-test-profile.md) | WCAG 2.2 AA for every pilot screen; one device, network and browser profile for performance and E2E tests (Q-15, Q-16) | Accepted | 2026-12-01 | Tech lead | — |
| [ADR-028](ADR-028-availability-recovery-targets-and-error-budgets.md) | Availability 99.0%, RPO 24 h, RTO 4 h; request and probe SLIs; alerts on error-budget burn (Q-17) | Accepted | 2026-12-01 | Tech lead | #10 |
| [ADR-029](ADR-029-creator-evidence-and-small-cohort-suppression.md) | Creator-facing evidence shows a count only from three corroborated groups; KPI breakdowns suppress cells under three groups (Q-21) | Accepted | 2026-12-01 | Tech lead | — |
| [ADR-030](ADR-030-telemetry-stack-per-phase.md) | OpenTelemetry everywhere; Jaeger, Prometheus, Loki and Grafana locally; CloudWatch and X-Ray on AWS; no third-party APM | Accepted | 2026-12-01 | Tech lead | #10 |
| [ADR-031](ADR-031-local-object-storage-seaweedfs.md) | Local object storage with SeaweedFS instead of MinIO (amends ADR-024) | Accepted | 2026-12-01 | Tech lead | — |
| [ADR-032](ADR-032-runtimes-package-managers-and-pinning.md) | Node 26 LTS and Python 3.14; pnpm and uv with frozen lockfiles; exact pins, image digests, Renovate with a minimum release age | Accepted | 2026-12-01 | Tech lead | — |
| [ADR-033](ADR-033-web-client-architecture.md) | Web client: generated API client, one stream client, registry validated against the contract, a small service worker, shadcn/ui on Radix | Accepted | 2026-12-01 | Tech lead | #9 |
| [ADR-034](ADR-034-lean-aws-pilot-shape.md) | A lean AWS shape for the pilot: Graviton, one WAF at CloudFront with the ALB locked to it, staging without NAT, GuardDuty on | Accepted | 2026-12-01 | Tech lead, on the product owner's delegation | — |
| [ADR-035](ADR-035-self-hosted-osm-basemap-pmtiles.md) | Self-host the OpenStreetMap basemap as a PMTiles file; never use the public OSM tile server | Accepted | 2026-12-01 | Tech lead, on the product owner's delegation | — |

Decided by *Product owner*: choices that are expensive to reverse (cloud, database, venue data, guest identity, model provider), asked and approved in the Stage 2a thread on 2026-11-30; ADR-024–026 by the product owner on 2026-12-01. ADR-027–033 by the tech lead in Stage 2b (2026-12-01), and ADR-034–035 by the tech lead on the product owner's delegation the same day, including Q-15, Q-16, Q-17 and Q-21, which the product owner assigned to the tech lead. All others were decided by the tech lead and can be challenged in review.
