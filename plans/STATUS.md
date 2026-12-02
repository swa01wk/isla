# STATUS: Isla        Updated: 2026-12-02
Current stage: Stage 2c screens in client review; **CR-01 screens drawn on the canvas (branch `design/screens-cr01`, 2026-12-02)**: S-48–S-52 and the 12 revised screens; J-02, J-03, J-05, J-09 and the new J-11 back in client review | Current milestone: none (pre-M0) | Next gate: G2 Design review and screens on TBD

## Gates

| Gate | Signed by | Status | Date |
|---|---|---|---|
| G1 Requirements baseline | Product owner, tech lead | **Passed** — signed by the product owner and tech lead (repo owner @swa01wk) by instruction in the Stage 1 thread | 2026-11-30 |
| G2 Design review and screens | Tech lead (design), product owner (screens) | **In progress**: 2a parts pass with all gaps closed; 2b parts pass; threat model reviewed and accepted risks confirmed 2026-12-01; remaining 2b items are owner actions (below); 2c: [screens canvas v1](https://claude.ai/artifact/7Mu1Cf8BnbxL64kMMUdrYw) and [tokens.md](../docs/design/tokens.md) done, screens in client review; HTML prototypes after approval. **CR-01 doc update (PR #9): approved by the product owner 2026-12-02** (checks below; ADR-036/037 decisions and TH-40–TH-49 accepted); **CR-01 screens drawn 2026-12-02**, in client review | |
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

REQUIREMENTS.md is baselined as v1.0; from here it changes only through change control. **v1.1 (2026-12-02) applies CR-01** through change control (PROCESS.md, step 4): 155 R-xx (128 Must, 10 Should, 3 Could, 14 Won't), 32 NFR-xx, 11 journeys, 27 stories, 12 agent steps, 25 features, 15 KPIs, 51 questions, all resolved.

### G2 check, journey sync audit (2026-12-02, branch `design/screens-cr01`)

All in-scope journeys (J-01–J-05, J-08–J-11) were checked against the canvas on both devices. New check: [`check_canvas_sync.py`](../docs/design/check_canvas_sync.py) runs on a canvas build. It checks that each step's screens are on the journey's page or linked from its brief, that links resolve on the same device, that mobile and desktop frames pair up, that Play follows the main flow, and that frames are in step order.

| Check | Result | Evidence |
|---|---|---|
| Journeys fully captured (REQUIREMENTS.md → UI_DESIGN.md steps) | Pass after fix | J-04 named two branches with no step row. Added J-04.b2 (the second group chooses the original) and J-04.b3 (chooses the correction but skips the changed stop). Now 90 steps. Every other journey's main flow and branches already had steps |
| Steps → frames, links, parity (`check_canvas_sync.py`) | Pass | 0 failures across 16 journey pages. Before the fix: My plans (S-33) linked to a frame that does not exist (**Plan an outing** and **Resume**) |
| Play follows the main flow | Pass | Every consecutive pair of steps is joined within two clicks, except 8 handoffs where the person or the time changes. Those are listed by the check, for example creator → reader in J-01 and reporter → operator in J-09 |
| Frames in step order | Pass, 1 warning kept | J-02, J-03, J-05 and J-09 desktop reordered to the step table (CR-01 steps follow the v1 steps). The J-10 warning is kept: S-39 sits between S-38 and S-40 as in the J-10 flow, although its only step is a branch |
| Content and story | Fixed | (1) S-16 run said “Started by Meera's condition”. It named whose condition, against R-29; it now says “a condition on this stop” and that who and what stay private. (2) Story order: Meera's private chat (S-49) now comes before the proposal, which posts to the chat; Isla's chat reply points to that proposal and says it never shares limits; times match S-19. (3) S-50 from Plan the next one now drafts the same Ulsoor idea that S-29 checks. (4) J-11.1: S-01 Explore gains **Plan an outing**, as the navigation model specifies. (5) The phone's More tab now opens a More menu (S-10 state, mobile only), so S-49 and S-52 can be reached from the workspace as the navigation model lists |
| Privacy scan | Pass | No frame names whose private condition or limit it is |
| `check_ui_trace.py`, `check_contrast.py`, lint | Pass | 52 screens, 90 steps, 141 pilot R-xx; 29/29 pairs; 0 lint problems |

### G2 check, CR-01 screens (2026-12-02, branch `design/screens-cr01`)

| Check | Result | Evidence |
|---|---|---|
| New screens drawn | Done | S-48, S-49, S-50, S-51, S-52, each with a mobile (360 px) and a desktop (1280 px) frame, plus 13 state frames: S-48 @mention and Isla replying, can't reply and send failed, offline on the day, message actions; S-49 options and memory suggestion, solo plan; S-50 start, Isla unavailable, from Plan the next one; S-51 sent; S-52 this group, memory off; S-10 solo |
| Revised screens drawn | Done | S-10 (Chat tab with unread and mention badges, chat line, Ask Isla privately; desktop conversation panel beside the plan), S-15 (Tell Isla privately), S-16 (source of the request, memory chips), S-18 (Mention), S-22 (chat on the day; offline cached and read-only), S-28 (Talk it through with Isla), S-30 (unread and mentions, new plans for your groups), S-31 (memory consent, what Isla reads, retention, erasure), S-32 (daily chat digest; preferences as memory entries), S-33 (Plan an outing, unread badges, Start a plan for this group, Join, solo draft), S-34 (reported messages), S-35 (chat, Companion replies and memory switches). The new five-tab bar and desktop sidebar also show on S-10 map, S-16, S-17, S-19 and S-22 |
| Journey pages | Done | Mobile and desktop pages for J-02, J-03, J-05, J-09 updated (briefs, steps, notes); J-11 pages added; Start here, Journey map and What it solves regenerated from UI_DESIGN.md. J-01, J-04, J-10 and J-08 frames unchanged (only notes that list J-11 steps changed) |
| Requirements → screens (`check_ui_trace.py`) | Pass | 52 screens, 88 journey steps, 141 pilot R-xx (136 on screens; 5 with no screen, each with a reason) |
| Contrast (`check_contrast.py`) | Pass | 29/29 pairs; five chat pairs added to tokens.md, no colour changed |
| Synthetic data only | Pass | Invented people (Rohan, Meera, Kabir, Divya, Arjun) and venues in Indiranagar and Ulsoor |
| Client approval | **Waiting** | J-02, J-03, J-05, J-09, J-11 |

### G2 check, CR-01 doc update (2026-12-02, PR #9)

Applied as [plans/changes/CR-01-impact.md](changes/CR-01-impact.md) lays out. Docs: REQUIREMENTS.md v1.1, QUESTIONS.md (Q-38–Q-51), ARCHITECTURE.md, AGENT_ARCHITECTURE.md, SECURITY.md, OBSERVABILITY.md, PRIVACY_NOTICE.md, UI_DESIGN.md; [ADR-036](../docs/adr/ADR-036-messaging-on-our-stack.md), [ADR-037](../docs/adr/ADR-037-companion-memory-map.md) and ten amended ADRs; contracts 0.2.0.

| Check | Result | Evidence |
|---|---|---|
| Requirements trace (CR-01) | Pass | R-137–R-155 each have a PRD section and `Source: CR-01`, a story, a journey and Given/When/Then; all 19 map to components in ARCHITECTURE.md. Every R-, US-, J-, AS-, NFR-, KPI-, F-, D-, Q- and ADR- ID referenced in the docs exists; no broken links or anchors (scripted, this PR) |
| Requirements → screens (`check_ui_trace.py`) | Pass | 52 screens (S-48–S-52 added), 88 journey steps across 9 journeys (J-11 added to the check), 141/141 pilot R-xx traced (136 to screens; R-106, R-114, R-115, R-117, R-148 have no screen, each with a reason) |
| Contracts (`check_contracts.py`) | Pass (0.2.0) | 12 JSON Schemas compile, all `$ref`s resolve, 63 examples and recorded stream events validate (new: group-chat reply contract, envelope and result, a memory suggestion, chat domain and analytics events, a recorded group-chat stream); `openapi.yaml` 126 operations (+22) and `research-openapi.yaml` 40 validate against OpenAPI 3.1; the stream check now also fails on a private value or personal memory in a group-chat recording |
| Database (`db/check_schema.sh`) | Pass | DDL loads into PostgreSQL 16; 61/61 privacy and separation checks (36 new: private chat owner-only, the mention-only 30-message group read, operators and research kept out of chats, report snapshot only, memory consent, sensitive-category and money refusals, scope, owner delete, withdrawal) |
| Privacy notice (`check_notice.py`) | Fails as before, by design | Only the four owner facts (entity, address, domain, date); CR-01 adds no placeholder. Blocks RUNBOOK A8 only |
| Contrast (`check_contrast.py`) | Pass | 24/24 pairs; tokens unchanged |
| Screens drawn | Not in this PR | S-48–S-52 and the 12 revised screens are specified in UI_DESIGN.md; drawing is the next step |

### G2 check, Stage 2a parts (2026-12-01)

Design docs: [ARCHITECTURE.md](../docs/architecture/ARCHITECTURE.md), [AGENT_ARCHITECTURE.md](../docs/architecture/AGENT_ARCHITECTURE.md), [ADR-001–ADR-026](../docs/adr/README.md), [docs/contracts/](../docs/contracts/README.md).

| Criterion | Result | Evidence |
|---|---|---|
| Traceability is complete (2a part: requirements → components) | Pass | 122/122 pilot R-xx map to components; travel R-123–R-136 map to none (X-01). 30/30 NFR-xx have a quality scenario. AS-01–AS-06 each map to a task contract, a component and an approval; AS-07/08 deferred with travel. Scripted check, no broken links. The R-xx → screen part is Stage 2b/2c. |
| Contracts are versioned | Pass (0.1.0 draft) | `check_contracts.py`: 12 JSON Schemas compile, all `$ref`s resolve, 49 examples and recorded stream events validate, and both OpenAPI files (143 operations) validate against the official OpenAPI 3.1 schema. `db/check_schema.sh`: the DDL loads into PostgreSQL 16 and passes 25/25 privacy and separation checks. Contracts become 1.0.0 at G2 sign-off. |
| Agent review checklist passes | Pass in design; needs your review | [AGENT_ARCHITECTURE.md, checklist](../docs/architecture/AGENT_ARCHITECTURE.md#agent-review-checklist-pre-check-for-g2). The ten agent decisions are ADR-005, ADR-008, ADR-013–ADR-019, ADR-021. |
| Nothing is designed that no requirement asks for | Pass | Every component maps to an R-xx or NFR-xx. Three security tactics serve NFRs rather than an R-xx and are kept: TOTP for staff and the recovery link shown once at join (ADR-006, NFR-05/06), and the first-party attribution cookie (ADR-011, R-117). |
| No open choice blocks M0 (Stage 2 step 1) | Pass | IaC tool (ADR-023), model IDs (ADR-018), AG-UI protocol (ADR-008) and cost caps (ADR-022) are decided. TECH_STACK.md (2b) lists them with versions. |
| Threat model reviewed; screens approved; prototypes match | Not in 2a | Stage 2b (SECURITY.md) and 2c (canvas, HTML). |

**Stage 2a gaps: all closed on 2026-12-01** (on the product owner's instruction to close them and merge):

| # | Gap | Resolution |
|---|---|---|
| 1 | A member's own private note sent to the model | Confirmed. It is what Q-07's accepted answer requires; it runs only on the member's request, under ADR-025's controls (no participant data before they are approved), and manual entry stays available (ADR-017) |
| 2 | Three security tactics | Kept (row above) |
| 3 | Q-34 cost caps | Set, then revised for GPT-6 Luna: ₹0.50–₹5 per run, ₹50 per workspace owner, ₹2,000 per study, 40 review items a week (ADR-022) |
| 4 | Versions to pin | Model IDs pinned on the India profile; Haiku 4.5 lacks native structured outputs there, so every task uses forced tool output plus schema validation (ADR-018). AG-UI 1.x fields verified (ADR-008). IaC: Terraform (ADR-023). Package versions come from the M0 lockfiles |
| 5 | OpenAPI lint | Both files validate against the official OpenAPI 3.1 schema, now vendored and part of `check_contracts.py`. The lint found 13 stray keys from unquoted commas; all fixed |
| 6 | DB draft omissions | Added private-condition write functions, RLS on every member-scoped and personal table, and indexes; 25/25 checks pass |
| 7 | Retention values the PRD does not set | Set in ADR-021 as pilot defaults for legal review before enrollment (Q-37; RUNBOOK item 7) |
| 8 | SLOs and KPI → event mapping | SLOs per key journey set in ADR-021. The KPI → event mapping already lives in REQUIREMENTS.md; every named event exists in the analytics schema. OBSERVABILITY.md (2b) adds signals, dashboards and alerts |
| 9 | Email and model access | Replanned by phase (2026-12-01): Mailpit and an OpenAI development project locally now; SES and the India-residency OpenAI project at the AWS cut-over. [RUNBOOK.md, Pre-pilot setup](../docs/ops/RUNBOOK.md) L1–L2, A2–A3 |
| 10 | Catalogue curation | Operator work. Intake template and steps: RUNBOOK L6, before recruiting |

### G2 check, Stage 2b parts (2026-12-01)

Design docs: [UI_DESIGN.md](../docs/product/UI_DESIGN.md), [TECH_STACK.md](../docs/architecture/TECH_STACK.md), [SECURITY.md](../docs/architecture/SECURITY.md), [OBSERVABILITY.md](../docs/architecture/OBSERVABILITY.md), [ADR-027–ADR-033](../docs/adr/README.md).

| Criterion | Result | Evidence |
|---|---|---|
| Traceability is complete (2b part: requirements and journey steps → screens) | Pass | `check_ui_trace.py`: 47 screens; 122/122 pilot R-xx traced (118 to screens; R-106, R-114, R-115, R-117 have no screen, each with a reason); 68 steps across the 8 in-scope journeys each map to a screen; every screen has a purpose row, an R-xx and a state row. Travel R-123–R-136 have no screens (X-01) |
| Every layer has a chosen tool (TECH_STACK) | Pass | Each layer linked to its ADR, split into Phase L, A and G; AG-UI SDKs `@ag-ui/core` 0.0.58 and `ag-ui-protocol` 0.1.18. Versions marked *(confirm)* get their exact patch in the M0 lockfiles (ADR-032) |
| Threats have mitigations or accepted risks; threat model reviewed (SECURITY) | Pass | 39 STRIDE threats (TH-01–TH-39), each mitigated or tied to an accepted risk; the five agent risks plus fabrication and cost abuse. Reviewed 2026-12-01 by the tech lead; the product owner delegated the open risk calls ("take the right call"): AR-02 closed by self-hosting the basemap (ADR-035), AR-06 and AR-07 confirmed |
| Every key journey has an SLO (OBSERVABILITY) | Pass | SLIs for J-01–J-05, J-08 and the platform, including time to first event for agent runs; alerts generated from one table for both phases; every KPI-01–KPI-12 mapped to its events or records |
| Contracts are versioned | Pass (0.1.x draft) | Additive in 2b: `openapi.yaml` 0.1.2 (`prompt_ref`, `POST /v1/client-telemetry`), `research-openapi.yaml` 0.1.1 (prompt links on interventions); `check_contracts.py` OK, 104 + 40 operations |
| Nothing is designed that no requirement asks for | Pass | Every screen lists R-xx; 2b additions serve NFRs: client telemetry (NFR-01, NFR-04), the probe (NFR-15), the canary (NFR-08), 13-month access logs and the join switch (NFR-28) |
| Screens approved; prototypes match | Not in 2b | Stage 2c |

**Stage 2b gaps: decided 2026-12-01** on the product owner's delegation ("take the right call"):

| # | Gap | Resolution |
|---|---|---|
| 1 | Threat model and accepted risks not reviewed | Reviewed. AR-02 (OSM tile server sees users' IPs) closed by ADR-035; AR-06 (unknown email not retried) confirmed, since the prompt is always in the in-product inbox; AR-07 (no edge protection locally) confirmed, bound to localhost with synthetic data |
| 2 | Phase A budget (≈ $535 or ≈ $400) | ADR-034: Graviton, one WAF at CloudFront with the ALB locked to it, staging without NAT, GuardDuty on. ≈ $455 a month (≈ ₹41,000); ≈ $420 once a Savings Plan is bought after the first month. The Savings Plan waits because it is a one-year commitment |
| 3 | DPDP Rule 8(3) one-year retention; cross-border inference | Proposed position for counsel in SECURITY.md: keep the processing record (access, security and audit logs) 13 months and content data on its purpose-limited periods; a sealed legal-hold store is the ready fallback if counsel disagrees. Owner action: RUNBOOK A6 |
| 4 | About 20 versions to confirm; AWS prices approximate | Unchanged: exact pins in the M0 lockfiles; Pricing Calculator at A1 |
| 5 | Production map tiles | ADR-035: self-hosted Protomaps PMTiles basemap on our own storage; no provider, no cost, no third party sees users. Replaces RUNBOOK A7's open choice |
| 6 | MinIO images gone | Closed: SeaweedFS (ADR-031) |
| 7 | Privacy notice, grievance contact, legal review | Notice and consent wording drafted ([PRIVACY_NOTICE.md](../docs/product/PRIVACY_NOTICE.md)). Grievance contact is a role held by the product owner at `privacy@{domain}`, no personal name needed until someone is appointed. Data Fiduciary: the entity running the pilot, or the individual if no company exists. Counsel packet with seven questions and a cover email ready ([LEGAL_REVIEW_PACKET.md](../docs/ops/LEGAL_REVIEW_PACKET.md)). `check_notice.py` blocks the A8 gate while the four facts only the owner has (entity, postal address, domain, publication date) are unfilled |

Owner actions still open (not design gaps): RUNBOOK Phase L (L1–L8), Phase A (A1–A8), Phase G (G1–G3).

| Milestone | Scope | Status | Exit date |
|---|---|---|---|
| M0 Foundation | Walking skeleton per docs/PROCESS.md, Milestones, on the local Compose stack (ADR-024) | Not started | TBD |
| AWS cut-over | Phase A in RUNBOOK; ends at the participant-data gate (A8) | Not started | Before recruiting |

Feature milestones (M1–Mn) and hardening are defined in Stage 3 (plans/DELIVERY_PLAN.md).

## M0 specs
| Spec | Requirements | Screens | Branch / PR | Status | Owner |
|---|---|---|---|---|---|

## Screens
Canvas: **[Isla screens v1](https://claude.ai/artifact/7Mu1Cf8BnbxL64kMMUdrYw)** (Claude Design; private to the owner until shared). Inventory, requirements and states per screen: [UI_DESIGN.md](../docs/product/UI_DESIGN.md#screen-inventory). Shared values: [tokens.md](../docs/design/tokens.md) (`check_contrast.py`: 24/24 pairs pass WCAG 2.2 AA).

Approval is journey by journey (G2). The canvas opens on **Start here**, then two sets of journey pages: **Mobile** (phone browser, 360 px) and **Desktop** (desktop browser, 1280 px; staff consoles are desktop only). Each page starts with a brief (problem, what Isla does, KPIs, moat and proof checkpoint, steps → screens), then the screens in step order, each with a note (steps, stories, gate, R-xx, problem, moat, states to come). The full journey map and "what it solves" tables are the last two pages, as reference.

| Journey | Mobile page | Desktop page | Screens (state frames in brackets) | Status |
|---|---|---|---|---|
| J-01 Publish and try | Yes | Yes | S-06, S-07, S-08, S-09, S-01, S-02, S-05 (email sent) | Client review (S-01 gained **Plan an outing** for J-11.1, 2026-12-02) |
| J-02 Fix the blocking stop *(revised, CR-01)* | Yes | Yes | S-11, S-12, S-13, S-14, S-10 (map, More menu), S-15 (run), S-16 (run, blocked), S-17 (agreed, stale), S-18, S-21, S-20, S-19, S-48 (mention, limits), S-49 (options and memory), S-52 (this group, memory off), S-30 | Client review (CR-01 drawn 2026-12-02) |
| J-03 On the day and after *(revised, CR-01)* | Yes | Yes | S-22 (offline), S-23, S-31, S-24, S-48 offline | Client review (CR-01 drawn 2026-12-02) |
| J-04 A correction travels | Yes | Yes | S-25, S-26, S-27 | Client review |
| J-05 Plan the next one *(revised, CR-01)* | Yes | Yes | S-33, S-28, S-29 (run), S-50 from Plan the next one, S-32 | Client review (CR-01 drawn 2026-12-02) |
| J-09 Report and moderation *(revised, CR-01)* | Yes | Yes | S-04 (sent), S-03 (invite), S-48 message actions, S-51 (sent); desktop adds S-05 staff code and the ops console S-34–S-37 (wireframes) | Client review (CR-01 drawn 2026-12-02) |
| J-10 Study setup | — | Yes | S-38, S-39, S-40 (wireframes) | Client review |
| J-08 Evidence to decision | — | Yes | S-41–S-47 (wireframes) | Client review |
| J-11 Plan an outing alone *(new, CR-01)* | Yes | Yes | S-50 (start, unavailable), S-10 solo, S-49 solo; S-33, S-29, S-11 are drawn on J-05 and J-02 and linked from the brief | Client review (drawn 2026-12-02) |

**CR-01** (chat space and Companion conversation) revises J-02, J-03, J-05 and J-09, adds J-11 and adds S-48–S-52. All 52 screens are now on the canvas (159 frames: mobile and desktop, plus state frames). J-10 and J-08 are unchanged; J-04 gained two branch steps (frames unchanged) and J-01's S-01 gained **Plan an outing**. Frames on each page follow UI_DESIGN.md's step table (`check_canvas_sync.py`). S-06, S-30, S-32, S-36 and S-37 are on no journey step (`check_ui_trace.py`); they sit on the page of the journey they support.

## Change requests

| CR | Request | Impact | Status |
|---|---|---|---|
| [CR-01](../docs/sources/CR-01-chat-and-companion.md) | Group chat per plan, private Companion chat, Companion in the group chat on @mention, solo local planning, **Companion memory map** (personal and group) | [Impact analysis](changes/CR-01-impact.md): 12 requirements changed, 19 new, J-11, AS-09–AS-12, D-06, S-48–S-52, ADR-036, ADR-037 + 10 amended, about +8–12 engineer-weeks; [implementation tracking](changes/CR-01-impact.md#implementation-tracking) | **Approved** 2026-12-02. **Stage 1–2 docs, ADR-036, ADR-037 and contracts 0.2.0 applied and approved (PR #9, 2026-12-02).** **Screens drawn 2026-12-02 (`design/screens-cr01`), in client review.** Next: client review of J-02, J-03, J-05, J-09, J-11 |

## Open questions and risks

- **No open requirement questions.** Q-38–Q-51 (CR-01) are resolved: A-38–A-45 decided 02:46, Q-46 and A-47–A-51 approved 02:50 on 2026-12-02 ([QUESTIONS.md](../docs/product/QUESTIONS.md#cr-01-decisions-2026-12-02)). Accepted answers with later checkpoints ([QUESTIONS.md](../docs/product/QUESTIONS.md#accepted-with-the-checkpoint-the-prd-names)):
  - **Decided in Stage 2a:** Q-08, Q-32, Q-33 (product owner) and Q-11, Q-35 (tech lead); see [QUESTIONS.md, Stage 2a decisions](../docs/product/QUESTIONS.md).
  - **Decided in Stage 2b (tech lead, 2026-12-01):** Q-15, Q-16 (ADR-027), Q-17 (ADR-028), Q-21 (ADR-029).
  - **Before enrollment:** Q-28–Q-31 (retention, adult confirmation, contact cadence, named owners). Q-34 cost caps are set (ADR-022).
- **Deferred owner inputs (not a priority; the product owner will supply them later, noted 2026-12-01):** the legal entity's name, its postal address, the domain, and the notice's publication date. They fill the four placeholders in [PRIVACY_NOTICE.md](../docs/product/PRIVACY_NOTICE.md) and block only recruiting: `check_notice.py` must pass at RUNBOOK A8. Stage 2c, Stage 3 and the local MVP do not wait on them. Sending the counsel packet (A6) waits with them.
- **Risk: legal review.** DPDP obligations (Q-37) are accepted as assumptions; a client legal review before enrollment is recommended (RUNBOOK A6).
- **Risk: cross-border model inference.** OpenAI's India data residency stores data at rest in India, but inference runs in the US or Europe (ADR-025). Needs the legal review (A6) and approved retention controls (L7) before participant data.
- **Participant-data gate.** No real participant personal data until Phase A is live and ADR-025's controls are approved (ADR-024, RUNBOOK A8). Local work uses synthetic or team data only.
- **Risk: DPDP minimum retention.** The DPDP Rules 2025 (in force 13 May 2027) ask for at least one year of personal data, traffic data and logs; several ADR-021 periods are shorter by design. Access logs are now 13 months; the rest is for the legal review (A6; SECURITY.md).
- **Risk: single signatory.** G1 was signed by the repo owner as product owner and tech lead. If a separate client product owner exists, add their confirmation here.
- **Pre-enrollment task:** two reviewers calibrate on the partial-outing worked example (Q-25).
- **Project setup.** The `main` ruleset (squash only, PR required, auto-delete head branches) is not verified from here.

## Recent decisions

- 2026-12-02 · **Journey sync audit** (product owner asked to check every journey against its screens and capture all journeys): all fixes on the canvas, in UI_DESIGN.md (J-04.b2, J-04.b3) and in the new `check_canvas_sync.py`; see the G2 check above. Two calls: S-01 Explore gets **Plan an outing** now, so J-11 is captured from both of its entries (this resolves the question raised with the screens); the phone's More tab opens a More menu, drawn on mobile only because the desktop sidebar already lists those items.
- **Noted, not changed:** UI_DESIGN.md's S-29 row says **Create my plan** opens S-11 (Share), while the J-11 flow shows S-29 → S-10. The canvas follows the S-29 row; S-11 links back to the plan.

- 2026-12-02 · **CR-01 screens drawn** (branch `design/screens-cr01`). Calls made while drawing, all reversible (no ADR):
  - **One tab bar everywhere in the workspace:** Plan, Map, Chat, Group, More, with an unread count and an "@" mention badge on Chat. It replaces the four-tab bar on every workspace screen (S-10, S-10 map, S-16, S-18, S-19, S-22), and the desktop sidebar gains Chat, Ask Isla privately and What Isla remembers.
  - **Desktop conversation panel:** 400 px beside the plan, with two tabs, *Group chat* and *Only you · Isla*. S-48 and S-49 on desktop are that panel open on the plan.
  - **Where screens live:** S-50 is drawn on the J-11 page; J-05 shows its "from Plan the next one" state. S-52 is on J-02 (step J-02.b9). The S-48 states sit on the journey that uses them (J-02, J-03 offline, J-09 message actions).
  - **S-01 is unchanged.** UI_DESIGN.md's navigation model says Explore also offers **Plan an outing** (J-11.1), but S-01 is not in CR-01's revised list and J-01 is ready to approve. J-11 starts from My plans (S-33) on the canvas. Owner decision below.
  - **tokens.md:** five contrast pairs added for chat text (private and info text on white and grey, white on the mention badge); no colour changed.

- 2026-12-02 · **CR-01 doc update approved by the product owner** ("approved", 03:34): the docs and contracts in PR #9, the tech-lead calls listed below (including the two deviations: private chat and personal memory in the `private` schema), and threats TH-40–TH-49. Next stage: draw S-48–S-52 and the 12 revised screens.

- 2026-12-02 · **CR-01 applied to the Stage 1–2 docs and contracts** (branch `cr/01-apply-docs`, PR #9). Tech-lead calls made while applying it, each recorded in an ADR (approved 03:34):
  - **Private chat and personal memory in the `private` schema**, not `core` as the impact analysis said: both hold C3 data, so they follow ADR-017's function-only rule (ADR-036, ADR-037). Group chat and group memory are in `core` with row-level security, as proposed.
  - **Chat delivery:** PostgreSQL LISTEN/NOTIFY wakes the conversation streams; the outbox alone (10 s relay target) could not meet NFR-31's 2 s (ADR-036). A third stream kind, the conversation stream (ADR-008 amended).
  - **Companion replies never post themselves:** a reply is a candidate the acceptance step posts, carries no actions, and is streamed only after acceptance. Group-scope runs never receive private values, private chats or personal memory; ADR-017's "member's own" exception now covers that member's own private chat, conditions and personal memory in their own runs (ADR-017 amended).
  - **Start a plan for this group** invites group members (one-tap join with consent); nobody is added automatically (ADR-037).
  - **Chat digest** at 19:00 IST, counts and mentions only, never message text (ADR-009 amended). No link previews in chat.
  - **Memory boundaries in code:** a versioned sensitive-term list checked at every save, plus a database check that refuses money amounts in group memory (ADR-037). `core.preference_profile` retired: preferences are personal memory entries (R-30).
  - **Reply budgets:** ₹0.50 per reply run, ₹0.25 per memory suggestion; 30 replies per plan and 15 per person per day within ₹50 per owner (ADR-022 amended). Chat SLOs: delivery ≤ 2 s, Companion reply posted ≤ 20 s at p95 (ADR-021 amended).
  - **Also changed, to stay consistent:** J-09 gains message reports (R-146, US-25); AS-11 also serves J-05's conversation entry; ADR-025's effort table lists the new task types; `check_ui_trace.py` includes J-11.

- 2026-12-02 · **CR-01 approved by the product owner** ("looks good", 02:50): scope including the memory map, estimate +8–12 engineer-weeks, chat built on our stack (Q-46 → ADR-036), memory defaults A-47–A-51.
- 2026-12-02 · **CR-01 defaults decided by the product owner:** group chat only; text, links and plan cards; the Companion reads at most the last 30 group messages, only when mentioned; messages kept 90 days after a plan closes; opt-in daily email digest; 30 Companion replies per plan and 15 per person per day; solo planning uses P-03; time in Isla's chat counts as organizer time. **Added to CR-01:** a Companion memory map for groups and solo users (analysed; assumptions A-47–A-51 await approval).
- 2026-12-02 · **CR-01 received and analysed** (chat space and Companion conversation, the product owner's retention driver). Recorded verbatim in docs/sources; impact analysis in plans/changes/CR-01-impact.md. No baselined doc changed; J-02, J-03, J-05 and J-09 screen approval on hold.
- 2026-12-01 · **Canvas regrouped for review** (product owner found it overwhelming): a Start here page; Mobile and Desktop journey pages, each opening with a what-it-solves brief; shorter notes; reference cards removed; full map and what-it-solves tables moved to two reference pages at the end. No screen content or requirement changed.
- 2026-12-01 · **Canvas v1 revised after design review** (product owner asked to resolve all issues): Isla stays a responsive web app, mobile first (PRD *MVP decision*: "mobile web link"; NFR-27 desktop browsers), and every participant screen now also has a desktop-browser frame (site header, workspace sidebar instead of bottom tabs, two-column S-02, S-07, S-10, S-16, S-17, S-27). Fixed: frames fitted to measured content (9 were clipped, staff frames had empty space); stacked states split into their own frames (S-03, S-04, S-05, S-17); map tab drawn (S-10); S-16/S-17 numbers made consistent; Publish on S-10 waits until after the outing; S-07 spend inline on its stop and photo upload with alt text; S-17 answers are Accept/Decline buttons; S-43 wording and wrapping. tokens.md gains desktop layout tokens. UI_DESIGN.md unchanged.
- 2026-12-01 · **Stage 2c canvas v1 ready for client review** (branch `design/screens-v1`): tokens.md with a contrast check; one Claude Design canvas with the journey map, a "what it solves" page and eight journey pages (47 screens, 5 state variants, notes under each). Tech lead decided, no ADR (reversible, recorded in tokens.md): Plus Jakarta Sans for headings and Inter for body, self-hosted in production; no dark mode in the pilot (not asked for). Synthetic data only (Indiranagar; invented venues and people). The existing Olympus design system was not used (other project).
- 2026-12-01 · **Owner items decided on delegation:** grievance contact as a role (product owner) plus a monitored mailbox; Data Fiduciary is the entity running the pilot, or the individual if no company exists; counsel packet and cover email ready; `check_notice.py` added to the A8 gate so the notice cannot go live with placeholders.
- 2026-12-01 · **Stage 2b review calls** (tech lead, on the product owner's delegation): threat model reviewed; AR-06, AR-07 confirmed; AR-02 closed. ADR-034 lean AWS shape (≈ $455 a month, ≈ $420 with a Savings Plan after month one). ADR-035 self-hosted OSM basemap (PMTiles), so the public tile server is never used. Draft privacy notice and consent wording for counsel (PRIVACY_NOTICE.md); proposed Rule 8(3) position with a legal-hold fallback (SECURITY.md).
- 2026-12-01 · **Stage 2b done** (branch `docs/stage-2b-design`): UI_DESIGN.md (47 screens, flows, states, R-xx trace with `check_ui_trace.py`), TECH_STACK.md (pinned versions per layer and phase, monthly cost), SECURITY.md (STRIDE, roles, data classes, secrets, DPDP, agent risks), OBSERVABILITY.md (signals, SLIs, alerts, redaction, KPI events). Tech lead decided Q-15/Q-16 (ADR-027), Q-17 (ADR-028), Q-21 (ADR-029), and ADR-030 (telemetry), ADR-031 (SeaweedFS replaces MinIO, whose images are gone), ADR-032 (runtimes and pinning), ADR-033 (web client). ADR-021 adds 13-month access logs. Contracts: additive `prompt_ref` and client telemetry. Nothing expensive to reverse was decided.
- 2026-12-01 · **Product owner accepted for now:** model inference outside India (still subject to the legal review, A6) and requesting OpenAI retention controls now (L7). Google Maps: the product owner will apply for the Google Cloud free trial for development; billing for production is still to be decided (RUNBOOK G1).
- 2026-12-01 · **Stage 2a amendments merged (PR #4)** (product owner's decisions): build and run the MVP locally with Docker Compose, with AWS still the target before recruiting (ADR-024). Model provider changed to GPT-6 Luna through the OpenAI API (ADR-025; ADR-018 superseded in part; ADR-022 caps recomputed). Map display uses Leaflet and OpenStreetMap tiles now, with Google Maps planned (ADR-026). Contracts 0.1.1 add an optional `google_place_id`. RUNBOOK setup is replanned into Phase L, A and G.

- 2026-12-01 · **Stage 2a gaps closed; PR #3 merged.** New ADR-022 (cost caps, Q-34) and ADR-023 (Terraform). ADR-018 pins Claude Sonnet 5 and Haiku 4.5 on Bedrock's India profile, with forced tool output because Haiku 4.5 lacks structured outputs there. ADR-021 sets retention defaults and SLOs per journey. ADR-008 pins AG-UI 1.x fields. The DB draft is complete for the pilot's privacy model. Owner actions are in RUNBOOK.md.

- 2026-12-01 · **Stage 2a done** on branch `docs/stage-2a-design`: architecture, agent architecture, 21 ADRs, contracts 0.1.0. Product owner approved on 2026-11-30: AWS ap-south-1 (ADR-002), RDS PostgreSQL 17 (ADR-003), guest sessions with recovery links (ADR-006, Q-32), venue catalogue with OSM routing (ADR-007, Q-08), Claude on Bedrock India (ADR-018, Q-33). Tech lead decided the other 16 ADRs, including Q-11 (email, ADR-009) and Q-35 (ADR-020).

- 2026-11-30 · **G1 passed.** All 37 questions resolved (20 from the PRD, 17 by accepted assumption, including Q-19: AI-assisted development allowed with privacy mode and synthetic data only). REQUIREMENTS.md baselined as v1.0.

- 2026-11-30 · Stage 1 questions answered from the PRD: 20 resolved, 16 deferred to PRD-named owners and checkpoints, 1 open (Q-19). Changes: R-17, R-42 → Must; R-28, R-29, R-46, R-48, R-55, R-64, R-68 updated; AS-03 → L3; research tooling release → Pilot. Totals now 110 Must, 9 Should, 3 Could, 14 Won't.

- 2026-11-30 · Stage 1 draft baseline written: 136 R-xx (108 Must, 11 Should, 3 Could, 14 Won't), 30 NFR-xx, 22 features, 14 KPIs, 37 questions. No DISCOVERY.md: no existing system is involved (A-20).
- 2026-11-30 · ID convention: the PRD's own IDs are written `PRD·P05`, `PRD·T07`, `PRD·R03`, `PRD·Q2` so they never collide with our `P-xx`, `R-xx`, `Q-xx`. Added labels `AS-xx` (agent step), `V-xx` / `D-xx` (value / moat hypotheses), `X-xx` (out of scope). Documentation convention only; no ADR.
- 2026-11-30 · Repo bootstrapped (Stage 0). PRD stored as `docs/sources/PRD-v2.4.md`, using the PRD's own version number rather than the template's `PRD-v1.0`. No ADRs yet.
