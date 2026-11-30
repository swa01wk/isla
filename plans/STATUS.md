# STATUS: Isla        Updated: 2026-11-30
Current stage: Stage 1 — Requirements intake (in review) | Current milestone: none (pre-M0) | Next gate: G1 Requirements baseline on TBD (after the client answers the G1 questions)

## Gates

| Gate | Signed by | Status | Date |
|---|---|---|---|
| G1 Requirements baseline | Product owner, tech lead | In review — fails on client confirmation (see below) | |
| G2 Design review and screens | Tech lead (design), product owner (screens) | Not started | |
| G3 Milestone scope and dates | Product owner | Not started | |
| G4 Milestone exit | Product owner (UAT), tech lead (checklist) | Not started | |
| G5 Go-live | Product owner, production operator | Not started | |

### G1 check (2026-11-30, draft baseline)

| Criterion | Result | Evidence / what fails |
|---|---|---|
| Personas, journeys, stories, value and defensibility hypotheses exist and the client has confirmed them | **Fail** | All exist in [REQUIREMENTS.md](../docs/product/REQUIREMENTS.md#product-framing) (P-01–P-09, J-01–J-10, US-01–US-20, V-01–V-03, D-01–D-05). Not yet confirmed: Q-02, Q-03. |
| Every user-facing Must R-xx traces to a user story and its journey | Pass (draft) | 108 Musts, all traced. 12 of them (R-76, R-79–R-81, R-83–R-85, R-91–R-93, R-95, R-96) trace to proposed stories US-17–US-20 / J-09–J-10, pending Q-02. |
| Agent steps have a target maturity level, a verifier or owner, and a human approver for consequential actions | **Fail** | AS-01–AS-08 drafted with all fields, all proposed: Q-04. |
| Every PRD section maps to at least one R-xx or is out of scope | Pass | Coverage table: 38 headings plus the preamble. |
| Every Must has acceptance criteria | Pass | 136 R-xx with 185 Given/When/Then criteria; 30 NFR-xx each with one. |
| The client has answered the questions or accepted the assumptions | **Fail** | 37 open in [QUESTIONS.md](../docs/product/QUESTIONS.md); 7 are G1-blocking: Q-01–Q-06, Q-25. |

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

- **Baseline scope (Q-01, G1).** Draft baseline = Discovery + Local social pilot. Travel MVP (R-123–R-136) is Won't and needs its own intake before any travel milestone.
- **G1-blocking questions for the product owner:** Q-01 scope, Q-02 framing, Q-03 value and moat, Q-04 agent steps, Q-05 agreement rule, Q-06 visibility of conditional status. **For the research lead:** Q-25 partial-attendance rule.
- **Expensive-to-reverse choices for Stage 2 (need your approval):** Q-32 guest identity and sign-in, Q-33 model provider and data residency, Q-08 venue data source.
- **Named owners missing (Q-31).** Research lead, independent reviewer, pilot duty owner and creator lead must be named before enrollment.
- **Sources referenced but not in the repo (Q-18).** "Isla market assessment" and "Initial Isla travel plan"; assumed not authoritative.
- **Project setup.** The `main` ruleset (squash only, PR required, auto-delete head branches) is not verified from here.

## Recent decisions

- 2026-11-30 · Stage 1 draft baseline written: 136 R-xx (108 Must, 11 Should, 3 Could, 14 Won't), 30 NFR-xx, 22 features, 14 KPIs, 37 questions. No DISCOVERY.md: no existing system is involved (A-20).
- 2026-11-30 · ID convention: the PRD's own IDs are written `PRD·P05`, `PRD·T07`, `PRD·R03`, `PRD·Q2` so they never collide with our `P-xx`, `R-xx`, `Q-xx`. Added labels `AS-xx` (agent step), `V-xx` / `D-xx` (value / moat hypotheses), `X-xx` (out of scope). Documentation convention only; no ADR.
- 2026-11-30 · Repo bootstrapped (Stage 0). PRD stored as `docs/sources/PRD-v2.4.md`, using the PRD's own version number rather than the template's `PRD-v1.0`. No ADRs yet.
