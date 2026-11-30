# STATUS: Isla        Updated: 2026-12-01
Current stage: Stage 2a complete (architecture, ADRs, contracts); next Stage 2b — UI_DESIGN, TECH_STACK, SECURITY, OBSERVABILITY | Current milestone: none (pre-M0) | Next gate: G2 Design review and screens on TBD

## Gates

| Gate | Signed by | Status | Date |
|---|---|---|---|
| G1 Requirements baseline | Product owner, tech lead | **Passed** — signed by the product owner and tech lead (repo owner @swa01wk) by instruction in the Stage 1 thread | 2026-11-30 |
| G2 Design review and screens | Tech lead (design), product owner (screens) | **In progress** — 2a parts checked (below); 2b and 2c parts not started | |
| G3 Milestone scope and dates | Product owner | Not started | |
| G4 Milestone exit | Product owner (UAT), tech lead (checklist) | Not started | |
| G5 Go-live | Product owner, production operator | Not started | |

### G1 check (closed 2026-11-30)

| Criterion | Result | Evidence |
|---|---|---|
| Personas, journeys, stories, value and defensibility hypotheses exist and the client has confirmed them | Pass | Derived from the PRD with citations (Q-02, Q-03); confirmed by the product owner at sign-off. |
| Every user-facing Must R-xx traces to a user story and its journey | Pass | 110 Musts, all traced. |
| Agent steps have a target maturity level, a verifier or owner, and a human approver for consequential actions | Pass | AS-01–AS-08 complete (Q-04). |
| Every PRD section maps to at least one R-xx or is out of scope | Pass | Coverage table: 38 headings plus the preamble. |
| Every Must has acceptance criteria | Pass | 186 Given/When/Then criteria across 136 R-xx; 30 NFR-xx each with one. |
| The client has answered the questions or accepted the assumptions | Pass | All 37 resolved: 20 from the PRD, 17 by accepted assumption ([QUESTIONS.md](../docs/product/QUESTIONS.md)). |

REQUIREMENTS.md is baselined as v1.0; from here it changes only through change control.

### G2 check, Stage 2a parts (2026-12-01)

Design docs: [ARCHITECTURE.md](../docs/architecture/ARCHITECTURE.md), [AGENT_ARCHITECTURE.md](../docs/architecture/AGENT_ARCHITECTURE.md), [ADR-001–ADR-021](../docs/adr/README.md), [docs/contracts/](../docs/contracts/README.md).

