# ADR-017: Fresh, version-stamped context per inference; no shared agent memory; private values never reach a model except the owner's own note

Status: Accepted; **superseded in part by [ADR-037](ADR-037-companion-memory-map.md)** (long-term memory, for the personal and group memory stores only); amended 2026-12-02 by CR-01 (conversation context)    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 6: context freshness, retrieval permissions and memory writes

**Context.** A private condition is visible only to the member who set it; the planning service reads it with only the access needed to evaluate fit (R-29). Private conditions never appear in group views, other members' API responses, analytics, logs or external provider queries (NFR-08). A note used for planning is turned into a structured value the guest confirms (R-28, Q-07). A member who leaves has their constraints removed from future proposals (R-24); nothing carries over to a new workspace (R-78). PROCESS.md: fresh envelope per inference; facts versus summaries; memory has rules before any is shared; stale results are rejected or revalidated.

**Decision.**
- **Context assembler.** Each inference gets a fresh `ContextEnvelope` built from authoritative state through the gateway. It records the versions it read: workspace `row_version` and head revision, constraint version, the condition-set digest, catalogue snapshot version, and (for research) snapshot ID.
- **Freshness check at acceptance.** The acceptance step re-reads those versions. If any changed in a way that affects the result (a member left, a condition changed, the head revision moved), the result is rejected as `stale_input` and the proposal is regenerated or marked stale (C09).
- **Private conditions stay in code.** The Companion's model never receives a private value or the identity of who set a condition. Candidate search filters candidates against hard limits in code, and the fit evaluator labels fit per member, both through `private` schema functions (ADR-003). The envelope carries only what the group may know: "the café has an outstanding condition" and the public estimates.
- **Exception: interpreting a member's own note.** The `companion.interpret_condition_note` task runs only on that member's request, in that member's scope. Its input is that member's note; its output is a proposed structured value shown only to that member, who must confirm it (R-28). Its data class is `private`: the run, artifacts and trace are readable only by that member and redacted elsewhere. It goes to the model provider under ADR-025 (no training; retention controls and India data residency required before any participant data). **Confirmed 2026-12-01:** this is what the accepted answer to Q-07 asks for ("the Companion turns it into a structured value the guest confirms"), with Q-33's approved provider. If the model is unavailable or the member prefers not to use it, they enter the value manually.
- **No shared or long-term agent memory.** Runs do not read other runs' context. Reusable preferences (R-30) are user data in `core`, read only when the user carries them into a workspace.
- **Retrieval** is SQL over the catalogue and the research snapshot; there is no vector index in the pilot. Research runs read only pseudonymised snapshot views (ADR-010).
- **Summaries never replace facts.** Requirements, approvals, conditions, blockers and tool constraints are always re-read from their tables, never from an earlier summary.

**Alternatives.**
- *Send private limits to the model so it can reason about fit:* simpler prompts, but private values would leave our database for every proposal. Rejected; fit is arithmetic and belongs in code.
- *Vector retrieval over guides and notes:* not needed for a curated catalogue of one neighbourhood.

**Consequences.** Proposal quality depends on deterministic candidate search and the model's judgment over already-safe candidates ([ADR-020](ADR-020-substitutes-found-in-code.md)).

**Verification.** NFR-08 scan includes all model inputs recorded in redacted traces for group tasks; C07 (cross-scope lookup rejected and audited); C09 (edit during inference → stale result rejected).

**Rollback.** n/a; loosening any rule here needs a SECURITY.md review and a new ADR.

**Amendment, 2026-12-02 (CR-01, applied with [ADR-036](ADR-036-messaging-on-our-stack.md) and [ADR-037](ADR-037-companion-memory-map.md)).**
- **Conversation context per thread.** A Companion run reads only its own conversation: the bounded recent group messages for a group mention (Q-40), or the member's own private chat. There is no cross-thread memory: a group run never reads any private chat, a private run never reads another member's private chat, and no run reads another run's context.
- **The member's-own exception is widened, in the same scope.** Besides a member's own note, these may go to the model, in that member's own runs only (`companion.reply_private`, `companion.extract_stops` for a solo plan, `companion.suggest_memory`), as data class C3 under ADR-025's controls: the member's own private chat, their own confirmed conditions in this plan, and their own personal memory carried into this plan. Each such run, its artifacts and trace are readable only by that member and redacted elsewhere, as for note interpretation.
- **Group-scope runs are unchanged:** `companion.propose_change` and `companion.reply_group` never receive a private value, a private chat, personal memory, or who set a condition. Personal comfort ranges and needs reach planning only through `private` functions that return labels for their owner (ADR-037).
- **"No shared or long-term agent memory" is superseded for two stores only:** confirmed personal and group memory entries (ADR-037). They are user data that people confirmed, read fresh at each inference within scope, and recorded in `read_versions` for the freshness check. Agents still keep no memory of their own.
- The *Send private limits to the model* alternative above stays rejected for group runs.
- Verification adds: envelopes of group runs recorded in a test run contain no private value, private message or personal entry (NFR-08); a private run for member A contains nothing of member B's (C07).
