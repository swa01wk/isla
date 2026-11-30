# ADR-014: A thin, provider-neutral harness with step-boundary checkpoints and no delegation in the pilot

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a) · Agent decision 2: harness interface and checkpoint semantics

**Context.** PROCESS.md (*Agent harness*): the harness is a bounded execution engine called with a `TaskContract`; it owns no workflow, authorisation or release state; frameworks sit behind one provider-neutral interface and are adopted only after the conformance tests pass. The PRD suggests LangGraph or an explicit state machine with checkpoints, wait-for-approval, retries, timeouts and bounded specialist calls. The pilot's agent tasks are short and single-purpose (AGENT_ARCHITECTURE.md, *Journeys → agents*): none needs a long multi-agent graph. Every run is bounded (NFR-17); a crash never repeats an effect (golden rule 7).

**Decision.**
- **Interface** (Python protocol, one implementation in the pilot):

| Method | Guarantee in Isla |
|---|---|
| `start(contract, envelope)` | Creates attempt 1 under the job's fencing token; returns run and attempt IDs and an event iterator; makes no domain transition |
| `resume(checkpoint, signal)` | Starts a new fenced attempt from the last checkpoint; tool calls already recorded with a result are not repeated |
| `interrupt(run, reason)` | Writes a checkpoint and moves the run to `waiting` or `stopped` with the reason |
| `cancel(run, command)` | Records `cancelling`, fences the attempt (its token stops validating), stops new tool calls, records what was in flight |
| `inspect(run)` | Status, step, budget used, artifacts and evidence references for an authorised requester; secrets and private values redacted |
| `subscribe(run, cursor)` | Ordered `ExecutionEvent`s after the cursor |

- **Implementation:** a thin custom loop: assemble envelope → model call (structured output against the skill's schema) → tool calls through the gateway → repeat within limits → emit `AgentResult`. Model access goes through a `ModelPort` (Bedrock adapter and a deterministic fake for tests); tools through the `ToolPort` (gateway).
- **Checkpoints** after each completed model turn and each completed tool batch, stored redacted in `agent.checkpoint` with the step number. Pilot agents have **no external write effects**; candidate writes are idempotent by `(run, output_key)`, so a resumed attempt can safely re-run its last incomplete step.
- **No delegation in the pilot.** The PRD's "specialists" (Itinerary Architect, Budget Buddy, Travel Scout) are skills and deterministic tools inside one bounded run, not separate agents. Sub-agents need a new ADR with attenuated assignments and explicit joins.
- **No framework in the pilot.** LangGraph, the Claude Agent SDK or the OpenAI Agents SDK may be adopted later behind the same interface once C01–C14 pass with them.

**Alternatives.**
- *LangGraph:* durable graphs and interrupts, but its checkpoints and state would become product state unless carefully wrapped, and our runs are short. Deferred.
- *Claude Agent SDK or OpenAI Agents SDK:* bring their own tool loops and session memory; we need our gateway order and no shared memory. Deferred.

**Consequences.** Small, fully understood code; we write our own loop limits and fake model; adopting a framework later is an adapter, not a rewrite.

**Verification.** M0: the harness runs a fake task with a fake model and fake tools, emits events to the run stream, and passes C01–C04. C11: a run that exhausts its budget mid-loop stops with a safe incomplete state.

**Rollback.** Replace the implementation behind the interface.
