# Tech stack: Isla

Stage 2b, 2026-12-01 · Draft for Gate G2 · Decisions: [docs/adr/](../adr/README.md) · Phases: [ADR-024](../adr/ADR-024-local-first-mvp-aws-target.md) (Phase L local, Phase A AWS) and [ADR-026](../adr/ADR-026-maps-leaflet-osm-now-google-later.md) (Phase G Google Maps)

**How to read the versions.** Each tool links to the ADR that chose it. The *M0 pin* is the exact version the M0 lockfiles, Compose file and Dockerfiles start from ([ADR-032](../adr/ADR-032-runtimes-package-managers-and-pinning.md)). Versions marked ✓ were checked against the project's release notes or registry on 2026-12-01. Versions marked *(confirm)* are the line we commit to; the M0 spec records the exact patch on the day the lockfile is created, at or above the version shown and within the same minor. After M0 the lockfiles are the source of truth and this table is updated with each upgrade spec.

## Tools and versions per layer

### Shared by both phases

| Layer | Tool | M0 pin | Used for | ADR |
|---|---|---|---|---|
| Runtime (web) | Node.js LTS | 26.x LTS ✓ (26 is the active LTS line) | `web` build and server | [ADR-032](../adr/ADR-032-runtimes-package-managers-and-pinning.md) |
| Runtime (Python) | CPython | 3.14.10 ✓ | `api`, `research-api`, all workers, `link-fetcher` | ADR-032 |
| Package managers | pnpm; uv | pnpm 11.x *(confirm)*; uv latest 0.x *(confirm)* | Frozen lockfiles in CI | ADR-032 |
| Web framework | Next.js (App Router) | 16.4.5 ✓ | Public SSR pages, workspace client app, consoles | [ADR-004](../adr/ADR-004-application-stack.md) |
| UI library | React, React DOM | 19.3.0 ✓ (or the version Next.js 16.4 declares as peer) | Components | ADR-004 |
| Language | TypeScript | 5.9 or newer stable *(confirm)* | Web app | ADR-004 |
| Styling and components | Tailwind CSS; shadcn/ui on Radix primitives | Tailwind 4.3.5 ✓; shadcn/ui components copied into the repo (no runtime version); Radix versions from the lockfile | Tokens from `docs/design/tokens.md`; accessible primitives | ADR-004, [ADR-033](../adr/ADR-033-web-client-architecture.md) |
| Client data | TanStack Query; generated OpenAPI client | TanStack Query 5.x *(confirm)*; generator from the lockfile | Server state, commands with idempotency keys | ADR-033 |
| Registry validation | Ajv (JSON Schema 2020-12) | 8.x *(confirm)* | Validates `UiPayload` against `components.schema.json` in the browser | ADR-033, [ADR-015](../adr/ADR-015-contract-schemas-and-versioning.md) |
| **AG-UI, web** | `@ag-ui/core` | **0.0.58** *(latest published at the time of writing; confirm at M0)* | AG-UI event types and schemas for the stream client | [ADR-008](../adr/ADR-008-sse-streams-agui-and-approval-binding.md), ADR-033 |
| **AG-UI, server** | `ag-ui-protocol` (Python) | **0.1.18** *(latest seen; confirm at M0)* | Event models and SSE encoding in the `streams` projector | ADR-008 |
| AG-UI protocol | AG-UI core event set | 1.x core events, fields verified 2026-12-01 (ADR-008) | The vocabulary of both streams; no reasoning, sub-agent or chunk events | ADR-008 |
| Map display | Leaflet; react-leaflet; protomaps-leaflet | Leaflet 1.9.4 ✓ (2.0 is still in beta); react-leaflet 5.0.0 ✓; protomaps-leaflet 5.1.0 ✓ | `MapView` over our self-hosted basemap | [ADR-026](../adr/ADR-026-maps-leaflet-osm-now-google-later.md), [ADR-035](../adr/ADR-035-self-hosted-osm-basemap-pmtiles.md) |
| API framework | FastAPI; Pydantic; Uvicorn | FastAPI 0.163.1 ✓; Pydantic 2.x ≥ 2.12 *(confirm)*; Uvicorn 0.x *(confirm)* | `api`, `research-api` | ADR-004 |
| Data access | SQLAlchemy; Alembic; psycopg | SQLAlchemy 2.1.8 ✓; Alembic 1.x *(confirm)*; psycopg 3.x *(confirm)* | Core and ORM, forward-only migrations, IAM auth on RDS | ADR-004, [ADR-003](../adr/ADR-003-postgresql-on-rds.md) |
| Job queue, outbox | In-house on PostgreSQL | — (our code) | Leases, fencing, outbox relay | [ADR-005](../adr/ADR-005-postgres-job-queue-leases-fencing.md) |
| Agent harness | In-house thin harness; `ModelPort`, `ToolPort` | — (our code) | Bounded runs, checkpoints | [ADR-014](../adr/ADR-014-harness-interface-and-checkpoints.md), [ADR-016](../adr/ADR-016-tool-gateway-and-isolation.md) |
| Model SDK | `openai` (Python) | 3.41.0 ✓ | Responses API adapter, `store: false` | [ADR-025](../adr/ADR-025-model-provider-gpt-6-luna.md) |
| Model | OpenAI GPT-6 Luna (`gpt-6-luna`) | Route strings `openai:gpt-6-luna:effort=low|medium|high` | All task types (nine since CR-01; efforts in ADR-025) | ADR-025, [ADR-018](../adr/ADR-018-model-routing-budgets-residency.md) (routing rules) |
| Contract validation | jsonschema (Python); vendored OpenAPI 3.1 schema | jsonschema 4.26 ✓ | `check_contracts.py`, runtime validation | ADR-015 |
| Database engine | PostgreSQL | 17.12 ✓ locally; latest 17.x RDS minor at cut-over | All state, outbox, jobs, audit | ADR-003 |
| Routing engine | OSRM (`ghcr.io/project-osrm/osrm-backend`) | 26.10.0 *(OSRM now uses calendar versions; confirm the image tag)* | Foot and car minutes on the Bengaluru extract | [ADR-007](../adr/ADR-007-venue-catalogue-and-osm-routing.md) |
| Map data | OpenStreetMap extract (Geofabrik southern zone, clipped); Protomaps basemap clipped to the same box with the `pmtiles` CLI | Monthly refresh; dates in `ROUTING_EXTRACT_DATE`, `BASEMAP_BUILD_DATE`; `pmtiles` CLI *(confirm)* | Routing; basemap; ODbL attribution | ADR-007, ADR-035 |
| Telemetry SDKs | OpenTelemetry Python and Node SDKs | 1.x stable *(confirm)* | Traces, metrics, logs | [ADR-030](../adr/ADR-030-telemetry-stack-per-phase.md) |
| E2E and accessibility tests | Playwright; `@axe-core/playwright`; Lighthouse CI | Playwright 1.65.0 ✓; axe-core 4.x *(confirm)*; Lighthouse CI *(confirm)* | Journeys on Chromium, WebKit, Firefox; WCAG checks; NFR-01 lab runs | [ADR-027](../adr/ADR-027-accessibility-and-client-test-profile.md) |
| Unit tests and lint | pytest, Ruff, mypy; Vitest, ESLint | Vitest 5.1.0 ✓; others from the lockfile | Per-PR checks (TEST_STRATEGY.md, Stage 3) | ADR-032 |
| Supply chain | Renovate; OSV-Scanner; gitleaks | Hosted Renovate app; versions from the lockfile | Updates with a 7-day minimum age; vulnerability, licence and secret scans | ADR-032 |
| CI | GitHub Actions | — | Build, test, contract and trace checks | PROCESS.md (CI/CD) |

