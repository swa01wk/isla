# STATUS: Isla        Updated: 2026-11-30
Current stage: Stage 1 complete; next Stage 2 — Design | Current milestone: none (pre-M0) | Next gate: G2 Design review and screens on TBD

## Gates

| Gate | Signed by | Status | Date |
|---|---|---|---|
| G1 Requirements baseline | Product owner, tech lead | **Passed** — signed by the product owner and tech lead (repo owner @swa01wk) by instruction in the Stage 1 thread | 2026-11-30 |
| G2 Design review and screens | Tech lead (design), product owner (screens) | Not started | |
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
  - **Stage 2, need product-owner approval (expensive to reverse):** venue data source (Q-08), guest identity and sign-in (Q-32), model provider and residency (Q-33).
  - **Stage 2, tech lead decides with an ADR:** Q-11 channel, Q-15–Q-17, Q-21, Q-35.
  - **Before enrollment or automated runs:** Q-28–Q-31 (retention, adult confirmation, contact cadence, named owners), Q-34 cost caps.
- **Risk: legal review.** DPDP obligations (Q-37) are accepted as assumptions; a client legal review before enrollment is recommended.
- **Risk: single signatory.** G1 was signed by the repo owner as product owner and tech lead. If a separate client product owner exists, add their confirmation here.
- **Pre-enrollment task:** two reviewers calibrate on the partial-outing worked example (Q-25).
- **Project setup.** The `main` ruleset (squash only, PR required, auto-delete head branches) is not verified from here.

## Recent decisions

- 2026-11-30 · **G1 passed.** All 37 questions resolved (20 from the PRD, 17 by accepted assumption, including Q-19: AI-assisted development allowed with privacy mode and synthetic data only). REQUIREMENTS.md baselined as v1.0.

- 2026-11-30 · Stage 1 questions answered from the PRD: 20 resolved, 16 deferred to PRD-named owners and checkpoints, 1 open (Q-19). Changes: R-17, R-42 → Must; R-28, R-29, R-46, R-48, R-55, R-64, R-68 updated; AS-03 → L3; research tooling release → Pilot. Totals now 110 Must, 9 Should, 3 Could, 14 Won't.

- 2026-11-30 · Stage 1 draft baseline written: 136 R-xx (108 Must, 11 Should, 3 Could, 14 Won't), 30 NFR-xx, 22 features, 14 KPIs, 37 questions. No DISCOVERY.md: no existing system is involved (A-20).
- 2026-11-30 · ID convention: the PRD's own IDs are written `PRD·P05`, `PRD·T07`, `PRD·R03`, `PRD·Q2` so they never collide with our `P-xx`, `R-xx`, `Q-xx`. Added labels `AS-xx` (agent step), `V-xx` / `D-xx` (value / moat hypotheses), `X-xx` (out of scope). Documentation convention only; no ADR.
- 2026-11-30 · Repo bootstrapped (Stage 0). PRD stored as `docs/sources/PRD-v2.4.md`, using the PRD's own version number rather than the template's `PRD-v1.0`. No ADRs yet.
