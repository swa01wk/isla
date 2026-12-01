# ADR-029: Creator-facing evidence shows a count only from three corroborated groups; KPI breakdowns suppress cells under three groups

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · Decided by the tech lead (Stage 2b; Q-21)

**Context.** A creator can see consent-safe, aggregate evidence that someone tried their recommendation (R-86, Should); a creator can never retrieve the names of private groups or members that tried a post (R-85, Must). Guardrail and KPI views show raw counts in small cohorts and suppress identifying breakdowns (R-119). Q-21 left the threshold to the tech lead; A-21 was accepted at G1: counts shown once ≥ 3 groups, otherwise "tried by at least one group". ADR-011 applies suppression in the view layer and points here for the value. The pilot is small: eight groups and up to five creators, and creators often know the people they share links with, so a count that changes the day after a known outing can identify that group (a differencing attack).

**Decision.**

*Creator-facing evidence (R-86, `creator_insights`).*
- **What is counted:** distinct workspaces started from a version of this experience (any of the creator's own versions; a correction's author sees the correction's own count) whose outcome is corroborated, including corroborated-partial (R-68).
- **Excluded:** demo content (R-16), staff and probe accounts (R-115), workspaces the creator is a member of, and workspaces whose members have all left or been erased.
- **What the creator sees:**

| Corroborated groups (N) | Shown |
|---|---|
| 0 | Nothing about attempts (the activity card says "No outings reported yet") |
| 1 or 2 | "Tried by at least one group" |
| 3 or more | "Tried by N groups" |

- **No breakdowns** by version, date, week or anything else unless every cell of the breakdown is itself 3 or more.
- **Refreshed weekly**, at Monday 00:00 Asia/Kolkata (R-118), from the previous week's reconciled outcomes, so a change cannot be tied to one outing's date.
- **Never decreases visibly below the threshold:** if an erasure or withdrawal takes N from 3 to 2, the card shows "Tried by at least one group" again; it never shows "2".
- **Never returned by any API:** group, workspace, member or outing identifiers, dates, or a count below 3. The endpoint `GET /v1/experiences/{id}/activity` returns only the label and, from N = 3, the number (R-85).
- **Notice:** the participant notice (SECURITY.md, *Personal data*) says that guide authors see an aggregate count of groups that went, never names.

*Internal KPI and guardrail views (R-119, `metrics`).*
- **Totals are shown raw**, including small numbers ("1 of 8 groups"), because the PRD's decision rules are counts out of eight.
- **Breakdowns** (by arm, week, creator, initiation label, channel or any other dimension) **suppress any cell representing fewer than 3 groups**, shown as "<3". If one cell in a row or column is suppressed and the total is shown, the next smallest cell is suppressed too, so the hidden value cannot be derived by subtraction.
- **Drill-down below the threshold** is available only to research roles with drill-down rights (R-110), inside `research-api`, and is audited.

**Alternatives.**
- *Threshold of 5:* safer, but with eight groups almost every creator would see only "at least one". Rejected for the pilot; revisit for a larger cohort.
- *Counting `try_started` workspaces:* larger numbers sooner, but "started a plan" is not "tried it" (R-86) and would reward links nobody went on. Rejected.
- *Differential privacy noise:* sound in theory, but noisy counts of one to eight would confuse creators and add nothing over thresholds plus weekly batching at this scale. Rejected.

**Consequences.** Creators in the pilot will mostly see "at least one group"; the number appears only when a guide genuinely spreads. KPI views need complementary suppression logic, tested with fixtures.

**Verification.** R-85 test (no identity in any activity response or stream); R-86 criterion (below threshold no count); fixtures for N = 0, 1, 2, 3 and a drop from 3 to 2; a KPI breakdown fixture where subtraction would otherwise reveal a suppressed cell.

**Rollback.** The threshold and refresh cadence are configuration in `metrics`; raising them is safe at any time, lowering them needs a SECURITY.md review.