### Phase L: local MVP (Docker Compose, now)

| Concern | Tool | M0 pin | ADR |
|---|---|---|---|
| Orchestration | Docker Compose v2 (`compose.yaml`), `make up`, `make seed` | Docker Engine and Compose from the developer machine | ADR-024 |
| Database | `postgres:17` image | 17.12 by digest ✓ | ADR-003, ADR-024 |
| Object storage | SeaweedFS (S3 API) | 4.22 *(confirm)*, by digest | [ADR-031](../adr/ADR-031-local-object-storage-seaweedfs.md) |
| Email | Mailpit (captures every email; nothing leaves the machine) | 1.x *(confirm)*, by digest | ADR-024, [ADR-009](../adr/ADR-009-notifications-email-channel.md) |
| Routing | Two OSRM services, `foot` and `car` | As above | ADR-007 |
| Map tiles | Self-hosted Bengaluru PMTiles file in SeaweedFS, through `MAP_TILE_URL`; the public OSM tile server is never called | Built at L5 | ADR-035 |
| Model | OpenAI development project `isla-dev`, $25 monthly limit | — | ADR-025, RUNBOOK L2 |
| Telemetry | OpenTelemetry Collector (contrib) → Jaeger v2, Prometheus, Loki; Grafana | Collector 0.164.0 *(confirm)*; Jaeger 2.23 *(confirm)*; Prometheus 3.x, Loki 3.x, Grafana 12.x *(confirm)* | ADR-030 |
| Secrets | `.env` (git-ignored), `.env.example` committed | — | ADR-024, SECURITY.md |
| Availability probe | A Compose `probe` service that loads a synthetic guide and the probe workspace every 30 s | — (our script) | [ADR-028](../adr/ADR-028-availability-recovery-targets-and-error-budgets.md) |

