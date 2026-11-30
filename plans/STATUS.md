# STATUS: Isla        Updated: 2026-11-30
Current stage: Stage 1 — Requirements intake (ready for G1 sign-off) | Current milestone: none (pre-M0) | Next gate: G1 Requirements baseline on TBD (sign-off)

## Gates

| Gate | Signed by | Status | Date |
|---|---|---|---|
| G1 Requirements baseline | Product owner, tech lead | Ready for sign-off — content criteria pass; awaiting signatures and Q-19 | |
| G2 Design review and screens | Tech lead (design), product owner (screens) | Not started | |
| G3 Milestone scope and dates | Product owner | Not started | |
| G4 Milestone exit | Product owner (UAT), tech lead (checklist) | Not started | |
| G5 Go-live | Product owner, production operator | Not started | |

### G1 check (re-run 2026-11-30, after answering questions from the PRD)

| Criterion | Result | Evidence / what remains |
|---|---|---|
| Personas, journeys, stories, value and defensibility hypotheses exist and the client has confirmed them | Pass on content; **needs product-owner confirmation** | Framing derived from the PRD with citations (Q-02, Q-03 resolved). Confirmation is the product owner's G1 signature. |
| Every user-facing Must R-xx traces to a user story and its journey | Pass | 110 Musts, all traced; the 12 tracing to US-17–US-20 / J-09–J-10 now cite their PRD sources. |
| Agent steps have a target maturity level, a verifier or owner, and a human approver for consequential actions | Pass | AS-01–AS-08 complete; levels and owners derived from the PRD (Q-04 resolved; AS-03 raised to L3). |
| Every PRD section maps to at least one R-xx or is out of scope | Pass | Coverage table: 38 headings plus the preamble. |
| Every Must has acceptance criteria | Pass | 186 Given/When/Then criteria across 136 R-xx; 30 NFR-xx each with one. |
| The client has answered the questions or accepted the assumptions | **Needs sign-off + Q-19** | 20 answered from the PRD; 16 deferred by the PRD to a named owner and checkpoint (accepted by signing G1); Q-19 (AI-assisted development) open. See [QUESTIONS.md](../docs/product/QUESTIONS.md). |

**To close G1:** answer Q-19; the product owner and tech lead sign, confirming the PRD-derived answers and the deferrals. Record each signature and date in the Gates table.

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

- **G1:** only Q-19 (AI-assisted development) is open; everything else is answered from the PRD or deferred by it.
- **Deferred decisions with checkpoints** ([QUESTIONS.md](../docs/product/QUESTIONS.md#deferred-by-the-prd-to-a-named-owner-and-checkpoint)):
  - **Stage 2, need your approval (expensive to reverse):** Q-08 venue data, Q-32 guest identity and sign-in, Q-33 model provider.
  - **Stage 2, tech lead decides with an ADR:** Q-11 channel, Q-15–Q-17, Q-21, Q-35.
  - **Before enrollment or automated runs:** Q-28–Q-31, Q-34; Q-37 legal review.
- **Pre-enrollment task (not G1):** two reviewers calibrate on the partial-outing worked example (Q-25).
- **Project setup.** The `main` ruleset (squash only, PR required, auto-delete head branches) is not verified from here.

## Recent decisions

- 2026-11-30 · Stage 1 questions answered from the PRD: 20 resolved, 16 deferred to PRD-named owners and checkpoints, 1 open (Q-19). Changes: R-17, R-42 → Must; R-28, R-29, R-46, R-48, R-55, R-64, R-68 updated; AS-03 → L3; research tooling release → Pilot. Totals now 110 Must, 9 Should, 3 Could, 14 Won't.

- 2026-11-30 · Stage 1 draft baseline written: 136 R-xx (108 Must, 11 Should, 3 Could, 14 Won't), 30 NFR-xx, 22 features, 14 KPIs, 37 questions. No DISCOVERY.md: no existing system is involved (A-20).
- 2026-11-30 · ID convention: the PRD's own IDs are written `PRD·P05`, `PRD·T07`, `PRD·R03`, `PRD·Q2` so they never collide with our `P-xx`, `R-xx`, `Q-xx`. Added labels `AS-xx` (agent step), `V-xx` / `D-xx` (value / moat hypotheses), `X-xx` (out of scope). Documentation convention only; no ADR.
- 2026-11-30 · Repo bootstrapped (Stage 0). PRD stored as `docs/sources/PRD-v2.4.md`, using the PRD's own version number rather than the template's `PRD-v1.0`. No ADRs yet.
