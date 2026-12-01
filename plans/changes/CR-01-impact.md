# CR-01 impact analysis: chat space and Companion conversation

2026-12-02 · Tech lead · Status: **approved by the product owner 2026-12-02 02:50; applied to the Stage 1–2 docs and contracts in PR #9, approved 2026-12-02 03:34** (scope incl. memory map, +8–12 engineer-weeks, Q-46 build on our stack, A-38–A-51) (PROCESS.md, *Change control* step 3). No baselined doc (REQUIREMENTS, ARCHITECTURE, AGENT_ARCHITECTURE, UI_DESIGN) changes until it is approved. Source: [CR-01](../../docs/sources/CR-01-chat-and-companion.md).

## Summary

The pilot gains four things:
1. **A group chat in every plan** for the host and all guests.
2. **A private Companion chat** for each person.
3. **Solo planning** of a local outing with the Companion.
4. **A Companion memory map** (addendum 1): what Isla knows about a person and about a group, stated or confirmed by them, so the Companion understands them better from one plan to the next.

WhatsApp keeps one job: carrying the invite link.

The goal is retention: the group's planning conversation and the Companion live in Isla, not only the decision points. The PRD already describes most of this for its Trip Workspace (see *What the PRD already says*), so the change brings PRD content forward into the pilot rather than inventing a new product.