| Criterion | Result | Evidence |
|---|---|---|
| Traceability is complete (2a part: requirements → components) | Pass | 122/122 pilot R-xx map to components; travel R-123–R-136 map to none (X-01). 30/30 NFR-xx have a quality scenario. AS-01–AS-06 each map to a task contract, a component and an approval; AS-07/08 deferred with travel. Scripted check, no broken links. The R-xx → screen part is Stage 2b/2c. |
| Contracts are versioned | Pass (0.1.0 draft) | `check_contracts.py`: 12 JSON Schemas compile, all `$ref`s resolve, 49 examples and recorded stream events validate, 143 OpenAPI operations (103 + 40) with resolvable refs. `db/check_schema.sh`: DDL loads into PostgreSQL 16 and 15/15 privacy and separation checks pass. Contracts become 1.0.0 at G2 sign-off. |
| Agent review checklist passes | Pass in design; needs your review | [AGENT_ARCHITECTURE.md, checklist](../docs/architecture/AGENT_ARCHITECTURE.md#agent-review-checklist-pre-check-for-g2). The ten agent decisions are ADR-005, ADR-008, ADR-013–ADR-019, ADR-021. |
| Nothing is designed that no requirement asks for | Pass, with three tactics to confirm | Every component maps to an R-xx or NFR-xx. Not asked for by a requirement and chosen as security tactics: TOTP for staff (ADR-006), recovery link shown once at join (ADR-006), first-party attribution cookie (ADR-011). |
| No open choice blocks M0 (Stage 2 step 1) | Pass | Remaining choices (IaC tool, exact model IDs, AG-UI SDK version) belong to TECH_STACK.md in 2b. |
| Threat model reviewed; screens approved; prototypes match | Not in 2a | Stage 2b (SECURITY.md) and 2c (canvas, HTML). |

**Gaps to close before G2:**

1. **Decide: your own note to the model.** Interpreting a private **I'd go if…** note (R-28, Q-07) sends that member's note to Bedrock in India with zero retention, only when they ask for it. Every other private value stays in the database (ADR-017). Confirm, or choose manual entry only.
2. **Confirm the three security tactics** above.
3. **Q-34 budget caps** are unset. Admission refuses agent runs until they are set (ADR-018). M0 uses a fake model, so this blocks the first real run, not M0.
4. **Pin versions in TECH_STACK.md (2b):** Claude model IDs available on Bedrock's India profile, AG-UI SDK (then re-check `agui-event.schema.json` field names), IaC tool with its ADR.
5. **Lint the OpenAPI files with an official 3.1 validator** (Redocly or Spectral) in M0. No validator could be installed here; the structural check passed.
6. **DB draft omissions:** write functions for private conditions, RLS policies beyond `response` and `attendance_report`, and indexes. These come with the specs that need them.
7. **Retention values the PRD does not set** (agent traces, audit after erasure): SECURITY.md in 2b, for client legal review (Q-37).
8. **SLOs, alerts and the KPI → event mapping:** OBSERVABILITY.md in 2b.
9. **External lead times, start now:** SES production access and a verified sending domain; Bedrock model access in ap-south-1 (ADR-002).
10. **Catalogue curation** of verified Indiranagar venues is operator work before recruiting (ADR-007).

| Milestone | Scope | Status | Exit date |
|---|---|---|---|
| M0 Foundation | Walking skeleton per docs/PROCESS.md, Milestones | Not started | TBD |

Feature milestones (M1–Mn) and hardening are defined in Stage 3 (plans/DELIVERY_PLAN.md).

## M0 specs
| Spec | Requirements | Screens | Branch / PR | Status | Owner |
|---|---|---|---|---|---|

## Screens
| Screen | Requirements | Specs | Status |
|---|---|---|---|

## Open questions and risks

- **No open questions.** Accepted answers with later checkpoints ([QUESTIONS.md](../docs/product/QUESTIONS.md#accepted-with-the-checkpoint-the-prd-names)):
  - **Decided in Stage 2a:** Q-08, Q-32, Q-33 (product owner) and Q-11, Q-35 (tech lead); see [QUESTIONS.md, Stage 2a decisions](../docs/product/QUESTIONS.md).
  - **Stage 2b, tech lead decides:** Q-15–Q-17, Q-21.
  - **Before enrollment or automated runs:** Q-28–Q-31 (retention, adult confirmation, contact cadence, named owners), Q-34 cost caps.
- **Risk: legal review.** DPDP obligations (Q-37) are accepted as assumptions; a client legal review before enrollment is recommended.
- **Risk: single signatory.** G1 was signed by the repo owner as product owner and tech lead. If a separate client product owner exists, add their confirmation here.
- **Pre-enrollment task:** two reviewers calibrate on the partial-outing worked example (Q-25).
- **Project setup.** The `main` ruleset (squash only, PR required, auto-delete head branches) is not verified from here.

## Recent decisions

- 2026-12-01 · **Stage 2a done** on branch `docs/stage-2a-design`: architecture, agent architecture, 21 ADRs, contracts 0.1.0. Product owner approved on 2026-11-30: AWS ap-south-1 (ADR-002), RDS PostgreSQL 17 (ADR-003), guest sessions with recovery links (ADR-006, Q-32), venue catalogue with OSM routing (ADR-007, Q-08), Claude on Bedrock India (ADR-018, Q-33). Tech lead decided the other 16 ADRs, including Q-11 (email, ADR-009) and Q-35 (ADR-020).

- 2026-11-30 · **G1 passed.** All 37 questions resolved (20 from the PRD, 17 by accepted assumption, including Q-19: AI-assisted development allowed with privacy mode and synthetic data only). REQUIREMENTS.md baselined as v1.0.

- 2026-11-30 · Stage 1 questions answered from the PRD: 20 resolved, 16 deferred to PRD-named owners and checkpoints, 1 open (Q-19). Changes: R-17, R-42 → Must; R-28, R-29, R-46, R-48, R-55, R-64, R-68 updated; AS-03 → L3; research tooling release → Pilot. Totals now 110 Must, 9 Should, 3 Could, 14 Won't.

- 2026-11-30 · Stage 1 draft baseline written: 136 R-xx (108 Must, 11 Should, 3 Could, 14 Won't), 30 NFR-xx, 22 features, 14 KPIs, 37 questions. No DISCOVERY.md: no existing system is involved (A-20).
- 2026-11-30 · ID convention: the PRD's own IDs are written `PRD·P05`, `PRD·T07`, `PRD·R03`, `PRD·Q2` so they never collide with our `P-xx`, `R-xx`, `Q-xx`. Added labels `AS-xx` (agent step), `V-xx` / `D-xx` (value / moat hypotheses), `X-xx` (out of scope). Documentation convention only; no ADR.
- 2026-11-30 · Repo bootstrapped (Stage 0). PRD stored as `docs/sources/PRD-v2.4.md`, using the PRD's own version number rather than the template's `PRD-v1.0`. No ADRs yet.
