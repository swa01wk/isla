# ADR-024: Build and run the initial MVP locally; AWS stays the production target

Status: Accepted; Phase L object storage amended by [ADR-031](ADR-031-local-object-storage-seaweedfs.md) (SeaweedFS replaces MinIO, whose community images are no longer published)    Date: 2026-12-01
Owner: Tech lead · **Decided by the product owner on 2026-12-01** ("for the initial MVP, focus on local for now, but plan for AWS"). Phases ADR-002, ADR-003 and ADR-023; changes none of their decisions.

**Context.** ADR-002 and ADR-003 put every environment on AWS in ap-south-1, and ADR-023 manages it with Terraform. The product owner wants the first MVP to run locally, without AWS accounts or their lead times (SES production access, model access, IaC), while keeping AWS as the place the pilot will run. Participants' personal data must stay under the controls the design relies on (NFR-08, NFR-22, NFR-28, A-37).

**Decision.**
- **Phase L, local MVP (now):** the whole system runs with Docker Compose on a developer machine. It is used to build M0 and the feature milestones and to demo with **synthetic or team-member data only**. CI builds the same images and runs the end-to-end suite against the same Compose stack, so "staging" in M0's exit means that CI-built stack until Phase A.
- **Phase A, AWS (before recruiting):** staging, then production, in ap-south-1 exactly as ADR-002, ADR-003 and ADR-023 describe. **No real participant's personal data enters Isla before Phase A is live and the ADR-025 data controls are confirmed.** That is the participant-data gate.
- **Parity rules, so the move is configuration, not code:**
  - The same container images run in both phases.
  - All configuration comes from environment variables, with one documented contract.
  - Object storage goes through the S3 API.
  - Email goes through one `EmailSender` port: SMTP locally, SES on AWS.
  - The database roles, grants and RLS policies are identical; locally each role logs in with a password instead of IAM authentication.
  - The link fetcher's SSRF guards are in code, so they hold locally even without the AWS egress rules.

| Concern | Phase L (local, Docker Compose) | Phase A (AWS, ADR-002) |
|---|---|---|
| Web | `web` container (Next.js production build) | ECS Fargate behind CloudFront and WAF |
| API, workers | `api`, `research-api`, `worker`, `agent-worker`, `research-worker`, `consent-filter` from one image | Same image on ECS Fargate, one service each |
| Database | `postgres:17` with `schema.sql` roles | RDS for PostgreSQL 17 |
| Object storage | SeaweedFS (S3 API), buckets as in ADR-002 (ADR-031; was MinIO) | S3 with SSE-KMS |
| Email | Mailpit (captures every email; nothing leaves the machine) | Amazon SES |
| Routing | `osrm` containers (foot, car) on the Bengaluru extract | Same containers on ECS |
| Map display | Leaflet over a self-hosted OSM basemap (PMTiles, ADR-035) | Same, from S3 behind CloudFront, until the Google Maps switch (ADR-026) |
| Model | OpenAI API, GPT-6 Luna (ADR-025), development project | OpenAI API, India data-residency project with retention controls (ADR-025) |
| Secrets | `.env` (git-ignored), with `.env.example` committed | AWS Secrets Manager |
| Telemetry | OpenTelemetry collector → Jaeger, Prometheus, Loki, Grafana (ADR-030) | ADOT collector → X-Ray, CloudWatch (ADR-030) |
| Infrastructure | `compose.yaml` | Terraform (ADR-023) |

**Cut-over criteria (Phase L → A):**
1. Terraform plan is clean for staging and production.
2. RUNBOOK Phase A items are done.
3. The restore drill is run (ADR-021).
4. The ADR-025 data controls are approved.
5. The client's legal review is recorded (Q-37).

The cut-over is its own milestone in PLAN.md (Stage 3), before recruiting.

**Alternatives.** AWS from day one (ADR-002 as written): costs account set-up and lead time before any code runs. A PaaS for the MVP: a second hosting target to learn and leave.

**Consequences.**
- Easier: M0 starts without cloud accounts; developers and Cursor run the full system locally.
- Harder: the AWS-specific parts (IAM, SES, CloudFront, backups to ap-south-2) are first exercised at cut-over, so the cut-over milestone needs its own test pass.
- Must now: `compose.yaml`, `.env.example` and the role-initialisation script in M0, plus the participant-data gate in the recruiting checklist.

**Verification.** M0: `make up` starts the stack and the walking skeleton passes end to end, with magic-link emails visible in Mailpit. Cut-over: the same E2E suite passes against AWS staging.

**Rollback.** Moving to AWS earlier only means starting Phase A sooner.
