# ADR-020: Substitutes are found and validated in code over the catalogue; the model chooses among safe candidates and explains

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a; Q-35)

**Context.** Q-35 asked whether substitutes should be found in code with the model only interpreting and explaining; A-35 accepted yes. Smallest change first, preserving locked stops and unaffected items, fewer changed items ranking first (R-31); at most two feasible options (R-32); feasibility validated in code (R-34); unknowns visible (R-35); no feasible option leaves the plan open (R-36); places grounded with stable IDs (R-39). The agent step AS-01 contributes judgment on preserving the outing's character and on explaining trade-offs in plain words. NFR-14: provider outage degrades to manual choices. NFR-19: zero options shown as feasible that fail validation.

**Decision.**
1. **Candidate search (code, `planning`):** for the flagged item, generate change types in order: time change of that item, substitution of that item, removal of that item. Substitutes come from the catalogue: same or related category and character tags, within a walking or short-drive radius of the neighbouring stops, open across the needed window (or unknown hours, which makes the option provisional), price band compatible with every hard limit (checked through the fit functions, never exposing values), and accessibility needs met or unknown.
2. **Validation (code):** each candidate plan goes through the feasibility validator (opening windows, visit duration, route time against the available window, overlaps, buffers, locks, hard limits, cost basis) and the budget calculator. Result: feasible, provisional or blocked with reasons.
3. **Ranking (code):** fewer changed items first, then smaller route-time increase, then smaller cost change, then character similarity score from tags. The top *N* (default 6) feasible or provisional candidates go to the model.
4. **Judgment (model, `companion.propose_change`):** chooses at most two candidates from the supplied IDs, considering the outing's character, and writes plain-language trade-offs and unknowns. The output schema accepts only candidate IDs from the envelope; it cannot add a venue, change a time or mark feasibility.
5. **Acceptance (code):** re-validates the chosen candidates against current state and checks the explanation for claims that contradict the computed facts (cost and minutes are inserted from computed values by template, not written by the model).
6. **No candidates:** if nothing is feasible or provisional, no model call is made; the proposal is `blocked` with the reasons, and the member who set the limit is offered to revise it (R-36).
7. **Model unavailable:** the top two by deterministic rank are presented with templated explanations, labelled as such.

**Alternatives.**
- *Model proposes substitutes from its own knowledge, validator filters:* invents venues, wastes budget on infeasible options, and needs private limits in the prompt. Rejected.
- *Fully deterministic, no model:* safe, but loses the character-preserving judgment and plain-language trade-offs that AS-01 is for. Kept only as the degraded mode.

**Consequences.** Proposal quality depends on catalogue richness and tags (operator curation, ADR-007); the model's contribution is measurable in evals by comparing its picks with the deterministic rank.

**Verification.** R-31–R-36 acceptance criteria; NFR-19 eval (0 infeasible options shown as feasible); a schema test that rejects a model output naming an ID outside the candidate set.

**Rollback.** Configuration switch to deterministic-only mode per task (kill switch, ADR-021).