| Area | Impact |
|---|---|
| Requirements | 12 changed (X-02, X-09, X-13, NFR-08, NFR-12, R-30, R-44, R-78, R-83, R-84, R-87, US-03), 19 new (proposed R-137–R-155), 2 new NFRs, 4 new agent steps, 1 new journey, 7 new stories, 1 diagnostic KPI, 1 new moat hypothesis |
| Screens | 5 new (S-48–S-52, each mobile and desktop), 12 revised; J-02, J-03, J-05 and J-09 approval waits for the revision |
| ADRs | 10 amended, 2 new (ADR-036 messaging, ADR-037 memory map, which supersedes ADR-017's "no long-term agent memory"), 1 decision for the product owner (build on our stack or use a chat vendor) |
| Contracts | OpenAPI, AG-UI events and components, domain and analytics events, DB schema, agent tools |
| Specs, tests, dates | None exist yet (Stage 3 not started), so no rework; Stage 3 plans the larger scope |
| Effort | About +8 to +12 engineer-weeks to the pilot build (memory map +2–3); about 2–3 days to update Stage 1–2 docs and screens (estimate, before Stage 3 sizing) |

## What the PRD already says

| PRD section | Says | Baseline today |
|---|---|---|
| *Screens…*, Trip Workspace on mobile | Tabs "Plan, Map, **Chat**, Group and More" | Chat tab left out of the pilot (UI_DESIGN.md, *Navigation model*) |
| *Screens…*, Trip Workspace on desktop | "Companion conversation sits alongside a dynamic itinerary, map…"; "Chat and direct edits reference the same…" | Companion only in panels (ADR-008) |
| PRD·T11 | "Accept chat instructions, direct manipulation and a keyboard equivalent" | Direct manipulation and keyboard only (R-59) |
| *Canonical travel entities*, Collaboration and conversation | Conversation, Message, Attachment; "scope conversation retrieval to its authorized context" | Not modelled |
| *Service architecture*, Conversation and orchestration | "Stream messages and typed components" | Typed components only; `TEXT_MESSAGE_*` reserved, `MESSAGES_SNAPSHOT` not emitted |
| *MVP decision*; PRD·P03 | The organizer shares in WhatsApp; "the existing chat can remain the distribution channel" | X-09: the group's chat stays the channel |

So the CR changes a pilot-scope decision. The new requirements below trace to these PRD sections and to CR-01.

## Scope

**In:**
- One group chat per plan: the host and every current member.
- One private Companion chat per member per plan.
- The Companion answers in the group chat when @mentioned.
- Solo planning: one person and the Companion build a local outing, and can invite people later.
- In-product unread indicators.
- Reporting and moderating messages.
- Retention and erasure of messages.
- Usage caps on Companion replies.

**Out, unless decided otherwise (see the open questions):**
- 1:1 messages between the host and one guest (Q-38).
- Photos, files and voice (Q-39; X-07 already excludes voice).
- WhatsApp integration: X-09 stays for integrations.
- Reading anyone's external chats (X-13 stays).
- Travel planning (X-01).

## Requirements

### Changed

| ID | Today | Proposed |
|---|---|---|
| X-09 | WhatsApp, calendar and contact integrations are out; "the group's chat stays the distribution channel" | Integrations stay out. WhatsApp and other chats carry the invite link; **the plan's conversation happens in Isla** (CR-01) |
| X-13, NFR-12 | No "reading chats" | No reading of **external** chats (WhatsApp etc.). In-app messages are read only by the plan's members, by the Companion when addressed (R-142, R-143) and by an operator for a reported message (R-146); never for scoring, research or training (R-148) |
| NFR-08 | Private conditions never appear in group views, other members' API responses, analytics, logs or provider queries | Adds: **the group chat**, Companion replies in the group chat, and message notifications |
| R-44 | Typed Companion output and bound actions | Adds: Companion text replies are information only; every action stays a typed card with a bound, confirmed action, including in chat |
| R-83, R-84 | In-product first; external only with opt-in; hygiene | Adds: chat unread counts in product; at most one opt-in email digest of unread messages a day, never during quiet hours (Q-42) |
| US-03 | "settle the one blocking stop in our chat" | "…in the plan's chat or our own group chat" |

Journeys J-02, J-03 and J-05 gain optional chat steps:
- **J-02:** discuss in the group chat; ask the Companion privately; @mention the Companion to start a proposal.
- **J-03:** coordinate on the day in the plan's chat.
- **J-05:** describe the idea to the Companion in conversation.

KPI-05 keeps its definition. Its note changes: the Isla arm now includes in-app chat, and the comparison is still Isla against the group's ordinary chat.

### New (proposed IDs; assigned on approval)

| ID | Requirement | Priority | Acceptance (short) | Trace |
|---|---|---|---|---|
| R-137 | **Group chat per plan.** Each plan has one conversation for its current members. Messages appear in order with author and time. A member can edit or delete their own message (shown as edited or deleted) | Must | Given 3 members, when one posts, then the others see it with author and time | CR-01; *Screens…* (Chat tab); *Collaboration and conversation* |
| R-138 | **Chat access follows membership.** Only current members read or post. A removed or leaving member loses access at once, including on open screens. A revoked invite grants no chat access | Must | Given a removed member's open chat, when they post, then the server rejects it | CR-01; NFR-05, NFR-06 |
| R-139 | **Plan events in the chat.** Joins, proposals, agreed revisions and closing appear as system messages linking to the plan. Private conditions never appear | Must | Given revision 2 is agreed, then the chat shows "Agreed: revision 2" with a link | CR-01; R-29 |
| R-140 | **Private Companion chat.** Each member has a private conversation with the Companion in each plan, visible only to that member. The member can ask about the plan and state limits in their own words; a limit becomes a private condition only after the member confirms it (R-28) | Must | Given a guest types "under 400 for coffee", when the Companion suggests a ₹400 limit, then nothing is saved until the guest confirms | CR-01; R-28, R-29 |
| R-141 | **Private stays private.** Nothing from a private Companion chat reaches the group chat, other members, notifications, analytics or provider queries, except a confirmed condition, which is shown to the group only as "a condition on this stop" (R-46) | Must | Given a seeded ₹620 ceiling stated in a private chat, then no group surface, API response for another member, log or analytics event contains it | CR-01; NFR-08 |
| R-142 | **Companion in the group chat.** When @mentioned, the Companion replies in the group chat. It can explain the plan, answer questions and start a proposal (AS-01), whose result appears as a proposal card. It never reveals or hints at anyone's private condition, never commits a revision, and never answers for a member | Must | Given "@Isla can we do something cheaper than Roastery Lane?", then the reply links a proposal card and the plan is unchanged until the agreement rule is met | CR-01; *Screens…* (Companion conversation); R-44, R-48, R-49 |
| R-143 | **What the Companion reads.** In the group chat it reads the plan and the recent messages since its last reply (bound set by Q-40), only when mentioned. It never reads another member's private chat | Must | Given a mention, then the context envelope holds only the plan and the bounded recent group messages | CR-01; *Collaboration and conversation* ("scope conversation retrieval"); ADR-017 |
| R-144 | **Solo planning.** A signed-in person can start a plan alone by describing it to the Companion. The Companion drafts stops from the conversation (as AS-03); the person confirms them; the plan is theirs and can be shared later with an invite | Must | Given a solo conversation, when the person confirms the draft stops, then a plan they own exists with revision 1 and no members | CR-01; R-42, R-77 |
| R-145 | **Unread and notifications.** Unread counts show on the plan and in the inbox (S-30). External notification of chat is opt-in only, a digest at most once a day outside quiet hours. Mentions of a member are flagged in product | Should | Given 12 unread messages and email opt-in, then at most one digest is sent that day | CR-01; R-83, R-84 |
| R-146 | **Report a message.** Any member can report a message. The operator sees the reported message, its author and time, and nothing else from the chat. Messages exposing personal details are hidden pending triage | Must | Given a reported message, when the operator opens the case, then no other message of that chat is visible | CR-01; R-79–R-81 |
| R-147 | **Message retention and erasure.** Messages are kept while the plan is open and for a fixed period after it closes (Q-41), then deleted. Account erasure removes a person's messages, shown as "Message removed" | Must | Given erasure of a member, then their messages are replaced by "Message removed" in every view | CR-01; NFR-28; ADR-021 |
| R-148 | **Messages are not research data.** Message content never enters the research pipeline, analytics, model training or reviewer views. Only content-free counts (messages per plan, mentions, private-chat use) are measured | Must | Given the consent filter and analytics, then no event or snapshot holds message text | CR-01; NFR-12; ADR-010, ADR-011 |
| R-149 | **Conversation usage caps.** Companion replies count against usage and cost caps per plan and per person per day (Q-43). At the cap the Companion says so, and human chat continues | Must | Given the cap is reached, then the Companion stops with a message and members can still post | CR-01; R-120–R-122; NFR-17 |

### New NFRs (proposed)

| ID | Requirement | Acceptance |
|---|---|---|
| NFR-31 | **Chat delivery.** A message reaches the other online members within 2 s at p95 on the A-16 profile; a lost connection shows "Reconnecting…" and catches up in order with no duplicates | Given two members online, then delivery p95 ≤ 2 s; after a reconnect, no message is lost or doubled |
| NFR-32 | **Chat without the model.** When the model or the Companion is unavailable or switched off, the group chat and private notes still work; the Companion shows "Isla can't reply right now" | Given the model provider is down, then members can still post and read |

NFR-18 already covers injection. Messages are now an extra untrusted input to it.

## Journeys, stories and agent steps

**J-11 (new): Solo planner builds a local outing with the Companion.**
- **Who:** P-03, planning alone (Q-44).
- **Trigger:** **Plan an outing** from Explore or My plans.
- **Steps:** describe the idea in the Companion chat → draft stops (AS-11) → confirm → plan revision 1 → optionally invite people, which turns it into a group plan (J-02).
- **Outcome:** a plan the person owns.

| ID | Persona | Story | Journey |
|---|---|---|---|
| US-21 | P-03, P-04 | As a member, I want to talk about the plan with everyone in one place next to the stops, so we don't lose decisions in a long group chat | J-02, J-03 |
| US-22 | P-04 | As a guest, I want to ask the Companion privately and say my limit in my own words, without the group seeing it | J-02 |
| US-23 | P-03 | As an organizer, I want to @mention the Companion in the group chat to get options everyone can see | J-02 |
| US-24 | P-03 | As someone planning alone, I want to build an outing by talking it through with the Companion | J-11 |
| US-25 | P-04, P-09 | As a member, I want to report a message that exposes or abuses me, so it is hidden quickly | J-09 |

| ID | Step | Agent | Level | Allowed | Excluded |
|---|---|---|---|---|---|
| AS-09 | J-02: private Companion chat | Isla Companion | L3 | Read the plan, the venue catalogue and this member's own private conditions; suggest a condition for the member to confirm; start AS-01 for this member | Posting to the group; reading other members' conditions or private chats; saving anything unconfirmed |
| AS-10 | J-02, J-03: Companion @mentioned in the group chat | Isla Companion | L3 | Read the plan and the bounded recent group messages; reply in the group; start AS-01 or AS-02 | Any private condition (only "a condition on this stop"); commits; answering for a member |
| AS-11 | J-11: solo planning conversation | Isla Companion (Concierge + Scout, pilot links only) | L3 | Draft stops from the conversation into the person's new plan | Same exclusions as AS-03 |

Verifiers stay as today: the deterministic validator for proposals, and the member for their own confirmations. New eval cases:
- Leaking a private condition into the group (release-blocking, KPI-11).
- Injection through a message (NFR-18).
- Answering for a member (R-49).

## KPIs and moats

- **KPI-15 (new, diagnostic, no target).** Conversation engagement:
  - share of active plans where at least 2 human members post;
  - Companion conversations per active plan;
  - share of proposals started from chat;
  - private Companion chat use.

  It is measured from content-free events only (R-148).
- **D-01 and D-02 are unchanged.** Chat is a means to them. Retention is still judged by KPI-06, KPI-07 and KPI-08, not by message volume.
- **Study:** both arms still run, and the control arm keeps its ordinary chat. Organizer-minute questions (R-93) should say whether time spent in Isla's chat counts. Proposed: it counts (Q-45).

## Screens

**New**, drawn for mobile and desktop:

| ID | Screen | Notes |
|---|---|---|
| S-48 | Group chat | Mobile: the *Chat* tab (Plan, Map, Chat, Group, More, as the PRD lists). Desktop: a panel beside the plan. Plan cards inline; @Isla; report a message |
| S-49 | Companion private chat | "Only you see this" frame; run panel; suggested condition to confirm; proposal cards |
| S-50 | Plan an outing (solo start) | Conversation that drafts stops, then confirm (reuses S-29 for checking) |
| S-51 | Report a message | Reasons and confirmation; extends S-04's pattern |

**Revised:**
- **S-10 Plan:** a Chat tab, unread count, and the desktop chat panel.
- **S-15 I'd go if…:** a link to say it to the Companion privately instead.
- **S-16 Proposal:** can start from a chat mention; the source is shown.
- **S-18 Group:** a mention action.
- **S-22 Day view:** the chat is reachable on the day; offline means read-only cached messages.
- **S-28 Plan the next one:** conversation entry.
- **S-30 Inbox:** chat unread and mentions.
- **S-31 Privacy:** chat retention and what the Companion reads.
- **S-32 Notifications:** a chat digest option.
- **S-33 My plans:** **Plan an outing** and unread badges.
- **S-34 Moderation:** reported messages.
- **S-35 Controls:** kill switches for chat and for Companion replies.

**Approvals:** J-01, J-04, J-10 and J-08 are unaffected and can be approved now. J-02, J-03, J-05 and J-09 wait for the revised screens.

## Companion memory map (addendum 1)

**What it is.** Two small, readable stores the Companion uses as context:
- **Personal memory**, private to one person, across all their plans. Examples: vegetarian; prefers quiet places; avoids long walks after noon; comfortable spending up to about ₹600 on an afternoon.
- **Group memory**, visible to every member of a group, across the group's plans. Examples: usually Sunday mornings; Indiranagar or Ulsoor; five of us; liked Kaapi Katte; Roastery Lane was too expensive for the group.

People see and edit it on S-52 *What Isla remembers*. When the Companion uses an entry it says so: "Because the group usually meets on Sunday mornings…".

**Why it fits the product.** The Companion's proposals get better with each plan, and a group's history is something a fresh WhatsApp thread does not have. That is a retention and moat argument (D-06 below).

**What makes it safe.** These are the rules the requirements encode:
- **Stated or confirmed only.** The Companion may suggest an entry, but nothing is saved until the person (personal) or the entry's author (group) confirms it. It never infers facts, never scores people, and never stores sensitive categories (A-48).
- **Private stays private.** A private condition (R-29) never becomes group memory. A personal comfort range is used only inside that person's own private chat and fit checks, never shown to the group or sent to providers as a value (NFR-08).
- **Visible, editable, erasable.** Every entry shows who added it, when, and where it came from (chat, outcome, preference form). Each can be edited or deleted, and memory can be paused.
- **Separate consent.** Memory is off until the person gives its own optional consent (A-49). Declining keeps every planning feature (as R-88 does for research).
- **Not research, not training.** Memory content is excluded from research, analytics content and model training (R-148).

### Requirements

**Changed:**

| ID | Today | Proposed |
|---|---|---|
| R-30 | Reusable preferences kept separate from workspace values | Becomes the personal memory (R-150), with the same rule: the person chooses what carries into a plan |
| R-78 | Nothing carries over to a new plan except an attribution reference | Unchanged for **Plan the next one** (a new group). A new plan *for the same group* carries the group and its memory (Q-47); private limits, votes and research consent still never carry over |
| X-02 | Browsable group history and personalised recommendations are out | Narrowed: a group's memory and its list of plans are in; feeds, follows, collections and recommendations outside a plan stay out |
| R-87 | Separate consents | Adds a separate, optional consent for memory |

**New (proposed):**

| ID | Requirement | Priority | Acceptance (short) | Trace |
|---|---|---|---|---|
| R-150 | **Personal memory.** Each person has a private memory of stated or confirmed preferences, needs and comfort ranges, used by the Companion in that person's private chat, in their fit checks and in proposals as private constraints | Must | Given Meera saved "vegetarian", when she starts a new plan, then her private chat and proposals respect it without her repeating it | CR-01; R-30; PRD·T02 (Reusable profile) |
| R-151 | **Groups and group memory.** A group spans its plans. Any member can add an entry to group memory; it is visible to all members and labelled with author, date and source. Only the author or the owner can edit or remove it | Must | Given the group's third plan, then the Companion's first proposal reflects "usually Sunday mornings" and says so | CR-01 (addendum 1) |
| R-152 | **Confirm before remembering.** The Companion can suggest an entry ("Remember that you prefer quiet places?"); it is saved only on an explicit yes. Outcomes can suggest group entries ("The group liked Kaapi Katte"), also only on confirmation | Must | Given the Companion suggests an entry, when the person ignores it, then nothing is stored | CR-01; NFR-12 |
| R-153 | **What Isla remembers.** A screen (S-52) shows personal and group memory with source and date, and lets the person edit, delete, pause or export it | Must | Given any entry, then it can be deleted in two taps and disappears from the next Companion context | CR-01; NFR-28 |
| R-154 | **Memory in context.** Memory enters the Companion's context as data with source and date, only within its scope: personal memory only in that person's private context, group memory only in that group's plans. Replies name the entry they relied on | Must | Given a group-chat mention, then the context holds group memory and no member's personal memory | CR-01; ADR-017 |
| R-155 | **Memory boundaries.** No inferred or sensitive entries, no scoring, no cross-group sharing, no use for research or training; retention per A-51; erasure removes entries everywhere | Must | Given a message saying "I'm fasting this week", then no entry is created unless the person confirms one, and health-related entries are refused | CR-01; NFR-12; NFR-28 |

**Also new:**
- **AS-12, memory suggestions.** The Companion proposes entries from chat and outcomes. Level L2: a suggestion only, and the person confirms. Excluded: saving anything unconfirmed, sensitive categories, reading other groups.
- **US-26 (P-04).** As a member, I want Isla to remember what I told it, so I don't repeat myself, and to see and delete what it knows.
- **US-27 (P-03).** As an organizer, I want Isla to know what our group usually likes, so the first proposal is already close.
- **D-06 (new moat hypothesis).** Group memory makes Isla better for a returning group than a fresh chat. Proof checkpoint: in groups' second and later plans, proposals are accepted with fewer rounds than in first plans, and repeat groups keep their memory on. No threshold yet, so it is tracked only.
- **KPI-15 additions:** share of people and groups with memory on; entries used per proposal; deletion and pause rates.

### Design and architecture

- **Screens.**
  - New: **S-52 What Isla remembers**, with *You* and *This group* tabs.
  - Memory chips ("Used: Sunday mornings") on S-16 options and on Companion replies in S-48 and S-49.
  - A save prompt in S-49.
  - The memory consent on S-31.
  - "Start a plan for this group" on S-33.
- **ADR-037 (new), memory map.** Memory entries in `core` (personal) and `core` group-scoped tables, each with author, source, timestamps and consent reference. They are read only by the context builder within scope and never written by a model without a confirmed command. This supersedes ADR-017's "no shared or long-term agent memory" for these two stores only. Runs still never read other runs' context.
- **Also amended:**
  - ADR-010: memory excluded from the consent filter.
  - ADR-021: retention per A-51.
  - SECURITY.md: threats are a sensitive fact saved by mistake, a group entry exposing a member, and injection through a memory entry.
  - PRIVACY_NOTICE.md: memory purpose, consent and erasure.
  - Contracts: memory endpoints, a context-envelope section, and a `memory_entry` table.
- **Effort:** +2–3 engineer-weeks, mostly the confirm-before-save flows, scoping tests and the memory evals (leak, sensitive-category refusal, stale entry).

## Architecture, ADRs and contracts

| Item | Change |
|---|---|
| **ADR-036 (new) Messaging on the existing stack** | Messages stored in PostgreSQL (`core` schema), fanned out over the existing SSE streams (ADR-008), outbox for system messages (ADR-001); no broker or chat vendor. **Needs the product owner's choice: build in, or a hosted chat vendor (Q-46).** |
| ADR-008 SSE, AG-UI, approval binding | Enable `TEXT_MESSAGE_*` for Companion replies and `MESSAGES_SNAPSHOT` for chat history; approvals stay bound to cards |
| ADR-009 Notifications | Chat digest email, opt-in, at most daily |
| ADR-010 Research separation | Message content excluded from the consent filter entirely (R-148) |
| ADR-011 Analytics | Content-free chat events for KPI-15 |
| ADR-016 Tool gateway | Scoped `read_group_messages` (bounded, mention-only) and `read_own_private_chat` tools |
| ADR-017 Context and memory | Conversation context per thread; no cross-thread memory; private-chat memory scoped to the member and plan |
| ADR-018, ADR-022 Budgets | Per-reply budget; caps per plan and per person per day (Q-43) |
| ADR-021 Retention | Message retention and erasure schedule (Q-41) |
| ADR-033 Web client | Chat views, virtualised message list, reconnect and catch-up |
| ARCHITECTURE.md | Context diagram: WhatsApp still carries links; new messaging module |
| AGENT_ARCHITECTURE.md | Conversation sessions; AS-09 to AS-11; eval cases above |
| SECURITY.md | Threats: abuse in chat, injection through messages, a removed member's stale screen, operator over-reach on reports |
| PRIVACY_NOTICE.md | Chat data, who reads it, retention, erasure |
| OBSERVABILITY.md | Delivery latency (NFR-31); KPI-15 |
| Contracts | `openapi.yaml` (conversations, messages, read state, reports); `agui` events and components (chat cards); `events` (domain `message_posted`, analytics content-free); `db/schema.sql` (conversation, message, read_state, message_report); `agent-tools` (the two read tools) |

## Specs, tests and dates

No specs, test plans or milestone dates exist yet (Stage 3 has not started), so nothing is reworked. Stage 3 sizes the larger scope.

**Rough build estimate, for planning only:**

| Work | Engineer-weeks |
|---|---|
| Messaging: store, delivery, read state, edit and delete, report, retention | 2–3 |
| Private and group Companion conversation: harness, context scoping, caps, evals including leak and injection | 3–4 |
| Solo planning | 1 |
| Screens and web client for chat | 1 |
| **Total** | **6–9** |

## Decisions and open questions

Decided by the product owner on 2026-12-02 02:46 (become Q-38–Q-45, resolved, with these values):

| ID | Question | Decision |
|---|---|---|
| Q-38 | 1:1 messages between the host and one guest? | No: group chat only |
| Q-39 | Message types? | Text, emoji, links and Isla's plan cards; no photos, files or voice |
| Q-40 | How much of the group chat does the Companion read when mentioned? | Messages since its last reply, at most the last 30, only when mentioned |
| Q-41 | How long are messages kept? | While the plan is open and 90 days after it closes; erasure at any time |
| Q-42 | Chat notifications outside the app? | In-product by default; opt-in daily email digest outside quiet hours |
| Q-43 | Companion reply caps? | 30 per plan per day, 15 per person per day, within ADR-022's ₹50 per owner |
| Q-44 | Solo planner persona? | P-03 planning alone; no new persona |
| Q-45 | Does time in Isla's chat count as organizer time in the study? | Yes, same wording in both arms |

Still open:

| ID | Question | Proposed assumption |
|---|---|---|
| Q-46 | Build chat on our stack, or use a hosted chat vendor? | A-46: build on PostgreSQL and SSE (ADR-036): data stays in our store and region (DPDP), no new vendor, smaller pilot cost; revisit if scale needs it |
| Q-47 | Does a group persist across plans, so group memory has somewhere to live? | A-47: yes. A **group** is the set of people who planned together. Any member can start a new plan *for this group*; anyone can leave it. Plan the next one still lets a former guest start a new group instead (R-77) |
| Q-48 | What may go into memory? | A-48: only facts a person stated or confirmed. The Companion may *suggest* an entry; nothing is stored until confirmed. Never inferred, never sensitive categories (health, religion, caste, politics, sexuality); a money comfort range only in personal memory |
| Q-49 | Consent for memory? | A-49: a separate, optional consent (R-87), asked the first time an entry would be saved; off until given; can be paused or withdrawn at any time |
| Q-50 | What happens to a leaver's entries in group memory? | A-50: removed when they leave the group; their personal memory is never in group memory |
| Q-51 | How long is memory kept? | A-51: until deleted, or 12 months without use (personal) or without group activity (group), then deleted |

## What the product owner approves

Decided: the defaults A-38 to A-45 (2026-12-02 02:46).

Still needed:
1. The scope above, including the memory map: in and out.
2. The estimate: +8 to +12 engineer-weeks, to be firmed up in Stage 3.
3. Q-46: build chat on our stack (recommended) or use a vendor.
4. Q-47 to Q-51: memory assumptions A-47 to A-51, or changes to them.

**After approval:**
- Update REQUIREMENTS, QUESTIONS, ARCHITECTURE, AGENT_ARCHITECTURE, SECURITY, PRIVACY_NOTICE and UI_DESIGN.
- Write ADR-036 and ADR-037 and amend the ten ADRs listed.
- Update the contracts.
- Draw S-48 to S-52 and the revised screens, then return J-02, J-03, J-05 and J-09 to client review.

## Implementation tracking

CR-01 is tracked in [STATUS.md](../STATUS.md#change-requests) until every item is done. After approval, Stage 3 turns each line below into specs (F-23 Chat, F-24 Companion conversation, F-25 Memory map) with their own S-xx, R-xx and tests.

| Item | State |
|---|---|
| Request recorded (CR-01, addendum 1) | Done |
| Impact analysis | Done |
| Defaults A-38–A-45 | Decided |
| Scope, estimate, Q-46, A-47–A-51 | Approved 2026-12-02 02:50 |
| Stage 1–2 docs, ADR-036, ADR-037, contracts | **Done and approved 2026-12-02 (PR #9):** REQUIREMENTS v1.1, QUESTIONS (Q-38–Q-51), ARCHITECTURE, AGENT_ARCHITECTURE, SECURITY (TH-40–TH-49), OBSERVABILITY, PRIVACY_NOTICE, UI_DESIGN (S-48–S-52, J-11); ADR-036, ADR-037, ten ADRs amended; contracts 0.2.0. All checks pass ([STATUS.md](../STATUS.md#g2-check-cr-01-doc-update-2026-12-02-pr-9)). Two deviations from this analysis, recorded in ADR-036 and ADR-037: the private chat and personal memory live in the `private` schema, not `core` |
| Screens S-48–S-52 and revisions; client review | **Drawn 2026-12-02 (branch `design/screens-cr01`):** on the [canvas](https://claude.ai/artifact/7Mu1Cf8BnbxL64kMMUdrYw), S-48–S-52 with mobile and desktop frames and 13 state frames; S-10, S-15, S-16, S-18, S-22, S-28, S-30–S-35 revised; J-02, J-03, J-05, J-09 pages updated and J-11 added. `check_ui_trace.py` and `check_contrast.py` pass. **In client review** |
| Specs, build, evals (leak, injection, sensitive memory) | Stage 3 onward |
