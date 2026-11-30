# STATUS: Isla        Updated: 2026-11-30
Current stage: Stage 1 — Requirements intake | Current milestone: none (pre-M0) | Next gate: G1 Requirements baseline on TBD

## Gates

| Gate | Signed by | Status | Date |
|---|---|---|---|
| G1 Requirements baseline | Product owner, tech lead | Not started | |
| G2 Design review and screens | Tech lead (design), product owner (screens) | Not started | |
| G3 Milestone scope and dates | Product owner | Not started | |
| G4 Milestone exit | Product owner (UAT), tech lead (checklist) | Not started | |
| G5 Go-live | Product owner, production operator | Not started | |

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

- **ID collision (Stage 1).** The PRD already uses P01–P12 (social capabilities), T01–T18 (travel) and R01–R12 (research agent). PROCESS.md uses `P-xx` for personas and `R-xx` for functional requirements. Stage 1 must decide how REQUIREMENTS.md keeps the PRD's IDs traceable without reusing `P`/`R` for a different meaning.
- **Sources referenced but not in the repo.** The PRD cites an "Isla market assessment" and an "Initial Isla travel plan" (ChatGPT library links) as inputs. If either is authoritative for scope, the product owner should add it to docs/sources/.
- **Project setup.** The Claude project has no custom instructions yet; PROCESS.md, "Running it in a Claude project", step 5. The `main` ruleset (squash only, PR required, auto-delete head branches) is not verified from here.

## Recent decisions

- 2026-11-30 · Repo bootstrapped (Stage 0). PRD stored as `docs/sources/PRD-v2.4.md`, using the PRD's own version number rather than the template's `PRD-v1.0`. No ADRs yet.