### Phase A: AWS (before recruiting)

| Concern | AWS service or tool | Version or setting | ADR |
|---|---|---|---|
| Accounts and IaC | AWS Organizations (dev, staging, prod); Terraform with the AWS provider; S3 backend with native locking | Terraform 1.x *(confirm at A1)*; AWS provider 6.x *(confirm at A1)*, in `.terraform.lock.hcl` | [ADR-023](../adr/ADR-023-infrastructure-as-code-terraform.md) |
| Compute | ECS on Fargate, Graviton (arm64) except `routing`; images in ECR | Same images as Phase L (multi-arch), by digest | [ADR-002](../adr/ADR-002-cloud-aws-mumbai.md), [ADR-034](../adr/ADR-034-lean-aws-pilot-shape.md) |
| Edge | CloudFront with one AWS WAF ACL; Application Load Balancer that accepts only CloudFront (prefix list and origin header); Route 53 | Managed | ADR-002, ADR-034 |
| Database | RDS for PostgreSQL 17, single-AZ `db.t4g.small` (prod), PITR, snapshots copied to ap-south-2 | Latest 17.x minor | ADR-003, [ADR-021](../adr/ADR-021-operational-security-retention-slos-dr.md) |
| Object storage | S3, SSE-KMS, a separate key for research data; the basemap PMTiles file in `media-public` behind CloudFront | Managed | ADR-002, [ADR-010](../adr/ADR-010-research-separation-and-consent-filter.md), ADR-035 |
| Email | Amazon SES (ap-south-1) | API v2 | ADR-009 |
| Model | OpenAI production project with India data residency and approved retention controls | Same SDK and model | ADR-025 |
| Secrets and keys | AWS Secrets Manager; AWS KMS; IAM task roles; IAM database authentication | Managed | ADR-021, SECURITY.md |
| CI to AWS | GitHub Actions OIDC to IAM roles (no stored AWS keys) | — | ADR-023, SECURITY.md |
| Telemetry | ADOT collector service → AWS X-Ray, CloudWatch metrics (EMF); CloudWatch Logs through `awslogs`; CloudWatch dashboards and alarms; SNS email | ADOT collector *(pin at A1)* | ADR-030 |
| Availability probe | Route 53 health checks (HTTPS with string match, 30 s) on the synthetic guide and the probe workspace endpoint | Managed | ADR-028 |
| Threat detection | Amazon GuardDuty in prod | Managed | ADR-034 |

