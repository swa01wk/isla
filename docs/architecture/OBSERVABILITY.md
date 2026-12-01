# Observability: Isla

Stage 2b, 2026-12-01; **CR-01 applied 2026-12-02** (chat delivery, Companion replies, memory, KPI-15) · Draft for Gate G2 · Stack: [ADR-030](../adr/ADR-030-telemetry-stack-per-phase.md) · SLO targets per journey: [ADR-021](../adr/ADR-021-operational-security-retention-slos-dr.md) · Availability, recovery and error budgets: [ADR-028](../adr/ADR-028-availability-recovery-targets-and-error-budgets.md) · Analytics: [ADR-011](../adr/ADR-011-first-party-product-analytics.md), [events/README.md](../contracts/events/README.md)

**What this document owns.** The signals each component emits, how each SLO is measured (its SLI), the alert rules, telemetry retention and redaction, and the analytics events behind each KPI-xx. Targets are owned by ADR-021 and ADR-028; KPI definitions by [REQUIREMENTS.md, KPIs](../product/REQUIREMENTS.md#kpis).

**Phases.** The same instrumentation runs everywhere; only the backends change ([ADR-030](../adr/ADR-030-telemetry-stack-per-phase.md)):

| Concern | Phase L (Docker Compose) | Phase A (AWS) |
|---|---|---|
| Collector | OpenTelemetry Collector (contrib) | ADOT collector service per environment |
| Traces | Jaeger v2 (UI on `localhost:16686`) | AWS X-Ray, viewed in CloudWatch |
| Metrics | Prometheus | CloudWatch metrics (embedded metric format) |
| Logs | Loki, from the containers' JSON stdout | CloudWatch Logs via the ECS `awslogs` driver; access logs in their own group |
| Dashboards | Grafana, provisioned from `ops/grafana/` | CloudWatch dashboards in Terraform |
| Alerts | Grafana alert rules from PromQL; notifications to the local console | CloudWatch alarms (metric math) → SNS email to on-call |
| Edge and probe | Compose `probe` service every 30 s | ALB and CloudFront logs; Route 53 health checks every 30 s |
| Web vitals and client errors | `POST /v1/client-telemetry` → API metrics | Same |

Alert rules exist twice (PromQL and CloudWatch); both are generated from the [Alerts](#alerts) table and a test checks they match (ADR-030). Phase L alerts are for developing and testing the rules; nobody is paged locally.

## Conventions

- **Resource attributes** on every signal: `service.name` (the container name, e.g. `agent-worker`), `service.version` (image digest, short), `deployment.environment` (`local`, `ci`, `staging`, `prod`).
- **One trace per user action.** The browser sends a W3C `traceparent` with each API call (ADR-033); the API continues it; the outbox event and job payload carry it, so the worker, agent run, tool calls and commit join the same trace (NFR-25).
- **Journey tag.** Every server span carries `isla.journey` (`J-01`…`J-05`, `J-08`, `J-09`, `J-10`, `J-11`, `chat` for chat commands and streams in any journey, or `platform`) from the route or job kind, so p50, p95 and failure counts are queryable per journey (NFR-04).
- **Span names** are route templates and operation names (`POST /v1/workspaces/{workspaceId}/responses`, `job outcome_prompt`, `agent.step propose_change.search_candidates`), never concrete IDs or tokens.
- **Metric names** use `isla_<area>_<thing>_<unit>` (`isla_api_request_duration_seconds`). **Labels never carry** user, member, workspace, experience, run or request IDs: those go on spans and logs only. This keeps cardinality low, which also keeps CloudWatch cost inside TECH_STACK.md's estimate.
- **Logs** are one JSON object per line with the allow-listed fields in [PII redaction](#pii-redaction); every line carries `trace_id`, `span_id` and `request_id` when they exist.

## Signals per component

Rate, errors and duration (RED) are emitted for every endpoint and every job kind; the table lists what each component adds.

| Component | Traces (spans) | Metrics (beyond RED) | Log events | Notes |
|---|---|---|---|---|
| `web` (Next.js server) | SSR render per route; calls to `api` | `isla_web_ssr_duration_seconds` by route; cache hit ratio of public pages | Render errors (class only) | Public pages are CDN-cached by version |
| `web` (browser) | None (sends `traceparent`) | Field LCP, INP, CLS, TTFB per route template; `first_event_ms` per stream kind; client error count by class; offline opens of the day view | — | Through `POST /v1/client-telemetry` (contracts 0.1.2); sampled; no identifiers |
| `api` (control plane) | Every request; DB statements; per command the steps: idempotency lookup, authorise, lock, guards, write, commit | Commands by type and outcome (`committed`, `stale_revision`, `idempotent_replay`, `denied`); authorisation denials by route and role; agreement-rule evaluations; action-grant executions and stale grants; join and recovery outcomes; **chat:** messages posted by conversation kind, edits, deletes, reports, rate-limited posts; Companion admissions refused at the reply cap; **memory:** entries saved and refused by the boundaries check (by reason class), deletions, pauses | Command outcome with request ID; authorisation denial (route, role, reason code); join, recovery and sign-in events to the access log | `audit` writes are in the same transaction |
| `streams` (in `api`) | Connection lifetime; batch sends | Open connections by stream kind (workspace, run, conversation); **chat delivery** `isla_chat_delivery_seconds` (message commit → SSE write, per connected viewer); `LISTEN` connection state per task (0/1) and NOTIFY wake-ups; **time to first event** per run (server side); events sent; reconnects with `Last-Event-ID`; snapshot-only resumes (cursor too old); `access_ended` closures by reason; heartbeats missed | Stream closed with reason class | Per-viewer projection cost tracked as batch duration |
| `worker` | Outbox relay batch; each consumer; each job; acceptance stages | **Outbox relay lag** (oldest unrelayed event age); consumer redeliveries; jobs by queue and outcome; queue depth and age; lease expiries and fencing rejections; notifications sent, suppressed (dedupe, quiet hours, opt-out), deferred and **unknown**; chat digests due and sent; system messages posted; retention deletions of messages and memory entries; acceptance results by stage (`schema_invalid`, `policy_or_stale`, `acceptance_failed`, `accepted`) | Job failure with failure class; unknown email with notification ID | Retention, rendition and expiry jobs report counts |
| `agent-worker` | `agent.run` → `agent.attempt` → `agent.step` → `model.call` and `tool.call` spans | Runs by task type and final status (including `reply_group`, `reply_private`, `suggest_memory`); replies rejected at acceptance by reason (actions in text, answering for a member, unknown memory reference); memory suggestions refused by the boundaries check; steps and model calls per run; input, output and reasoning tokens; cost in INR per run (histogram); model latency; tool calls by tool and decision (`authorized`, `denied`); budget reserved vs settled; retries by failure class; kill-switch refusals | Run end with status, failure class, budget used, model route string, prompt and skill versions | Agent telemetry list from PROCESS.md, below |
| `research-worker` | Same span shape as `agent-worker`; snapshot freeze; metric queries | Same as `agent-worker` for research tasks; snapshot freeze duration; metric query duration; review-queue depth vs capacity (R-121) | Same | |
| `consent-filter` | Each event processed | **Consent-filter lag** (event age at ingestion); events admitted, skipped (no consent), quarantined; **fail-closed state** (0/1) | Fail-closed entered and left, with the cause class | NFR-10 |
| `research-api` | Every request | Reviews by action; briefs by status; withdrawal tasks open and age | Review and decision events to the audit log | Staff only |
| `link-fetcher` | One span per fetch | Fetches by outcome (`ok`, `restricted`, `blocked_address`, `timeout`, `too_large`) | Blocked-address attempts with the address class (never the URL path or query) | SSRF signal |
| `routing` (OSRM) | Client span from `planning` | Route lookups by profile and outcome (`ok`, `no_route`, `unavailable`); latency | — | Unverified segments counted in `planning` |
| `planning` (in `api` and tools) | Candidate search, validator, budget calculator | Validator verdicts (`feasible`, `provisional`, `blocked`) by reason; candidates found per search; unverified segments | — | Feeds the "incorrect feasibility claims" guardrail with eval results |
| PostgreSQL | Statement spans from the clients | Connections per role; slow statements (> 500 ms); lock waits; deadlocks; storage used; backup and snapshot-copy success | Slow statement text with parameters removed | RDS Performance Insights in Phase A |
| Object storage | Client spans | Presign requests; upload failures; rendition jobs | — | |
| External: OpenAI, SES | Client spans | OpenAI: requests by status (2xx, 429, 5xx, timeout), latency; SES: sends, bounces, complaints | Provider error class only, never response bodies | |
| Edge | — | Phase A: CloudFront and ALB request counts, 4xx and 5xx, target response time; WAF blocks by rule | Edge access logs (access-log class) | Request SLI source (ADR-028) |
| Probe | One trace per probe run, sampled at 10% | Probe success and latency for the public guide and the probe workspace | Failure reason | Probe SLI source (ADR-028) |

### Agent telemetry per run

Each run records the items PROCESS.md lists, in `agent.run`, `agent.model_call`, `agent.tool_call` and `agent.budget_reservation` (ADR-014, ADR-025), and on the run's spans:

| Item | Where |
|---|---|
| Model calls and tool calls, in order | `agent.model_call`, `agent.tool_call`; spans |
| Tokens (input, output, reasoning) and cost in INR | `agent.model_call`; `isla_agent_run_cost_inr` |
| Latency per call and per step; time to first event | Spans; `isla_stream_first_event_seconds` |
| Model route, reasoning effort, prompt and skill versions, schema validation result | `agent.model_call` (`inference_profile` holds `openai:gpt-6-luna:effort=…`) |
| Budget reserved and settled; retries with failure class | `agent.budget_reservation`; `isla_agent_retries_total{failure_class}` |
| Every authorisation decision and every wait | `ToolAuthorized` / `ToolDenied` execution events; `waiting_reason` on the run |
| Acceptance stage and reason for every rejected result | `TaskRejected` events; `isla_acceptance_results_total{stage}` |

Eval scores (NFR-19, NFR-20) are stored per prompt and skill release and shown on the agent dashboard next to live acceptance rates. An operator can explain any blocked or waiting run from these records (AGENT_ARCHITECTURE.md, review checklist).

## SLOs

Targets come from ADR-021 (journeys) and ADR-028 (availability). Error budgets are monthly. SLOs apply in Phase A; in Phase L the same queries run in Grafana against the CI and local stack so the SLIs are tested before they matter.

| Journey | SLI (how it is measured) | Target | Source |
|---|---|---|---|
| J-01 Publish and read | **Availability:** good minutes / all minutes for the public guide route, a minute being bad if the request SLI or the probe fails (ADR-028) | ≥ 99.0% monthly | ALB or CloudFront logs; probe |
| | **Page usable:** field LCP of `/e/[experienceId]` (p75 over 28 days); lab LCP ≤ 3.0 s and TBT ≤ 300 ms on the A-16 profile nightly (ADR-027) | ≤ 3 s at p75 | Client telemetry; Lighthouse CI |
| | **Publish → page live:** from the publish command's commit to the first successful public GET of the new version | ≤ 60 s at p95 | Spans (`version_published` → first render) |
| J-02 Fix the blocking stop | **Availability** of workspace routes and the workspace stream (as above) | ≥ 99.0% monthly | ALB logs; probe |
| | **Command acknowledged:** server time for responses, conditions and accept commands, plus client tap-to-confirmed on the A-16 profile in the nightly run | ≤ 2 s at p95 | `isla_api_request_duration_seconds`; Playwright |
| | **Time to first event (agent runs):** from the `202` of `POST …/proposals` to the first AG-UI event written to that run's stream for a subscriber already connected; field check from `first_event_ms` | ≤ 2 s at p95 | `isla_stream_first_event_seconds{task="propose_change"}`; client telemetry |
| | **Run finished:** from `202` to `RUN_FINISHED` or `RUN_ERROR` | ≤ 45 s at p95 | `isla_agent_run_duration_seconds` |
| | **Run outcome:** runs ending `accepted` or with a designed outcome (proposal `blocked`, `budget_exhausted`, degraded `provider_unavailable`) / all runs | ≥ 95% | `isla_agent_runs_total{status}` |
| J-03 On the day and after | **Day view:** server time for `GET /v1/workspaces/{id}/day` | ≤ 2 s at p95 | API metrics |
| | **Offline open:** day-view opens offline that render the cached plan / day-view opens offline where a plan had been loaded before | 100% | Client telemetry (`offline: true`) and the R-61 E2E test |
| | **Outcome prompt on time:** prompt issued − scheduled end (outside quiet hours) | ≤ 15 min at p95 | Job metrics (`outcome_prompt`) |
| J-04 Correction reaches another group | **Correction live:** publish commit → visible on `/e/[id]/routes` | ≤ 60 s at p95 | Spans |
| J-05 Plan the next one | **Extraction first event** and **finish** | ≤ 2 s and ≤ 60 s at p95 | `isla_stream_first_event_seconds{task="extract_stops"}`, run duration |
| Chat (J-02, J-03, J-11; CR-01) | **Delivery (NFR-31):** message commit → written to each other connected member's conversation stream; field check: the nightly two-browser Playwright run on the A-16 profile measures post → visible | ≤ 2 s at p95 | `isla_chat_delivery_seconds`; Playwright |
| | **Catch-up:** reconnects after a dropped connection that converge with no lost or doubled message | 100% | Nightly reconnect test; client telemetry `chat_resync` |
| | **Companion reply:** first run event and reply posted, from the message's commit | ≤ 2 s and ≤ 20 s at p95 | `isla_stream_first_event_seconds` for tasks `reply_group` and `reply_private`, run duration |
| J-11 Solo planning | **Draft stops from the conversation:** first event and finish | ≤ 2 s and ≤ 60 s at p95 | As J-05 (`task="extract_stops"`, source `conversation`) |
| J-08 Research review | **Consent-filter lag:** event age at ingestion | ≤ 15 min at p95 | `isla_consent_filter_lag_seconds` |
| | **Metric reproducibility:** recomputations on the same snapshot that match / all recomputations | 100% | Nightly reproduce job over the latest snapshot |
| | **Brief drafted:** snapshot freeze → draft brief ready | ≤ 24 h | Brief status events |
| Platform | **Outbox relay lag** | ≤ 10 s at p95 | `isla_outbox_lag_seconds` |
| | **Due notifications sent** (outside quiet hours) | ≤ 5 min at p95 | Notification job metrics |
| | **Unknown emails reviewed** within 24 h | 100% | `isla_notifications_unknown` with age |
| | **Chat digest on time:** due digests sent within 15 min of 19:00 IST | 100% | Digest job metrics |

## Alerts

Availability alerts use ADR-028's multi-window burn rates; the others are threshold or state alerts where burn rates do not fit (low volume or a hard rule). **Page** means SNS email to the on-call person immediately, any hour; **ticket** means the next working day. Each alert links to its RUNBOOK section (written in hardening).

| Alert | Condition | Severity |
|---|---|---|
| Availability fast burn (J-01, J-02) | Error-budget burn ≥ 14.4× over 1 h and over 5 min, with ≥ 20 valid requests in the hour; or the probe failing for 3 consecutive checks | Page |
| Availability slow burn | Burn ≥ 6× over 6 h and over 30 min | Page |
| Availability budget trend | Burn ≥ 1× over 3 days | Ticket |
| Command latency | p95 of acknowledged commands > 2 s for 30 min with ≥ 20 commands | Ticket |
| Agent first event | p95 time to first event > 2 s over 1 h with ≥ 5 runs; or any run with no first event after 30 s | Ticket; page if 3 runs in 15 min have no first event |
| Agent run failures | Runs ending `failed`, `invalid_output` or `internal` > 5% over 6 h with ≥ 10 runs | Ticket |
| Model provider errors | OpenAI 5xx or timeouts > 20% of calls over 15 min | Ticket (the product degrades by design, NFR-14) |
| Budget near cap | Any allocation ≥ 80% (ADR-022) | Ticket to the product lead |
| Outbox lag | Lag > 60 s for 5 min | Page |
| Consent filter fail-closed | Fail-closed state = 1 for 5 min (NFR-10) | Page |
| Consent-filter lag | p95 > 15 min over 1 h | Ticket |
| Unknown email outcome | Any notification `unknown` older than 24 h | Ticket |
| Outcome prompts late | Any prompt > 15 min late outside quiet hours | Ticket |
| Private-value canary | A seeded canary value (a synthetic ₹-amount and note string held by the probe member, also stated in its private Companion chat and saved as a personal memory entry) appears in any log, trace, analytics event, stream payload, group message, Companion group reply or digest email scan | Page (privacy incident, KPI-11) |
| Chat delivery (CR-01) | p95 delivery > 2 s for 30 min with ≥ 50 messages; or an `api` task's `LISTEN` connection down for 1 min (delivery falls back to the 15 s heartbeat) | Ticket; page if every task's listener is down for 5 min |
| Companion replies rejected (CR-01) | Replies rejected at acceptance > 5% over 6 h with ≥ 20 replies, or any rejection for answering for a member | Ticket |
| Memory boundary refusals (CR-01) | Sensitive-category refusals > 3× their 7-day baseline | Ticket (a suggestion prompt may be drifting) |
| Reply caps (CR-01) | Any plan reaching its 30 replies a day on 3 days in a week | Ticket to the product lead (review Q-43) |
| Authorisation denial spike | Denials > 10× their 7-day hourly baseline | Ticket |
| SSRF attempts | `link-fetcher` `blocked_address` > 0 | Ticket |
| Kill switch changed | Any switch turned on or off | Ticket (informational, audited) |
| Backups | Snapshot or cross-region copy failed; restore drill overdue | Page (failure); ticket (drill) |
| Retention jobs | A retention or raw-file deletion job failed, or a raw file is past 30 days after verified extraction (NFR-11) | Ticket |
| Database health | Storage > 80%; connections > 80% of max; deadlocks > 0 | Ticket |
| Routing engine | OSRM unavailable for 5 min | Ticket (segments go unverified by design) |
| Client errors | Client error rate > 2% of page loads over 1 h with ≥ 50 loads | Ticket |
| Certificates and domain | TLS certificate < 21 days to expiry; SES complaint rate > 0.1% | Ticket |

## Dashboards

| Dashboard | Panels |
|---|---|
| Journeys | One row per journey: SLIs against targets, error budget left, p50 and p95, failure counts (NFR-04); a chat row: delivery percentiles, catch-up results, messages per hour, listener state |
| Agents | Runs by task and status (incl. chat replies and memory suggestions); reply caps reached; first-event and duration percentiles; acceptance stages; tokens and INR cost per run and per day against caps; tool decisions; retries by failure class; eval scores per release |
| Platform | Outbox lag; queues by depth and age; lease expiries and fencing rejections; notifications by outcome; consent-filter lag and state |
| Privacy and safety | Canary scan results; authorisation denials; access-ended closures; link-fetcher outcomes; kill switches; moderation cases open and age, including reported messages; memory boundary refusals |
| Infrastructure | Edge, ALB, containers, PostgreSQL, OSRM, OpenAI and SES health |

A spec that adds a flow adds its spans, log events and a panel here (PROCESS.md, per-spec rule).

## Retention

Telemetry retention follows ADR-021's data classes; this table says where each signal lives.

| Signal | Phase L | Phase A | Rule |
|---|---|---|---|
| Application logs (redacted) | Loki, 7 days | CloudWatch Logs, 30 days | ADR-021, logs and traces |
| Access and security logs | Loki, 7 days | Separate CloudWatch log group, 13 months, readable only by the tech lead's and product owner's incident roles | ADR-021 (added 2026-12-01; DPDP Rules) |
| Traces | Jaeger, 7 days | X-Ray, 30 days | ADR-021 |
| Metrics | Prometheus, 15 days | CloudWatch, AWS's fixed schedule (high resolution 3 h, 1-minute data 15 days, 5-minute 63 days, hourly 15 months) | Metrics carry no personal data |
| Agent run, model-call and tool-call records | Database, as ADR-021 | Database, as ADR-021 (product 180 days; research with the study) | ADR-021 |
| Audit events | Database | Database, study close + 12 months | ADR-021 |
| Client telemetry | Aggregated into metrics on receipt; raw items not stored | Same | — |

## PII redaction

Telemetry never contains personal data beyond pseudonymous IDs, and never contains a private value (NFR-08, NFR-09, NFR-25). Two layers do this (ADR-030).

**Layer 1: allow-lists in our SDK wrapper.**

| Signal | Allowed | Never |
|---|---|---|
| Log fields | `ts`, `level`, `service`, `env`, `event`, `trace_id`, `span_id`, `request_id`, `route` (template), `method`, `status`, `duration_ms`, `journey`, `actor_kind`, `actor_key` (keyed hash), `workspace_id`, `conversation_id`, `message_seq`, `run_id`, `job_kind`, `failure_class`, `reason_code`, `count`, `version` | Email, display name, phone, IP (except the access-log class), free text from users or pages, message text, private chat text, Companion reply text, memory entry text, condition values, notes, money tied to a named person, tokens, cookies, headers other than an allow-list, request and response bodies, model prompts and outputs |
| Span attributes | OTel semantic attributes for HTTP and DB with the route template; IDs above; `isla.*` counts, statuses and versions; model route string, token counts, cost | `url.full`, `url.query`, raw `db.statement` parameters, `http.request.header.*` except `content-type`, model input or output text, tool arguments (a redacted summary only) |
| Metric labels | Service, route template, method, status class, job kind, task type, status, failure class, tool name, stage | Any ID |

**Layer 2: the collector.** Processors drop any attribute not on the allow-list, hash anything that looks like an email, and replace path segments after `/i/`, `/f/`, `/auth/` and recovery routes with `[token]`. Query strings are dropped at the edge log and the collector.

**Specific rules.**
- **Capability tokens** (invites, recovery, magic links, form tokens) appear in URLs only as `[token]`; edge access logs are configured to log paths without query strings, and the token routes are rewritten before logging.
- **IP addresses** appear only in edge and access logs (access-log class, 13 months), truncated to /24 for IPv4 and /48 for IPv6 in every other place they could reach.
- **Model calls** are recorded by prompt version, input digest and token counts, never by content. A member's own note, private chat and personal memory are never logged, even redacted (ADR-017 as amended).
- **Chat and memory (CR-01):** telemetry carries conversation IDs, `seq` numbers, kinds and counts only. The `pg_notify` payload is `conversation_id:seq`, with no content (ADR-036).
- **Errors** are logged by class and code; exception messages are scrubbed by the same allow-list before logging.

**Tests.** A seeded run with synthetic PII and a ₹620 ceiling scans Loki, Jaeger, Prometheus, analytics events and recorded streams for those values (NFR-08, NFR-09); the probe's canary member repeats the scan continuously in Phase A ([Alerts](#alerts)).

## Product analytics events

Every KPI-xx maps to the events or records that measure it. Event names, triggers and the envelope are owned by [docs/contracts/events/analytics-event.schema.json](../contracts/events/analytics-event.schema.json) and [events/README.md](../contracts/events/README.md); KPI queries are versioned SQL in `research-api`'s `metrics` module over a frozen snapshot (R-101), with ADR-029's suppression on breakdowns.

| KPI | Measured by | Emitted by (authoritative trigger) | Notes |
|---|---|---|---|
| KPI-01 Discovery gate | Coded case records (R-100, R-113) | `research-api` (`cases`, `coding`, `review`) | Not an analytics event; reviewed cases only |
| KPI-02 First value | `experience_viewed`, `try_started` | `experience_viewed`: render beacon validated by the server (S-02); `try_started`: workspace commit from Try this (R-19) | Anonymous estimates reported separately (R-117); author previews and staff excluded |
| KPI-03 Activation | `proposal_presented`, `member_responded`, `revision_approved`, `outcome_reconciled` | Render beacon (S-16); response persisted; agreed revision committed; reconciliation | Median time to agreement from `try_started` / first `proposal_presented` to `revision_approved` |
| KPI-04 Follow-through by arm | `outcome_reconciled`; assignment and offers (R-92) | Reconciliation; `study` records | Arm from the event's experiment fields |
| KPI-05 Benefit over ordinary chat | Outcome forms (R-93) and reconciliation (R-68) | `outcomes` form submissions (S-24); `outcome_reconciled` | Paired per group; organizer minutes from the frozen form wording, which counts time in Isla's chat as organizer time in both arms (Q-45) |
| KPI-06 First corroborated outing | `outcome_reconciled` | Reconciliation | Corroborated, including partial (Q-25) |
| KPI-07 Voluntary repeat use | `followup_initiated` (voluntary label), `outcome_reconciled`, initiation labels (R-95) | Workspace creation from Plan the next one; `prompt_ref` marks staff-prompted (contracts 0.1.2) | 28-day window from the first corroborated outing |
| KPI-08 Guest becomes organizer | `followup_initiated`, `followup_responded` | Workspace creation; first deliberate non-owner response | 7-day window |
| KPI-09 Correction spread | `correction_options_seen`, `correction_selected`, `corrected_step_reported`, `outcome_reconciled` | Render beacon on S-27 when both routes are visible in a consented group context (R-116); workspace created from the correction; the changed-stop answer on S-23 | Per correction chain |
| KPI-10 Supply and cost | `version_published`; metering (`ops.usage_record`, R-120) | Publish command; every metered operation | Cost per corroborated outing undefined at zero (R-120) |
| KPI-11 Guardrails | `consent_changed`, `claim_reviewed`; ops metrics for opt-outs, incorrect feasibility claims (eval and validator results), disputed outcomes, private-data incidents (canary and incident log), missing responses, organizer minutes | Consent changes; reviewer actions; the metrics above | Release-blocking: 0 private-data disclosures, 0 confirmation bypasses |
| KPI-12 Weekly corroborated attendees | `attendance_reported`, `outcome_reconciled` | Individual report submitted; reconciliation | Monday-start IST weeks; provisional weeks restated (R-118) |
| KPI-13, KPI-14 Travel | — | — | Deferred with travel (X-01) |
| KPI-15 Conversation and memory engagement (CR-01, diagnostic) | `message_posted`, `companion_replied`, `proposal_presented` (`trigger`), `memory_entry_saved`, `memory_entry_used`, `memory_entry_deleted`, `memory_setting_changed` | Message committed; Companion reply posted after acceptance; render beacon on S-16; entry saved on the person's command; entry entered a context; entry deleted (by reason); consent or pause changed | Content-free only (R-148). Share of active plans with ≥ 2 human posters is distinct `actor_key` per plan on `message_posted`; private-chat use is `message_posted` with `conversation_kind = private`; D-06 compares rounds to agreement in groups' first and later plans |

`invite_opened` and `operator_intervened` are not KPI inputs on their own: the first supports the funnel on the journeys dashboard, the second feeds the intervention counts every brief must show (R-110) and the initiation labels behind KPI-07 and KPI-08. All 23 analytics events in the schema are used (17, plus six content-free chat and memory events from CR-01); no KPI needs an event that is missing.