### Phase G: Google Maps (when billing is approved)

| Concern | Tool | Setting | ADR |
|---|---|---|---|
| Map display | Google Maps JavaScript API behind `MapView` | Weekly channel, pinned with `v=` to a quarterly version | ADR-026 |
| Place linking | Places API (New): Text Search (IDs only), Place Details Essentials | Ops console `PlaceLinker` | ADR-026 |
| Live travel times | Routes API: Compute Routes Essentials | Shown on the Google map only, never stored | ADR-026 |

## Monthly cost estimate

All figures are estimates for budgeting, in US dollars with rupees at ADR-022's planning rate of **₹90 per US dollar**. AWS figures use approximate ap-south-1 list prices and must be re-run in the AWS Pricing Calculator during RUNBOOK A1; model figures use the GPT-6 Luna prices recorded in ADR-025; Google figures use the India price list. Pilot scale: eight groups of four to six adults and up to five creators (*Discovery and field pilot*).

### Phase L (now)

| Item | Monthly | Basis |
|---|---|---|
| Infrastructure | $0 | Runs on developer machines; CI uses the same Compose stack |
| GitHub | $0–$4 | GitHub Pro if the repo is private and rulesets must be enforced (PROCESS.md, CI/CD); Actions minutes for about 25 min per PR plus nightly runs fit Pro's included minutes |
| OpenAI development project | ≈ $10 (cap $25) | Prompt evals (about 4 eval runs a month × 300 cases at ≈ ₹0.6 each ≈ ₹720) plus ad-hoc development (≈ ₹200); spend limit $25 (RUNBOOK L2) |
| Map tiles | $0 | Self-hosted PMTiles file (ADR-035) |
| **Total** | **≈ $10–$15 (≈ ₹900–₹1,350)** | |

### Phase A (AWS, before recruiting)

Shape decided in [ADR-034](../adr/ADR-034-lean-aws-pilot-shape.md) (2026-12-01): Graviton tasks, one WAF ACL at CloudFront with the ALB locked to it, staging without a NAT gateway, GuardDuty on, Savings Plan after the first month. The ADR-002 shape as first written was ≈ $535 a month.

**Production account**

| Service | Configuration | Monthly | Basis |
|---|---|---|---|
| ECS Fargate | `web` ×2 and `api` ×2 (0.5 vCPU, 1 GB); `research-api`, `worker`, `agent-worker`, `research-worker`, `consent-filter`, `link-fetcher` ×1 each (0.25 vCPU, 0.5 GB); ADOT collector (0.25 vCPU, 0.5 GB), all on Graviton; `routing` (0.5 vCPU, 4 GB, both OSRM profiles) on x86 | ≈ $143 | ≈ $0.0425 per vCPU-hour and $0.0047 per GB-hour on x86, about 20% less on Graviton, 730 h |
| RDS for PostgreSQL | `db.t4g.small` single-AZ, 20 GB gp3, PITR, daily snapshot copy to ap-south-2 | ≈ $37 | Instance ≈ $31; storage and backup copies ≈ $6 |
| Application Load Balancer | One ALB, low LCU use; accepts only CloudFront | ≈ $21 | |
| NAT gateway | One, single AZ (egress to OpenAI, SES, ECR, pasted links) | ≈ $42 | Hourly charge plus ≈ 20 GB processed |
| Public IPv4 | ALB (2) and NAT (1) | ≈ $11 | $0.005 per IP-hour |
| CloudFront | Pages, public renditions, basemap file | $0 | Within the always-free tier (1 TB, 10 million requests) |
| AWS WAF | One web ACL on CloudFront: managed rule groups and rate rules | ≈ $11 | |
| Route 53 | Hosted zone and two health checks | ≈ $6 | |
| Secrets Manager, KMS | ≈ 9 secrets; 4 customer-managed keys | ≈ $7 | |
| S3, ECR | Media, renditions, basemap, research raw, artifacts; images | ≈ $3 | Pilot volumes are small |
| CloudWatch and X-Ray | ≈ 5 GB logs ingested; access-log group kept 13 months; ≈ 60 custom metrics; ≈ 40 alarms; 5 dashboards; traces within the X-Ray free tier | ≈ $32 | Metric count dominates; cardinality kept low (ADR-030) |
| SES | ≈ 1,000 emails | < $1 | |
| GuardDuty | Prod account | ≈ $5 | |
| **Production subtotal** | | **≈ $319 (≈ ₹28,700)** | |

**Staging and dev accounts**

| Item | Configuration | Monthly |
|---|---|---|
| Staging | Same services on Graviton, one task each, in public subnets with no inbound rules except from the ALB (no NAT gateway), scaled to zero outside 09:00–19:00 IST on weekdays (≈ 35% of hours); `db.t4g.micro`; one WAF ACL | ≈ $119 |
| Dev | Terraform state, budgets, sandbox | ≈ $2 |

**Other Phase A items**

| Item | Monthly | Basis |
|---|---|---|
| GPT-6 Luna, production project | ≈ ₹130 (≈ $1.50) | Up to 20 assisted workspaces a month × (4 proposal runs at ₹0.81 + 3 note interpretations at ₹0.13 + 0.3 extractions at ₹0.45) ≈ ₹76; research: 4 briefs at ₹3.15, 4 linking runs at ₹1.44, 40 coding runs at ₹0.90 ≈ ₹54. Costs are each run's full token budget (ADR-022), so this is an upper bound. Well under the ₹2,000 study cap |
| GPT-6 Luna, development project | ≈ $10 | As in Phase L |
| Map tiles | $0 | Self-hosted basemap (ADR-035) |
| GitHub | $0–$4 | As in Phase L |
| **Phase A total** | **≈ $455 a month (≈ ₹41,000)** | Production ≈ $319, staging ≈ $119, dev ≈ $2, model ≈ $12, GitHub ≈ $4 |

**After the first month:** a one-year Compute Savings Plan on the settled task shape saves about 20% of compute, bringing the total to about $420 a month (ADR-034). It is a commitment that cannot be undone, so it waits until the shape has held. Merging the small workers into fewer tasks is **not** a lever: NFR-22 requires a separate identity per process, and task roles are per task.

### Phase G (Google Maps)

| Item | Pilot usage per month (estimate) | India free cap per SKU per month | Monthly cost |
|---|---|---|---|
| Free trial | — | $300 credit for 90 days; card required; the account closes if not upgraded (RUNBOOK G1) | $0 during the trial |
| Dynamic Maps (India), Essentials | ≈ 2,000 map loads (≈ 50 participants × 10 loads × 2 outings, plus organizers and creators) | 70,000 | $0 |
| Routes: Compute Routes Essentials (India), for live ETAs | ≈ 1,000 requests | 70,000 | $0 |
| Places (New): Text Search IDs only, Place Details Essentials (India), for linking venues | ≈ 300 one-off requests, then a few a month | Text Search IDs only is free; Place Details Essentials 70,000 | $0 |
| **Total after the trial** | | | **$0**, as long as usage stays under the caps |

India pricing applies to accounts with billing and primary usage in India; if it did not, the global Essentials cap of 10,000 events per SKU would still cover this usage. Pro SKUs (35,000 free in India) and Enterprise SKUs (7,000 free) are avoided: no photos, atmosphere or contact fields. A billing budget with a $1 alert is part of RUNBOOK G1.

### Totals

| Phase | Monthly estimate |
|---|---|
| L: local MVP (now) | ≈ $10–$15 (≈ ₹900–₹1,350) |
| A: AWS pilot | ≈ $455 (≈ ₹41,000); ≈ $420 after a Savings Plan (ADR-034) |
| G: Google Maps, added to A | $0 within the free caps; $300 trial credit unused |

Model spend is not the constraint (ADR-022): runs, review capacity and AWS fixed costs are. KPI-10 tracks the real cost per corroborated outing from metering (R-120).
