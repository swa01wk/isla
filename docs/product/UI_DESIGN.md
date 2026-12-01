# UI design: Isla

Stage 2b, 2026-12-01; **CR-01 applied 2026-12-02** (chat, Companion conversation, memory map: S-48–S-52 added, 12 screens revised; drawn on the canvas 2026-12-02; journey sync audit 2026-12-02 added J-04.b2 and J-04.b3, the two J-04 branches REQUIREMENTS.md names, and `check_canvas_sync.py`) · Draft for Gate G2 · Requirements: [REQUIREMENTS.md v1.1](REQUIREMENTS.md) · Architecture: [ARCHITECTURE.md](../architecture/ARCHITECTURE.md) (web route groups) · Agents and AG-UI: [AGENT_ARCHITECTURE.md](../architecture/AGENT_ARCHITECTURE.md), [docs/contracts/agui/](../contracts/agui/README.md) · Tokens: [docs/design/tokens.md](../design/tokens.md) (Stage 2c)

**Scope.** The pilot only: journeys J-01–J-05 and J-11 (participants), J-08–J-10 (operators, research and product lead). Travel journeys J-06 and J-07 and their requirements R-123–R-136 are out of scope (X-01) and have no screens. Nothing here adds a requirement: every screen serves a story and the R-xx listed against it.

**What this document owns.** The screen inventory (S-xx IDs and planned prototype paths), what each screen is for, the flows between them, the designed states, the accessibility and language rules for screens, and the R-xx → screen trace. It does not own visual design: colours, type and spacing go in `tokens.md`, and layouts are drawn on the Claude Design canvas in Stage 2c. Client architecture (API client, stream client, service worker, components) is [ADR-033](../adr/ADR-033-web-client-architecture.md); maps are [ADR-026](../adr/ADR-026-maps-leaflet-osm-now-google-later.md); accessibility and the test profile are [ADR-027](../adr/ADR-027-accessibility-and-client-test-profile.md).

**Checks.** `python3 -I docs/design/check_canvas_sync.py <canvas build>` verifies that the canvas matches the steps below (every step's screens drawn on its journey page or linked from its brief, links resolve on the same device, mobile and desktop frames pair up, Play follows the main flow, frames follow step order). `python3 -I docs/product/check_ui_trace.py` (J-11 added to its in-scope journeys for CR-01) verifies that every pilot R-xx maps to a screen or is listed as not user-facing, that every in-scope journey step maps to a screen, that every screen has a designed-state row, and that the R-xx → screen table matches the screen inventory.

## Journeys and stories in scope

Journeys, stories and personas are owned by [REQUIREMENTS.md, Product framing](REQUIREMENTS.md#product-framing). This table is the screen view of them.

| Journey | Release | Stories | Personas | Screens | Out of scope here |
|---|---|---|---|---|---|
| J-01 Creator publishes; reader decides whether to try | Pilot | US-01, US-02 | P-01, P-02, P-03 | S-01–S-09, S-10, S-11, S-37 | Follows, saves, feeds (X-02) |
| J-02 Organizer and guest fix the stop that blocks agreement | Pilot | US-03, US-04, US-05, US-20, US-21, US-22, US-23, US-26, US-27 | P-03, P-04 | S-10–S-21, S-30, S-48, S-49, S-52 | Booking, payment (X-03); polls and editor roles (travel); 1:1 messages, photos and files (Q-38, Q-39) |
| J-03 Participant uses the plan on the day and reports what happened | Pilot | US-05, US-06, US-07, US-20, US-21 | P-04 | S-13, S-14, S-16, S-22, S-23, S-24, S-31, S-48 | Live ETAs (Phase G, ADR-026); GPS proof (X-13) |
| J-04 A correction reaches another group | Pilot | US-08, US-09 | P-03, P-04 | S-23, S-25, S-26, S-27, S-10 | Social discovery (X-02) |
| J-05 A former guest starts the next outing | Pilot | US-10, US-27 | P-04 | S-33, S-28, S-50, S-29, S-05, S-11 | Saved collections, feeds, recommendations outside a plan (X-02, as narrowed) |
| J-08 Operator and product lead decide what the pilot supports | Discovery, Pilot | US-15, US-16 | P-07, P-08 | S-41–S-47, S-39 | Discovery's manual forms (Q-27) |
| J-09 Report and moderation | Pilot | US-17, US-18, US-25 | P-04, P-09 | S-04, S-03, S-34, S-35, S-09, S-48, S-51 | — |
| J-10 Study setup and enrolment | Pilot | US-19 | P-07 | S-38, S-39, S-40 | Recruitment and interviews themselves (X-12) |
| J-11 Solo planner builds a local outing with the Companion (CR-01) | Pilot | US-24, US-26 | P-03 | S-01, S-33, S-50, S-49, S-29, S-10, S-11 | Trips outside Bengaluru (X-01) |
| J-06, J-07 Travel | Travel | US-11–US-14 | P-05, P-06 | None | All (X-01) |

### Journey steps → screens

Each step of each in-scope journey, including branches, and the screen that serves it. Agent steps (AS-xx) are marked.

| Step | Journey step | Screen | Agent step |
|---|---|---|---|
| J-01.1 | Creator drafts stops in order | S-07 | — |
| J-01.2 | Adds visit date, actual spend and one tip | S-07 | — |
| J-01.3 | Previews the public page | S-08 | — |
| J-01.4 | Publishes | S-08 | — |
| J-01.5 | Reader opens the creator's link (or finds the guide in the curated collection) | S-02, S-01 | — |
| J-01.6 | Reader inspects route, age, cost assumptions | S-02 | — |
| J-01.7 | Reader taps **Try this** (signs in if needed) | S-02, S-05 | — |
| J-01.8 | Reader shares a private invite | S-11 | — |
| J-01.b1 | Branch: a required detail is missing → back to the field, draft saved | S-07 | — |
| J-01.b2 | Branch: reader leaves after reading → no plan | S-02 | — |
| J-02.1 | Organizer sets outing constraints (optional) | S-12 | — |
| J-02.2 | Guest opens the invite and joins | S-13, S-14 | — |
| J-02.3 | Guest selects **I'd go if…** on a stop or time | S-10, S-15 | — |
| J-02.4 | Guest enters a private limit (or a note to interpret) | S-15 | AS-01 (note) |
| J-02.5 | Companion proposes the smallest change | S-16 | AS-01 |
| J-02.6 | Members see the side-by-side preview | S-16 | — |
| J-02.7 | Guest checks their own fit privately | S-16 | — |
| J-02.8 | Organizer and guest accept the same revision | S-17, S-18 | — |
| J-02.b1 | Branch: estimate straddles the limit → uncertain, decision stays open | S-16 | — |
| J-02.b2 | Branch: no feasible option → plan stays open; guest may revise own limit | S-16, S-15 | — |
| J-02.b3 | Branch: guest declines, no reason needed | S-17 | — |
| J-02.b4 | Branch: group closes the plan without an outing | S-21 | — |
| J-02.b5 | Branch: someone else committed first → stale, fresh comparison | S-17 | — |
| J-02.b6 | Branch: organizer edits a stop directly; members check what changed | S-20, S-19 | — |
| J-02.9 | Members discuss the plan in its group chat (optional, CR-01) | S-48, S-10 | — |
| J-02.10 | Guest asks the Companion privately and states a limit in their own words; confirms the suggested condition | S-49, S-15 | AS-09 |
| J-02.11 | A member @mentions the Companion in the group chat for options; the proposal card appears in the chat | S-48, S-16 | AS-10 → AS-01 |
| J-02.b7 | Branch: Companion at its reply cap, unavailable or switched off → it says so; human chat continues | S-48, S-49 | — |
| J-02.b8 | Branch: the Companion suggests remembering something → saved only on an explicit yes | S-49 | AS-12 |
| J-02.b9 | Branch: a member reviews what Isla remembers; edits, deletes, pauses or exports it | S-52 | — |
| J-03.1 | Participant reopens the invite on the day | S-22, S-13 | — |
| J-03.2 | Checks the agreed revision, meeting time, next stop | S-22 | — |
| J-03.3 | Offline: reads the cached plan with its last refresh | S-22 | — |
| J-03.4 | Venue closed or unknown → requests alternatives | S-22, S-16 | AS-02 |
| J-03.5 | After the scheduled end, reports own attendance privately | S-23 | — |
| J-03.b1 | Branch: partial attendance by stop | S-23 | — |
| J-03.b2 | Branch: skips the question | S-23 | — |
| J-03.b3 | Branch: declines research | S-23, S-31 | — |
| J-03.b4 | Branch: an ordinary-chat (control) group reports through the neutral form | S-24 | — |
| J-03.6 | Coordinates with the group in the plan's chat on the day (offline: cached messages, read-only) | S-22, S-48 | — |
| J-04.1 | Participant selects the changed stop | S-25 | — |
| J-04.2 | Writes what worked and the date tried | S-25 | — |
| J-04.3 | Previews original creator, adapting author, date | S-26 | — |
| J-04.4 | Publishes the correction | S-26 | — |
| J-04.5 | Second organizer compares both routes | S-27 | — |
| J-04.6 | Chooses one and starts their own plan | S-27, S-10 | — |
| J-04.7 | Reports the outing and whether they tried the changed stop | S-23 | — |
| J-04.b1 | Branch: keeps the outing private | S-25 | — |
| J-04.b2 | Branch: the second group chooses the original route | S-27, S-10 | — |
| J-04.b3 | Branch: the second group chooses the correction but skips the changed stop; says so on Did you go? | S-23 | — |
| J-05.1 | Former guest reopens a prior outing | S-33, S-10 | — |
| J-05.2 | Taps **Plan the next one** | S-28 | — |
| J-05.3 | Pastes an idea (link or note) or starts blank | S-28 | — |
| J-05.4 | Reviews the extracted stops; disambiguates or enters manually | S-29 | AS-03 |
| J-05.5 | A new workspace they own is created (email confirmed if still a guest) | S-29, S-05 | — |
| J-05.6 | Invites whom they choose | S-11 | — |
| J-05.b1 | Branch: closes the draft before a workspace exists → no initiation | S-28 | — |
| J-05.b2 | Branch: an operator prompted them → context recorded | S-28, S-40 | — |
| J-05.b3 | Branch: describes the idea to the Companion in conversation instead of pasting it (CR-01) | S-28, S-50, S-29 | AS-11 |
| J-05.b4 | Branch: starts a new plan *for the same group* instead; the group and its memory carry over (R-78, Q-47) | S-33, S-10 | — |
| J-08.1 | Operator records intake and links accounts to one case | S-41, S-42 | AS-04 |
| J-08.2 | Marks the case disputed and codes it | S-43 | AS-05 |
| J-08.3 | Freezes a snapshot; agent drafts the brief from it | S-44, S-45 | AS-06 |
| J-08.4 | Reviewer inspects sources and records corrections | S-43, S-45 | — |
| J-08.5 | Product lead compares arms and records a decision | S-44, S-46 | — |
| J-08.b1 | Branch: source withdrawn → findings flagged, recomputed or retired | S-47, S-45 | — |
| J-09.1 | Someone reports a guide or correction | S-04 | — |
| J-09.2 | Content exposing personal details is hidden | S-04, S-03 | — |
| J-09.3 | Operator triages the case | S-34 | — |
| J-09.4 | Decision recorded; content restored, edited or withdrawn | S-34 | — |
| J-09.b1 | Branch: author unpublishes first | S-09 | — |
| J-09.b2 | Branch: abusive user blocked; links or jobs switched off | S-34, S-35 | — |
| J-09.5 | A member reports a chat message (CR-01) | S-48, S-51 | — |
| J-09.6 | Operator sees only that message, its author and time, and decides | S-34 | — |
| J-10.1 | Research lead defines the experiment card | S-38 | — |
| J-10.2 | Freezes the study revision | S-38 | — |
| J-10.3 | Enrols groups and records recruitment | S-38 | — |
| J-10.4 | Assigns crossover order | S-38 | — |
| J-10.5 | Logs offers and interventions | S-40 | — |
| J-10.b1 | Branch: amendment with rationale | S-38 | — |
| J-10.b2 | Branch: late entrant with an immature window | S-39 | — |
| J-11.1 | Taps **Plan an outing** on Explore or My plans (signs in if needed) | S-01, S-33, S-05 | — |
| J-11.2 | Describes the idea to the Companion | S-50 | AS-11 |
| J-11.3 | Companion drafts stops; the person checks them, disambiguates or enters manually | S-50, S-29 | AS-11 |
| J-11.4 | Confirms; revision 1 of a plan they own | S-29, S-10 | — |
| J-11.5 | Optionally invites people; it becomes a group plan (J-02) | S-11 | — |
| J-11.6 | Keeps talking to the Companion about the plan privately | S-49 | AS-09 |
| J-11.b1 | Branch: a stop does not resolve → manual entry | S-29 | — |
| J-11.b2 | Branch: stops before confirming → draft with no revision, resumable from My plans | S-33 | — |
| J-11.b3 | Branch: Companion unavailable → manual stop entry | S-50, S-29 | — |

## Screens

### Navigation model

- **Mobile first.** Participants arrive by link on a phone. Every participant screen is designed at 360 px wide first and reflows down to 320 px (ADR-027); desktop is a wider layout of the same screens.
- **Links land on the thing.** A creator link opens S-02, an invite opens S-13, a prompt or form opens its own screen. No feed or home comes first (R-12).
- **Workspace tabs (mobile), as the PRD lists them (CR-01):** *Plan* (S-10), *Map* (S-10's map tab, lazy-loaded), *Chat* (S-48, with an unread badge and a mention dot), *Group* (S-18), *More* (Ask Isla privately S-49, history S-19, share S-11, constraints S-12, close S-21, recovery link S-14, what Isla remembers S-52, privacy S-31, leave). External chats such as WhatsApp still carry the invite link (X-09). On the outing day *Plan* opens the day view (S-22) first.
- **Desktop workspace:** the plan in the main column with the group chat (S-48) as a panel beside it; the private Companion chat (S-49) opens in the same panel behind an "Only you" tab; the workspace sidebar keeps the other sections.
- **Signed-in home** (S-33) lists the person's plans and guides with unread badges, and offers **Plan an outing** (S-50) and, on past group plans, **Start a plan for this group**; signed-out home is Explore (S-01), which also offers **Plan an outing**.
- **Staff consoles** (`/ops`, `/research`) are desktop-first, keyboard-first, and need a staff session with TOTP (ADR-006).
- **Agent surfaces** are run panels inside the screen that started the run (PROCESS.md, AG-UI rules; ADR-008). Since CR-01 the Companion also takes part in two chats: the group chat when mentioned (S-48) and each member's private Companion chat (S-49). Its replies there are information only; anything it proposes or asks you to save appears as a typed card with its own action (R-44).

### Screen inventory

Planned prototype path for each screen: `docs/design/screens/S-xx-<name>.html` (built in Stage 2c after canvas approval). Route is the production path in `web` ([ARCHITECTURE.md, web route groups](../architecture/ARCHITECTURE.md#web-route-groups)).

| ID | Screen | Prototype file | Route | Route group | Who | Stories |
|---|---|---|---|---|---|---|
| S-01 | Explore | `S-01-explore.html` | `/explore` | web.public | P-02 | US-02 |
| S-02 | Experience page | `S-02-experience.html` | `/e/[experienceId]` | web.public | P-02, P-03 | US-02, US-09 |
| S-03 | Unavailable or invite no longer valid | `S-03-unavailable.html` | `/e/[experienceId]`, `/i/[token]` (neutral state) | web.public | anyone | US-02, US-17 |
| S-04 | Report this content | `S-04-report.html` | `/e/[experienceId]/report` | web.public | anyone | US-17 |
| S-05 | Sign in | `S-05-sign-in.html` | `/signin` | web.public | P-01, P-03, P-04, staff | US-01, US-02, US-10 |
| S-06 | My guides | `S-06-my-guides.html` | `/me/guides` | web.creator | P-01 | US-01 |
| S-07 | Guide editor | `S-07-guide-editor.html` | `/me/guides/[id]/edit` | web.creator | P-01 | US-01 |
| S-08 | Publication preview | `S-08-publication-preview.html` | `/me/guides/[id]/preview` | web.creator | P-01 | US-01 |
| S-09 | Guide versions and activity | `S-09-guide-activity.html` | `/me/guides/[id]` | web.creator | P-01 | US-01, US-18 |
| S-10 | Plan | `S-10-plan.html` | `/w/[workspaceId]` | web.workspace | P-03, P-04 | US-02, US-03, US-04, US-05, US-21 |
| S-11 | Share invite | `S-11-share-invite.html` | `/w/[workspaceId]/share` | web.workspace | P-03 | US-01, US-03, US-10 |
| S-12 | Outing constraints | `S-12-constraints.html` | `/w/[workspaceId]/constraints` | web.workspace | P-03 | US-03, US-04 |
| S-13 | Invite and join | `S-13-invite-join.html` | `/i/[token]` | web.workspace | P-04 | US-04, US-06, US-07 |
| S-14 | Personal recovery link | `S-14-recovery-link.html` | `/w/[workspaceId]/recovery` | web.workspace | P-04 | US-06 |
| S-15 | I'd go if… | `S-15-id-go-if.html` | `/w/[workspaceId]/items/[itemId]/condition` | web.workspace | P-04 | US-04, US-22 |
| S-16 | Proposal: compare the smallest change | `S-16-proposal.html` | `/w/[workspaceId]/proposals/[proposalId]` | web.workspace | P-03, P-04 | US-03, US-04, US-05, US-06, US-23, US-27 |
| S-17 | Respond and confirm | `S-17-respond-confirm.html` | `/w/[workspaceId]/proposals/[proposalId]/options/[optionId]` | web.workspace | P-03, P-04 | US-03, US-04, US-05 |
| S-18 | Group: who answered | `S-18-group.html` | `/w/[workspaceId]/group` | web.workspace | P-03, P-04 | US-03, US-07, US-23 |
| S-19 | Plan history | `S-19-history.html` | `/w/[workspaceId]/history` | web.workspace | P-03, P-04 | US-03 |
| S-20 | Edit stops | `S-20-edit-stops.html` | `/w/[workspaceId]/edit` | web.workspace | P-03 | US-03, US-05 |
| S-21 | Close the plan | `S-21-close-plan.html` | `/w/[workspaceId]/close` | web.workspace | P-03 | US-03 |
| S-22 | Day view | `S-22-day-view.html` | `/w/[workspaceId]/day` | web.day_of | P-04 | US-05, US-06, US-21 |
| S-23 | Did you go? | `S-23-did-you-go.html` | `/w/[workspaceId]/outcome` | web.outcome | P-04 | US-06, US-07, US-08, US-09 |
| S-24 | Outcome form (ordinary-chat arm) | `S-24-outcome-form.html` | `/f/[formToken]` | web.outcome | P-03, P-04 | US-19 |
| S-25 | What would you change? | `S-25-correction-draft.html` | `/w/[workspaceId]/corrections/[correctionId]` | web.outcome | P-04 | US-08 |
| S-26 | Correction preview and publish | `S-26-correction-preview.html` | `/w/[workspaceId]/corrections/[correctionId]/preview` | web.outcome | P-04 | US-08 |
| S-27 | Compare routes | `S-27-compare-routes.html` | `/e/[experienceId]/routes` | web.public | P-03 | US-09 |
| S-28 | Plan the next one | `S-28-plan-next.html` | `/w/[workspaceId]/next` | web.outcome | P-04 | US-10 |
| S-29 | Review extracted stops | `S-29-review-stops.html` | `/w/[workspaceId]/next/[extractionId]` | web.outcome | P-04 | US-10 |
| S-30 | Inbox | `S-30-inbox.html` | `/me/inbox` | web.workspace | P-01, P-03, P-04 | US-20, US-21 |
| S-31 | Privacy and consent | `S-31-privacy.html` | `/me/privacy` | web.workspace | P-01, P-03, P-04 | US-07, US-08, US-26 |
| S-32 | Notifications and planning preferences | `S-32-preferences.html` | `/me/preferences` | web.workspace | P-03, P-04 | US-10, US-20 |
| S-33 | My plans | `S-33-my-plans.html` | `/me` | web.workspace | P-03, P-04 | US-06, US-10, US-24, US-27 |
| S-34 | Moderation | `S-34-moderation.html` | `/ops/moderation`, `/ops/moderation/[caseId]` | web.ops | P-09 | US-17, US-18, US-25 |
| S-35 | Controls | `S-35-controls.html` | `/ops/controls` | web.ops | P-09 | US-18 |
| S-36 | Venue catalogue | `S-36-venues.html` | `/ops/venues` | web.ops | P-09 | US-03 |
| S-37 | Guide supply | `S-37-guide-supply.html` | `/ops/guides` | web.ops | P-09 (editor, creator lead) | US-01, US-02 |
| S-38 | Study setup | `S-38-study-setup.html` | `/research/studies/[studyId]/setup` | web.research | P-07 | US-19 |
| S-39 | Study overview | `S-39-study-overview.html` | `/research/studies/[studyId]` | web.research | P-07, P-08 | US-15, US-16, US-19 |
| S-40 | Study operations | `S-40-study-operations.html` | `/research/studies/[studyId]/operations` | web.research | P-07, P-09 | US-15, US-19 |
| S-41 | Evidence and case intake | `S-41-intake.html` | `/research/intake` | web.research | P-07 | US-15 |
| S-42 | Case inbox | `S-42-case-inbox.html` | `/research/cases` | web.research | P-07 | US-15 |
| S-43 | Case detail and review | `S-43-case-detail.html` | `/research/cases/[caseId]` | web.research | P-07 | US-15 |
| S-44 | Snapshot and metrics | `S-44-metrics.html` | `/research/studies/[studyId]/metrics` | web.research | P-07, P-08 | US-16 |
| S-45 | Brief | `S-45-brief.html` | `/research/briefs/[briefId]` | web.research | P-07, P-08 | US-15, US-16 |
| S-46 | Decision log | `S-46-decisions.html` | `/research/decisions` | web.research | P-08 | US-16 |
| S-47 | Withdrawals | `S-47-withdrawals.html` | `/research/withdrawals` | web.research | P-07 | US-07, US-15 |
| S-48 | Group chat | `S-48-group-chat.html` | `/w/[workspaceId]/chat` (mobile *Chat* tab; desktop panel beside the plan) | web.chat | P-03, P-04 | US-21, US-23, US-25 |
| S-49 | Companion private chat | `S-49-companion-chat.html` | `/w/[workspaceId]/companion` | web.chat | P-03, P-04 | US-22, US-26 |
| S-50 | Plan an outing (talk it through) | `S-50-plan-an-outing.html` | `/plan`, and `/w/[workspaceId]/next/talk` from Plan the next one | web.chat | P-03, P-04 | US-10, US-24 |
| S-51 | Report a message | `S-51-report-message.html` | `/w/[workspaceId]/chat/[messageId]/report` | web.chat | P-03, P-04 | US-25 |
| S-52 | What Isla remembers | `S-52-memory.html` | `/me/memory` (*You* and *This group* tabs) | web.workspace | P-03, P-04 | US-26, US-27 |

### What each screen is for

For each screen: the problem it solves for the person using it, its requirements, the approval it captures (if any), and the KPI or moat hypothesis it serves (REQUIREMENTS.md, *Value and defensibility*, *KPIs*). Contents list the information and actions; exact layout is Stage 2c.

**Public and creator (J-01, J-09)**

| ID | Problem it solves | Contents and actions | R-xx | Approval or gate | KPI · moat |
|---|---|---|---|---|---|
| S-01 | A reader with no Isla contacts needs a few trustworthy local examples to judge | Curated cards with city, duration, budget assumptions, accessibility information and most recent visit date; provenance labels (creator, observed visit, demo); filters; "widen a filter" and "start from a blank idea" when nothing matches | R-12, R-15, R-16, R-17, R-63 | Only editor-checked guides are listed (R-17) | KPI-02 · D-04 |
| S-02 | A reader can't tell whether an outing is worth raising with friends: how long, how old, what it really cost | Author and attribution, visit date, duration, ordered text route with external map links per stop, historical spend labelled "what I spent on <date>", accessibility unknowns shown as unknown, the firsthand tip, provenance label, "N tried versions" link to S-27 when corrections exist; **Try this**; report link. No sign-in to read | R-02, R-11, R-13, R-16, R-19, R-43, R-63, R-74, R-79 | Try this pins the version on screen (R-19) | KPI-02, KPI-09 · D-03, D-04 |
| S-03 | Someone opens a link to content that was withdrawn, reported, made private, or an invite that was revoked or expired, and must learn nothing about it | One neutral message per case ("This page isn't available", "This invite is no longer valid"); no title, author, photo, roster or stop detail; a link to Explore | R-06, R-09, R-14, R-20, R-80, R-81 | — | KPI-11 |
| S-04 | A person exposed by a guide, or anyone seeing abuse, needs it hidden fast without explaining themselves at length | Reason choice (exposes personal details, abusive, inaccurate, other), optional short note, submit; confirmation with case ID; personal-details reports hide the content at once | R-79, R-80 | — | KPI-11 |
| S-05 | Creators, organizers and staff need to sign in without a password; a guest who wants to own a plan needs to keep their history | Email field → "check your email"; magic link lands back where they were (Try this or Plan the next one resumes with the same idempotency key); guest upgrade keeps the same user; staff add a TOTP code | R-19, R-77 | — | — |
| S-06 | A creator needs one place for drafts and published guides | Drafts (resumable), published guides with current version, status (published, reported, withdrawn), new guide | R-03, R-06, R-07, R-09, R-85, R-86 | — | KPI-10 · D-04 |
| S-07 | A creator wants to record the outing while it is fresh, in order, with what it actually cost | Title, city, ordered stops (catalogue search or free text), keyboard reorder, rough duration, spend per person (INR) labelled historical, visit date, one tip, visibility, optional photo with a rights checkbox; autosave; inline errors that return focus to the missing field | R-01, R-02, R-03, R-04 | — | D-04 |
| S-08 | A creator must see exactly what readers will see before anything goes public | The public page rendered by the same renderer as S-02, the link-preview card, the audience; **Publish** with a confirmation; publish blocked with reasons (missing field, unconfirmed photo rights) | R-01, R-04, R-05, R-06, R-07, R-10 | The author approves the previewed content hash (AGENT_ARCHITECTURE.md, *Approvals*) | `version_published` · D-04 |
| S-09 | A creator wants to correct a stop or withdraw a guide, and to know whether it helped someone, without seeing who | Version list with dates; publish a new version; unpublish; moderator removals shown as notices; activity card per [ADR-029](../adr/ADR-029-creator-evidence-and-small-cohort-suppression.md) ("Tried by at least one group" / "Tried by N groups"); never names or dates of private attempts | R-07, R-09, R-76, R-85, R-86 | — | KPI-10 · D-03, D-04 |

**Workspace and decision (J-01 end, J-02, J-04 start)**

| ID | Problem it solves | Contents and actions | R-xx | Approval or gate | KPI · moat |
|---|---|---|---|---|---|
| S-10 | The group needs one place that shows the agreed plan, what is only proposed, and what is still open | Header: title, date, agreed revision number, source version; agreed values and proposed values labelled differently; ordered text route with times, travel minutes (with OSRM attribution) and per-person cost range; unknowns marked; per-stop **I'd go if…**; outstanding-condition counts per stop; open proposal card; notices (source updated, plan changed, proposal budget used up); **Share** and **Publish** as distinct actions; usage before a proposal (R-122); *Map* tab (Leaflet, ADR-026); **CR-01:** *Chat* tab with unread count and mention dot, desktop chat panel beside the plan (S-48), "Ask Isla privately" entry (S-49); control-arm variant without assisted features | R-08, R-10, R-19, R-23, R-35, R-38, R-43, R-46, R-51, R-63, R-92, R-121, R-122, R-137, R-145 | Role-specific controls rendered from the server's role (R-23) | KPI-03 · D-01 |
| S-11 | The organizer needs a private invite to paste into the group chat, which they can revoke | Create invite (expiry choice), copy link, share sheet, list of active invites with revoke; plain statement that nothing becomes public | R-10, R-20, R-25, R-83 | — | `invite_opened` · D-01, D-02 |
| S-12 | The organizer wants the plan checked against what the group can actually do, without forcing answers | Date window, group size, coarse starting area, time available, maximum spend (with "not sure"), optional needs; hard limit or preference per field; every field skippable unless the next check needs it; carry reusable preferences in (R-30) | R-27, R-30 | — | KPI-03 |
| S-13 | A guest opening a link wants to see the plan and answer without creating an account or explaining themselves | Plan preview (no roster, no responses); display name, participation consent, 18+ confirmation, link to the notice; research consent asked separately and optional; **Join**; "I've joined before: use my personal link or email it to me"; "Join as someone new" | R-20, R-21, R-22, R-81, R-87, R-90 | Consent to participate; 18+ declaration | `invite_opened` · D-01 |
| S-14 | A guest on a shared or new phone must be able to get back to their own answer | Personal recovery link shown once with copy, share-sheet and "email it to me"; regenerate (revokes the old); explanation that it is personal | R-22 | — | — |
| S-15 | A guest has one stop that blocks them and doesn't want to explain their finances to the group | The stop or time in question; condition type (spend ceiling, time, a need); value with "not sure"; hard limit or preference; optional private note with **Turn my note into a value** (agent run, AS-01); privacy statement ("only you see this"); save; withdraw; revise own limit after a blocked proposal; **CR-01:** "Rather say it in your own words? Tell Isla privately" link to S-49, which comes back here with the suggested value to confirm | R-27, R-28, R-29, R-36, R-47, R-140 | The guest confirms any interpreted value before it is used (R-28) | KPI-03 · D-01 |
| S-16 | The group needs at most two workable changes to the blocking stop, side by side, with honest unknowns; the guest needs to know privately whether each fits | Run panel while the Companion works (AG-UI states below); then up to two options: original vs proposed stop or time, per-person spend range, travel-minute difference, assumptions, source freshness, provisional and "hours unknown" labels; `FitCheck` only for the member with a condition ("fits your limit", "may exceed your limit", "over your limit"); blocked state with the reason and, for that member only, "revise my limit"; deterministic options labelled when the model was unavailable; **CR-01:** the source of the request shown ("Asked in the chat by Aarav", "From I'd go if…"); memory chips naming the group entries an option relied on ("Used: Sunday mornings"), never a personal entry | R-31–R-40, R-44, R-51, R-62, R-121, R-122, R-142, R-154 | None here; acceptance is S-17 | KPI-03, KPI-11 (feasibility claims) · D-01 |
| S-17 | Each member must answer for themselves, for exactly this version, and see what changes before agreeing | Change preview: stops added or removed, times, travel, per-person cost, who must re-accept; **Accept**, **Decline** (no reason asked), **Suggest a change**, **I'd go if…**; conditional members asked to confirm this revision; after the second yes, "Agreed: revision N"; interrupted confirm recovers by request ID; stale → latest revision and a fresh comparison | R-44, R-45, R-47, R-48, R-49, R-50, R-52, R-53, R-54, R-55, R-58 | Organizer + one other explicit yes on the same option hash (R-48), through a server-issued action grant (R-44) | KPI-03, `member_responded`, `revision_approved` · D-01 |
| S-18 | The organizer wants to know who answered and what remains, without seeing anyone's private condition | "3 of 5 answered"; accepters by name; "1 condition on the café"; others "answered, not accepted"; unconfirmed members; member list; owner: remove member; member: leave; **CR-01:** "Mention in chat" on a member (opens S-48 with the mention filled in; it never answers for them) | R-23, R-24, R-25, R-46, R-48, R-49, R-137 | — | KPI-03 · D-01 |
| S-19 | Members want to know what changed, who agreed and when, including proposals that expired | Revisions with diffs, proposals with result (agreed, declined, expired, superseded), approvals by name, source freshness; owner: undo (compensating revision); never another member's condition | R-07, R-56, R-57 | Undo needs agreement again when material (R-55) | — |
| S-20 | The owner needs to make a simple change themselves, by keyboard as well as touch | Move, replace (catalogue or shortlist), insert, remove, reorder (buttons, not drag only), lock, annotate; shortlist of saved candidates; preview before commit; material edits restart agreement | R-23, R-41, R-52, R-54, R-55, R-59 | Material edits need re-acceptance (R-55) | — |
| S-21 | Some plans end without an outing, and that should be fine | Close with an optional reason; cancel (stops prompts except agreed research follow-up); archive | R-25, R-26 | — | KPI-03 (unresolved count) |

**Day of, outcome and corrections (J-03, J-04, J-05)**

| ID | Problem it solves | Contents and actions | R-xx | Approval or gate | KPI · moat |
|---|---|---|---|---|---|
| S-22 | On the day, a participant needs the agreed plan in one glance with one hand, even with a weak connection | Next stop and time, agreed revision number, last refresh, ordered route with external map links; venue status (closed or unknown) with **Find alternatives** (starts AS-02, opens S-16); offline banner "offline · last refreshed <time> · revision <n>" and no edit controls; no booking, availability or payment claims; **CR-01:** the plan's chat one tap away with the latest messages; offline it shows the cached group messages read-only with their refresh time, and no composer | R-43, R-60, R-61, R-62, R-63, R-137 | — | KPI-04, KPI-12 |
| S-23 | After the outing each person should say what they did, privately and without pressure | "Did you go?" yes, partly, no, prefer not to say; for partly, which stops; optional change or reason; changed-stop question (yes, no, skip) when the plan came from a correction; private note and actual spend (optional); then two separate offers: **What would you change for the next group?** (S-25) and **Plan the next one** (S-28); research consent offered separately and optional | R-64, R-65, R-66, R-67, R-69, R-70, R-87, R-88 | — | KPI-04, KPI-06, KPI-09, KPI-12 · D-01, D-03 |
| S-24 | Ordinary-chat (control) groups still need a neutral way to report outcomes and organizer time, comparable to the assisted arm | Neutral form opened from a link: attendance, which stops, organizer time with the frozen wording and recall window, tasks repeated in chat or Maps; consent and 18+ shown first | R-87, R-90, R-93 | — | KPI-04, KPI-05 |
| S-25 | A participant knows exactly which stop they changed and wants the next group to benefit, without exposing their friends | Pick the changed stop from the tried revision; what we changed; date tried; optional tip; naming another member requests their permission (R-75); **Leave without publishing** keeps attendance counted | R-70, R-71, R-73, R-75 | — | KPI-09 · D-03 |
| S-26 | The adapting author must see exactly what becomes public and what never will | Public preview: original author, source version, adapting author, date tried, what we changed; a list of what is excluded (roster, private conditions, home locations, research notes, other members unless permitted); **Publish correction** | R-05, R-71, R-72, R-75 | The adapting author approves the previewed content hash | `version_published` · D-03 |
| S-27 | A second organizer wants to compare the original walk with the tried version before choosing | Both routes side by side (list on narrow screens) with the specific change highlighted, dates and authors; **Try this** on either pins that version | R-19, R-74, R-116 | — | KPI-09 (`correction_options_seen`, `correction_selected`) · D-03 |
| S-28 | A former guest has their own idea and wants to start it without dragging the old group along | Start from a pasted link or note, or blank, or **CR-01:** "Talk it through with Isla" (opens S-50 for this new plan); statement that no one from the prior outing is added; if a guest, confirm an email to own the plan (S-05); closing before the workspace exists creates nothing; prompt context from an operator link is carried silently | R-42, R-77, R-78 | — | KPI-07, KPI-08 · D-02 |
| S-29 | Extracted stops must be checked before they become a plan | Run panel while extracting (AS-03); each stop resolved to one place with source, or "unresolved" with a reason; similar names asked as a choice ("Which Third Wave café?"); restricted link → manual entry; **Create my plan** commits revision 1 of the new workspace and opens S-11 | R-39, R-42, R-77 | The owner confirms the extracted draft's artifact hash | `followup_initiated` · D-02 |

**Personal settings and home**

| ID | Problem it solves | Contents and actions | R-xx | Approval or gate | KPI · moat |
|---|---|---|---|---|---|
| S-30 | Updates should arrive in the product first and only for a reason | In-product notifications grouped by plan, each with its reason (invitation, material change, outcome request) and the sender type (person or research team); **CR-01:** per plan, unread chat count and "You were mentioned", opening S-48 at the first unread message; invitations to new plans for your groups | R-08, R-55, R-83, R-84, R-145 | — | KPI-11 (opt-outs) |
| S-31 | Participants control research use, attribution and their data, separately from taking part | Consents: participation, research use of notes, optional recording, public attribution, each separate; research withdrawal; attribution requests from others (R-75); data requests (access, correction, erasure) and the grievance contact (DPDP, SECURITY.md); the notice; **CR-01:** the Companion memory consent (on, paused, off) with a link to S-52; what the Companion reads in chats (only when mentioned, at most the last 30 messages; your private chat only for you); how long messages are kept (90 days after the plan closes) and that erasure shows your messages as "Message removed" | R-75, R-87, R-88, R-89, R-90, R-147 | Each consent change is audited (NFR-21) | KPI-11 (withdrawals) |
| S-32 | People want control of email and of preferences they reuse | Email opt-in or out (with quiet hours shown); **CR-01:** the daily chat digest opt-in, separate (7 pm, counts only, never message text); reusable preferences, which are saved as personal memory entries (R-30, R-150) and listed on S-52 | R-30, R-83, R-84, R-145 | — | — |
| S-33 | A returning person needs their plans, invitations and guides in one list | Upcoming and past plans with role and status; shared with me; resumable drafts (including solo drafts with no revision yet); past outings offer **Plan the next one**; **CR-01:** **Plan an outing** (S-50); unread badges per plan; on a past group plan, **Start a plan for this group** (same group and its memory, R-78); invitations to a group member's new plan with one-tap Join | R-77, R-78, R-144, R-145, R-151 | — | KPI-07, KPI-08 · D-02 |

**Ops console (J-09, catalogue, supply)**

| ID | Problem it solves | Contents and actions | R-xx | Approval or gate | KPI · moat |
|---|---|---|---|---|---|
| S-34 | The operator must triage reports quickly, with a record, without reading private workspaces | Queue by age and reason; case detail with ID, content snapshot, history; actions: hide, restore, edit, unpublish, revoke links, block user, remove withdrawn media from derived views; each needs a reason; **CR-01:** reported messages as their own case type, showing only the reported message, its author and time (no thread, no plan), with hide, restore and block | R-76, R-79, R-80, R-81, R-146 | Every action audited (NFR-21) | KPI-11 |
| S-35 | When something goes wrong, the operator needs to stop it at once and prove it is fixed before reopening | Kill switches per public link, job kind, agent task type and tool; **CR-01:** chat posting (per plan or everywhere; reading continues), Companion replies, memory; release requires a remediation check; emails with unknown outcome (never retried) to review | R-81, R-82 | Release needs a recorded remediation check | KPI-11 |
| S-36 | Proposals are only as good as the catalogue; operators keep it verified | Venue list and editor: locality, category and character tags, price band, hours with validity, accessibility facts or unknown, status (open, closed, unknown) for the day, sources with retrieval time and rights flag, Google place link (Phase G) | R-34, R-35, R-39, R-62 | A source without confirmed rights is never used (NFR-30) | KPI-11 (incorrect feasibility claims) |
| S-37 | Launch supply must be permitted, understandable to a stranger and honestly labelled | Seed permission record; editorial check (sequence, cost, duration, tip, uncertain details); list in collection; demo label | R-16, R-17, R-18 | Editor's check lists the guide (R-17) | KPI-10 · D-04 |

**Research console (J-08, J-10)**

| ID | Problem it solves | Contents and actions | R-xx | Approval or gate | KPI · moat |
|---|---|---|---|---|---|
| S-38 | The study must be fixed before the first exposure, and changes must be visible | Experiment card (question, unit, eligibility, assignment, window, intervention, metric version, decision rules, cost ceiling); **Freeze**; amendments with author and rationale; groups with recruitment route, founder acquaintance, meeting frequency, overlaps; crossover assignment with seed | R-91, R-92, R-95, R-96, R-121 | Research lead freezes; amendments recorded | All KPIs (study frame) |
| S-39 | The team needs to see enrollment, assignment and missing data at a glance, with honest empty states | Enrolment, exposure, maturity per group; missing data; caps used (spend, review capacity); distinct "No eligible observations yet", "Collection incomplete", "0 of N"; small-cohort suppression on breakdowns | R-96, R-111, R-119, R-121 | — | KPI-03–KPI-12 |
| S-40 | Every offer and every human nudge must be logged, or the study can't separate Isla from founder help | Log offers with arm; issue control-arm outcome form links (S-24); log interventions including off-platform reminders; optionally issue a prompt link for a next outing (marks it staff-prompted) | R-78, R-92, R-93, R-94, R-95 | — | KPI-07, KPI-08 (initiation labels) |
| S-41 | Evidence must enter only with research permission, and be normalised honestly | Intake of interview notes, redacted excerpts, answers, intervention logs; consent check result; quarantine with reason; raw-file upload with "extraction verified" (starts the 30-day clock); case intake form with the PRD's fields | R-97, R-98, R-103, R-113 | Missing permission blocks ingestion (R-97) | KPI-01 |
| S-42 | Reviewers need the cases that need them, filtered, with agent suggestions clearly marked as candidates | Inbox filtered by group, question, evidence class, review status; **Run linking** (AS-04) with run panel; candidate links and duplicates marked "candidate"; disputes surfaced | R-99, R-102, R-103, R-111 | — | KPI-01 |
| S-43 | A reviewer must reconstruct what people wanted and did, see both accounts of a dispute, and accept or correct agent coding with a reason | Timeline; excerpts by offset with source type; disagreement; **Run coding** (AS-05); candidate codes with evidence spans, competing explanation, unknowns; accept, edit, split, merge, reject, request follow-up, each with a reason; reviewer history | R-99, R-100, R-102, R-103, R-104, R-108, R-111 | Reviewer approves; service identities cannot (R-108) | KPI-01 |
| S-44 | Decisions need counts that reproduce, with denominators, exclusions and provisional weeks | Freeze snapshot; metric results with numerator, denominator, unit, period, exclusions; KPI-01–KPI-12 with targets; provisional and restated weeks (Monday IST); suppressed cells "<3"; cost per corroborated outing (undefined at zero); query, codebook and model versions | R-68, R-101, R-105, R-116, R-118, R-119, R-120 | — | KPI-01–KPI-12 |
| S-45 | The weekly brief must separate evidence from interpretation, include the strongest counterexample, and open the exact snapshot | **Draft with agent** (AS-06) or write by hand; run panel; required-contents checklist; every material clause linked to evidence or labelled interpretation; incomplete-source flag; withdrawn evidence removed and brief flagged; review and approve | R-104, R-105, R-107, R-108, R-109, R-110, R-121 | Reviewer approves the brief hash and snapshot | KPI-05–KPI-09 |
| S-46 | The product lead must record a decision that someone else can audit later | Decision form: date, reviewer, question, decision and scope, counts with denominators, supporting and conflicting evidence (at least one contrary case or "none observed"), alternatives, untested assumptions, next action and owner, review date, reopen condition; recommendations separate from authorised actions | R-112 | Product lead records; linked to a frozen snapshot | Investment decision (D-01–D-05) |
| S-47 | A withdrawal must leave reader access at once and be completed across every store | Withdrawal tasks with each store (source files, excerpts, indexes, pending jobs, briefs, expiring backups) and completion; affected briefs | R-89, R-104 | — | KPI-11 |

**Chat, Companion and memory (CR-01: J-02, J-03, J-05, J-09, J-11)**

| ID | Problem it solves | Contents and actions | R-xx | Approval or gate | KPI · moat |
|---|---|---|---|---|---|
| S-48 | The group's conversation about the plan gets lost in a long WhatsApp thread, away from the stops it is about | Messages in order with author and time; edited, deleted, "Message removed" and "Hidden while we check a report" states; system messages linking to the plan ("Aarav joined", "New options for the café", "Agreed: revision 2"); plan cards (a stop, revision or proposal of this plan); @mention picker for members and **@Isla**; Companion replies marked "Isla" with memory chips naming group entries used, and proposal cards whose actions are the cards' own (R-44); "Isla can't reply right now" and "reached today's limit" messages; report a message (S-51); edit or delete own message; unread marker and jump to first unread; composer for text, emoji and links (no attachments, no link previews); "Reconnecting…" and catch-up; read-only when access has ended. Mobile: the *Chat* tab; desktop: a panel beside the plan | R-44, R-137, R-138, R-139, R-142, R-143, R-145, R-146, R-147, R-149, R-154 | Proposal cards need the agreement rule (R-48); a mention never commits anything | KPI-15 · D-01, D-06 |
| S-49 | A guest wants to say what blocks them in their own words, without the group seeing it or having to fill a form | Persistent "Only you see this" banner; conversation with the Companion about the plan; run panel while it answers; a **suggested condition** card ("₹400 limit on the café, hard limit?") with **Save** and **Not now**, nothing saved until Save; a proposal card when the member asks for options; **memory suggestion** card ("Remember that you prefer quiet places?") with **Remember** and **No**, only when memory is on, with a link to turn it on the first time (consent); memory chips on replies naming the personal or group entries used; cap and unavailable messages; delete my messages | R-28, R-44, R-140, R-141, R-149, R-150, R-152, R-154 | The member confirms each condition (R-28, R-140) and each memory entry (R-152) | KPI-03, KPI-15 · D-06 |
| S-50 | Someone with an idea, alone or after an outing, wants to talk it through rather than paste a link or fill in stops | Conversation with the Companion that builds a draft: as it goes, a live list of draft stops (resolved, ambiguous with a choice, or unresolved with manual entry); **Check these stops** opens S-29 to confirm (revision 1); for a new solo plan, statement that the plan is theirs and nobody is invited until they share it; uses personal memory when it is on (chips show what) | R-42, R-144, R-150 | The person confirms the draft stops on S-29 | KPI-07, KPI-08 (when started from Plan the next one), KPI-15 · D-02 |
| S-51 | A member exposed or abused in a message needs it hidden quickly without explaining at length | The reported message quoted; reason choice (exposes personal details, abusive, spam, other); optional short note; submit; confirmation with case ID; a personal-details report hides the message for everyone at once; says the team sees only this message | R-146 | — | KPI-11 |
| S-52 | People want to know what Isla remembers about them and their group, and to stay in control of it | *You* tab: personal entries (preferences, needs, comfort range) with source and date, carry on or off for the current plan (R-30), edit, delete (two taps), pause memory, export, turn memory off (deletes); *This group* tab: group entries with author, date and source, add (with a preview "everyone in this group sees this"), edit or remove own (owner: any), leave this group (removes your entries); refused-entry message for sensitive categories or money in group memory; memory off: what memory does and **Turn on** (consent) | R-30, R-87, R-150, R-151, R-152, R-153, R-155 | Each save is the person's explicit command (R-152); memory consent first (R-87) | KPI-15 · D-06 |

**Requirements that have no screen**, because nobody operates them directly:

| R-xx | Requirement | Why there is no screen |
|---|---|---|
| R-106 | Research runtime permissions | Enforced by the research tool gateway and database grants (ADR-010, ADR-016); visible only as denied calls in traces |
| R-114 | Event envelope | Server-side analytics shape (ADR-011) |
| R-115 | Pilot event families at authoritative triggers | Server-side; the render beacons are sent by S-02, S-16 and S-27 without any visible control |
| R-117 | Acquisition attribution without fingerprinting | A first-party cookie set by the server; disclosed in the notice on S-13 and S-31, with no control of its own |
| R-148 | Messages are not research data | Enforced by grants and the content-free analytics schema (ADR-010, ADR-011 as amended); stated to people on S-31 and in the notice, with no control of its own |

## Flows

Flows show screens and the commands between them. Commands go to the REST API; screens update from the streams (ADR-008).

### J-01 Publish and decide whether to try

```mermaid
flowchart LR
  S07[S-07 Guide editor] -->|Preview| S08[S-08 Publication preview]
  S08 -->|missing field| S07
  S08 -->|Publish| S09[S-09 Versions and activity]
  S01[S-01 Explore] --> S02[S-02 Experience page]
  link((creator link)) --> S02
  S02 -->|Try this, signed out| S05[S-05 Sign in]
  S05 -->|magic link, same idempotency key| S10[S-10 Plan]
  S02 -->|Try this| S10
  S02 -->|corrections exist| S27[S-27 Compare routes]
  S02 -->|Report| S04[S-04 Report]
  S10 -->|Share| S11[S-11 Share invite]
  S10 -->|Publish| S26[S-26 Correction preview]
```

### J-02 Fix the stop that blocks agreement

```mermaid
flowchart LR
  invite((invite link)) --> S13[S-13 Invite and join]
  S13 -->|joined| S14[S-14 Recovery link] --> S10[S-10 Plan]
  S13 -->|invalid or revoked| S03[S-03 No longer valid]
  S10 -->|I'd go if… on a stop| S15[S-15 I'd go if…]
  S15 -->|saved; proposal requested| S16[S-16 Proposal]
  S16 -->|option| S17[S-17 Respond and confirm]
  S16 -->|blocked; only for the limit's owner| S15
  S17 -->|second yes| S10
  S17 -->|409 stale| S16
  S10 --> S18[S-18 Group]
  S10 -->|owner| S12[S-12 Constraints]
  S10 -->|owner| S21[S-21 Close]
  S10 -->|Chat tab| S48[S-48 Group chat]
  S18 -->|Mention in chat| S48
  S48 -->|"@Isla options"| S16
  S48 -->|report| S51[S-51 Report a message]
  S10 -->|Ask Isla privately| S49[S-49 Companion private chat]
  S15 -->|say it in my own words| S49
  S49 -->|Save suggested condition| S15
  S49 -->|options for me| S16
  S49 -->|Remember?| S52[S-52 What Isla remembers]
```

### J-03 On the day and after

```mermaid
flowchart LR
  link((invite or inbox)) --> S22[S-22 Day view]
  S22 -->|new device| S13[S-13 I've joined before]
  S22 -->|venue closed: Find alternatives| S16[S-16 Proposal, trigger venue_unavailable]
  S22 -->|chat, offline read-only| S48[S-48 Group chat]
  S16 --> S17[S-17 Respond]
  prompt((outcome prompt)) --> S23[S-23 Did you go?]
  S23 -->|What would you change?| S25[S-25 Correction draft]
  S23 -->|Plan the next one| S28[S-28 Plan the next one]
  S23 -->|research consent| S31[S-31 Privacy and consent]
  form((control-arm form link)) --> S24[S-24 Outcome form]
```

### J-04 and J-05 Corrections and the next outing

```mermaid
flowchart LR
  S25[S-25 What would you change?] -->|Preview| S26[S-26 Correction preview]
  S25 -->|Leave without publishing| done1((attendance still counts))
  S26 -->|Publish| S02[S-02 Experience page]
  S02 --> S27[S-27 Compare routes]
  S27 -->|Try this on either| S10[S-10 Plan, pinned version]
  S33[S-33 My plans] -->|past outing| S28[S-28 Plan the next one]
  S28 -->|paste link or note| S29[S-29 Review extracted stops]
  S28 -->|talk it through| S50[S-50 Plan an outing]
  S50 -->|Check these stops| S29
  S33 -->|Start a plan for this group| S10b[S-10 Plan, same group]
  S28 -->|guest| S05[S-05 Confirm email]
  S28 -->|close before create| done2((no initiation))
  S29 -->|Create my plan| S11[S-11 Share invite]
```

### J-11 Plan an outing alone (CR-01)

```mermaid
flowchart LR
  S01[S-01 Explore] -->|Plan an outing| S50[S-50 Plan an outing]
  S33[S-33 My plans] -->|Plan an outing| S50
  S50 -->|signed out| S05[S-05 Sign in]
  S50 -->|Check these stops| S29[S-29 Review stops]
  S29 -->|Create my plan: revision 1| S10[S-10 Plan, owned, no members]
  S50 -->|leave before confirming| S33
  S10 -->|Share| S11[S-11 Share invite]
  S10 -->|Ask Isla privately| S49[S-49 Companion private chat]
```

### J-08, J-09, J-10 Staff

```mermaid
flowchart LR
  S38[S-38 Study setup] -->|Freeze| S39[S-39 Overview]
  S39 --> S40[S-40 Operations]
  S40 -->|issue form| S24[S-24 Outcome form]
  S41[S-41 Intake] --> S42[S-42 Case inbox] --> S43[S-43 Case detail]
  S39 --> S44[S-44 Snapshot and metrics] --> S45[S-45 Brief] --> S46[S-46 Decision log]
  S47[S-47 Withdrawals] -.flags.-> S45
  S04[S-04 Report] --> S34[S-34 Moderation] --> S35[S-35 Controls]
  S51[S-51 Report a message] --> S34
```

## Empty, loading, error, offline and agent-run states

Every prototype in Stage 2c shows its states from this section (PROCESS.md, Screens step 3). The shared patterns come first; the table after them says what each pattern means on each screen.

### Shared state patterns

| State | Pattern | Rules |
|---|---|---|
| Loading | Skeleton of the screen's real layout; the text route renders before anything else on S-02, S-10 and S-22 | Never a blank page; public pages are server-rendered so they have no loading state on first view (NFR-01); a loading message is announced politely once |
| Empty | A plain sentence saying what is missing and the one next action | Never a zero that could mean "unknown"; research empty states are the three distinct texts of R-111 |
| Pending command | The control shows "Sending…", then "Saved" or the error; the rest of the screen stays usable | Confirmation within 2 s (NFR-02); a retried command reuses its idempotency key, so a double tap does nothing twice (R-53) |
| Interrupted command | "We're checking whether that went through…", then the committed result or "It didn't go through. Try again" | Outcome fetched by request ID (R-58); never shows a half-applied revision |
| Error | Typed by problem code: network, server (with request ID), not allowed (403), not found (→ S-03), stale (409), rate-limited | Message plus one repair action; focus moves to the message; never shows stack traces or provider text |
| Plan changed (stale) | "The plan changed while you were looking. Here is revision N." with a fresh comparison | Any `409 stale_revision` or stale action grant (R-54, R-44); input is kept where it still applies |
| Access ended | "You no longer have access to this plan" with the reason class (left, removed, invite revoked, session expired, blocked) | On `isla.access.ended` or a 403 on an open screen (NFR-05); the stream closes and the cached plan is cleared |
| Offline | Banner "Offline · last refreshed <time> · revision <n>"; every control that would send a command is disabled with its reason | Only S-22 (and S-10's day mode) has an offline view, from the service worker cache; other screens show "You're offline" and nothing cached. No queued edits are ever sent on reconnect (R-61) |
| Reconnecting | A small "Reconnecting…" status; content stays | Stream resumes with `Last-Event-ID`; a fresh snapshot replaces local state (C10, ADR-033) |
| Degraded (model unavailable) | Options labelled "Picked by rules, not the Companion" with templated explanations; manual entry offered for extraction | ADR-020, ADR-025; the agreement path never depends on the model (NFR-14) |
| Switched off | "This is temporarily unavailable" for a kill-switched link, job or agent capability | No retry button (R-82) |
| Message sending (CR-01) | The message shows at the bottom marked "Sending…", then takes its place in order | Retried with the same client message ID, so it posts once (ADR-036); a failed send stays marked "Not sent · Retry", never re-sent automatically |
| Message states (CR-01) | "edited" after the time; "Message deleted"; "Message removed" (erasure); "Hidden while we check a report" | The text of a deleted, removed or hidden message is never shown again to anyone |
| Companion replying (CR-01) | A row "Isla is looking at the plan…" driven by the reply run's events, then the accepted reply | Nothing streams token by token; the reply appears whole after acceptance (ADR-008 as amended) |
| Companion can't reply (CR-01) | "Isla can't reply right now" (model down or switched off) or "I've reached today's limit for this plan" / "…for you" | Chat keeps working; no retry button for the cap (R-149, NFR-32) |
| Private-chat banner (CR-01) | "Only you see this" pinned at the top of S-49 | Always visible, including on desktop |

### Agent-run states (AG-UI)

Agent runs appear as a **run panel** in the screen that started them: S-15 (interpret a note), S-16 (propose a change, also from S-22 and from a chat mention), S-29 (extract stops), S-42 (link cases), S-43 (code a case), S-45 (draft a brief). Chat replies (S-48, S-49) and drafting by conversation (S-50) use a compact inline form of the panel: one line with the current step, then the accepted reply. The panel is driven only by typed events on the run stream (`GET /v1/runs/{id}/events`), never by model text (ADR-008, [docs/contracts/agui/](../contracts/agui/README.md)).

| Run state (`RunState.status`, AG-UI event) | What the panel shows | Actions |
|---|---|---|
| `created`, `admitted`, `queued` (`STATE_SNAPSHOT`) | "Starting…" with the task's plain name ("Looking for the smallest change to the café") | Cancel (requester only) |
| `running` (`RUN_STARTED`, `STEP_STARTED`/`STEP_FINISHED`) | Current step from the fixed step list, as a short checklist: "Finding nearby options", "Checking hours and travel", "Checking costs", "Choosing up to two" | Cancel |
| Tool activity (`TOOL_CALL_START` … `TOOL_CALL_RESULT`) | One line per step with a redacted result ("4 candidates found", "1 segment unverified") | — |
| `waiting` (`ACTIVITY_SNAPSHOT`, `isla.waiting`) | Why it is waiting (provider busy, capacity, switched off) and when it will retry | Cancel |
| `retrying` | "Trying again (1 of 2)" | Cancel |
| `verifying` | "Checking the result" | — |
| `accepted` (`CUSTOM isla.ui.render`, optional `TEXT_MESSAGE_*`, `RUN_FINISHED`) | The accepted typed components (OptionCard, ChangePreview, FitCheck, ExtractedStops, PlanCard, SuggestedCondition, MemorySuggestion, MemoryChips, …) and the accepted explanation; in a chat, the reply as a Companion message | The server-issued actions in the payload (R-44); chat text itself has none |
| Proposal blocked (`isla.proposal.blocked`) | "No option fits everyone's limits. The plan stays open." For the member whose limit blocks every option: "Revise my limit" | Revise own limit (that member only); close the plan (owner) |
| `budget_exhausted` (`RUN_ERROR`) | What is still available: the agreed plan, manual edits, deterministic options | No retry; explains the limit (R-121) |
| `stale_input` (`RUN_ERROR`) | "The plan changed while we were working" | Ask again on the latest revision |
| `provider_unavailable` (`RUN_ERROR`) | Degraded options or manual entry | Use them, or try later |
| `timeout`, `invalid_output`, `internal` (`RUN_ERROR`) | "That didn't work" with the request ID for `internal` | Retry |
| `policy_denied`, `kill_switch_active` (`RUN_ERROR`) | Plain reason; nothing to retry | — |
| `cancelled` | "Stopped" | Start again |
| Lost connection mid-run | "Reconnecting…"; on reconnect the snapshot restores the exact step | — |
| Invalid component payload | `Fallback`: readable facts and a link to the plan view; no actions (R-44) | Open the plan |

Time to the first run event is an SLO (≤ 2 s at p95, ADR-021; measured in OBSERVABILITY.md). Until it arrives the panel shows "Starting…", so nothing looks frozen.

### State matrix by screen

"—" means the state does not apply. *Shared* means the shared pattern as written above with no screen-specific content.

| Screen | Empty | Loading | Error (screen-specific) | Offline | Agent run |
|---|---|---|---|---|---|
| S-01 | "No guides match. Widen a filter or start from a blank idea" (R-15) | Card skeletons | Collection unavailable: show the curated list from cache if any, else retry | Shared | — |
| S-02 | — (a guide always has stops) | Server-rendered; images load after text | Withdrawn or private → S-03; Try this fails → retry keeps the same key (R-19) | Shared; read-only if already loaded | — |
| S-03 | — | — | — | Shared | — |
| S-04 | — | Shared | Submission fails → retry; never says whether the content was hidden for someone else | Shared | — |
| S-05 | — | "Sending your link…" | Link expired or used → "Send a new link"; wrong TOTP → retry with count | Shared | — |
| S-06 | "No guides yet. Start one" | List skeleton | Shared | Shared | — |
| S-07 | New draft: first stop field focused | Draft restored after refresh (R-03) | Autosave failed → "Not saved yet" with retry; nothing lost locally until saved | "Offline: changes are not being saved"; inputs stay editable but nothing is sent until reconnect and the author presses Save | — |
| S-08 | — | Preview skeleton | Publish blocked → list of reasons linked to fields (R-01, R-04) | Shared | — |
| S-09 | Activity: "No outings reported yet" (ADR-029) | Shared | Unpublish fails → retry; state unchanged | Shared | — |
| S-10 | No proposal: "Nothing proposed. Tap I'd go if… on a stop that doesn't work for you"; solo plan with no members: "Only you so far. Share when you're ready" | Text route first, then cards; unread count after | Plan changed → shared stale; proposal budget used up → notice with what remains (R-121) | Day mode only: cached read-only plan and chat; otherwise shared | Proposal card shows the run panel's current step |
| S-11 | "No active invites. Create one" | Shared | Revoke fails → retry; the invite stays listed as active until confirmed | Shared | — |
| S-12 | All fields empty and skippable | Shared | Save fails → retry; "not sure" never saved as zero | Shared | — |
| S-13 | — | Plan preview skeleton | Invite invalid → S-03; blocked user → "You can't join this plan"; under-18 → cannot join (R-90) | Shared | — |
| S-14 | — | Shared | Email send fails → copy link still available | Shared | — |
| S-15 | No condition yet: fields empty, "not sure" available | Shared | Save fails → retry; interpreted value never used before confirmation | Shared | Interpret note: run panel; abstains → "Couldn't tell. Enter the value yourself" |
| S-16 | Blocked: no feasible option (R-36) | Run panel | Shared stale; invalid payload → Fallback | Shared | Full run panel (table above) |
| S-17 | — | Shared | Stale → latest revision and fresh comparison (R-54); interrupted → outcome by request ID (R-58); expired grant → fresh grant, input kept (ADR-027) | Shared | — |
| S-18 | Only the owner so far: "No one has joined yet. Share the invite" | Shared | Remove fails → retry | Shared | — |
| S-19 | Only revision 1: "No changes yet" | Shared | Undo stale → shared | Shared | — |
| S-20 | Empty shortlist: "Save candidates from a proposal or search the catalogue" | Shared | Preview fails validation → reasons shown per stop; stale → shared | Shared | — |
| S-21 | — | Shared | Shared | Shared | — |
| S-22 | Plan not agreed yet: "No agreed plan yet" with the open proposal | Text route first; map tab lazy | Route lookup failed → segment "unverified", agreed plan kept (R-43); venue status unknown → marked | Cached read-only plan with revision and last refresh; map tab shows "Map isn't available offline" (ADR-026) | Find alternatives starts AS-02 → S-16 |
| S-23 | — | Shared | Save fails → retry; a second report supersedes, never duplicates (R-68) | Shared (cannot submit offline; nothing queued) | — |
| S-24 | — | Shared | Form token expired → neutral "This form is closed" | Shared | — |
| S-25 | — | Shared | Save fails → retry | Shared | — |
| S-26 | — | Preview skeleton | Publish blocked → reasons (e.g. a named member hasn't given permission: name hidden) | Shared | — |
| S-27 | — (only reachable when a correction exists) | Server-rendered | One route withdrawn → shows the remaining one and says one version is unavailable | Shared | — |
| S-28 | — | Shared | Link restricted or unreachable → "We couldn't read that link. Enter the stops yourself" (R-42) | Shared | Starts AS-03 → S-29 |
| S-29 | No stops found → manual entry | Run panel | Ambiguous names → choice list; unresolved stop → manual field | Shared | Extraction run panel |
| S-30 | "Nothing new" (no unread messages or mentions either) | Shared | Shared | Shared | — |
| S-31 | — | Shared | Consent change fails → retry; withdrawal confirmation names what happens next | Shared | — |
| S-32 | — | Shared | Shared | Shared | — |
| S-33 | "No plans yet. Explore guides or plan an outing" | List skeleton | Start a plan for this group fails → retry with the same key; group left → the action is gone | Shared | — |
| S-34 | "No open cases" | Shared | Action fails → retry; case unchanged | Shared | — |
| S-35 | "Everything is on" | Shared | Release without a remediation check → blocked with reason | Shared | — |
| S-36 | "No venues yet. Import the intake sheet" | Shared | Source without rights → flagged "not used in production" | Shared | — |
| S-37 | "No guides waiting for a check" | Shared | Publish without seed permission → blocked (R-18) | Shared | — |
| S-38 | New study: empty card | Shared | Freeze blocked → missing card fields listed; after freeze, edits become amendments | Shared | — |
| S-39 | "No eligible observations yet" / "Collection incomplete" / "0 of N" (R-111) | Shared | Consent filter unavailable → "Collection incomplete" with the gap (NFR-10) | Shared | — |
| S-40 | "No offers logged" | Shared | Offer before freeze → blocked (R-91) | Shared | — |
| S-41 | "Nothing to import" | Shared | No research permission → rejected with the reason (R-97); corrupt → quarantined with reason | Shared | — |
| S-42 | Filters match nothing → "No cases match" | Shared | Review queue full → linking waits (R-121) | Shared | Linking run panel |
| S-43 | — | Shared | Citation to withdrawn evidence → cannot approve (R-103) | Shared | Coding run panel |
| S-44 | No snapshot yet → "Freeze a snapshot to compute metrics" | Shared | Source failed → metric marked incomplete; cost per outing "undefined" at zero (R-120) | Shared | — |
| S-45 | No brief for this period → "Draft with the agent or write it" | Shared | Incomplete source → brief marked incomplete, names the source (R-109); study cap reached → agent drafting off, counts still shown (R-121) | Shared | Brief drafting run panel |
| S-46 | "No decisions recorded" | Shared | Save blocked without a contrary case or "none observed" (R-112) | Shared | — |
| S-47 | "No withdrawals" | Shared | A store fails to complete → stays open with the error | Shared | — |
| S-48 | "No messages yet. Say hello, or type @Isla to ask the Companion" | Latest 50 messages first; older on scroll | Send fails → "Not sent · Retry"; rate-limited → "Slow down a little"; access ended → read-only with the reason; posting switched off → "Chat is paused for this plan"; report fails → retry | Cached group messages read-only with "Offline · last refreshed <time>"; no composer; nothing queued | Mention: inline Companion row → reply; cap reached or can't reply → Companion message |
| S-49 | "Ask Isla anything about this plan. Only you see this" | Shared | Suggested condition fails validation → the reason ("not sure" is not zero); memory save refused → the reason (sensitive category); cap reached → Companion message | "You're offline" (private chat is never cached) | Every message starts a reply run: inline row → reply with any cards |
| S-50 | Empty draft: "Tell Isla where you'd like to go, and when" | Shared | Ambiguous place → choice in the draft list; unresolved → manual field; signed out → S-05 and back with the conversation kept | Shared (nothing cached) | Conversation reply run and extraction run (AS-11) |
| S-51 | — | Shared | Submission fails → retry; never says whether the message was hidden for others | Shared | — |
| S-52 | Memory off: what memory does and **Turn on**; no entries yet: "Nothing remembered yet. Isla will ask before saving anything" | List skeleton | Save refused → the reason (sensitive category, a money amount or a member's name in group memory); delete fails → retry, entry stays listed until confirmed | Shared | — |

## Accessibility

Target and verification: [ADR-027](../adr/ADR-027-accessibility-and-client-test-profile.md) (WCAG 2.2 AA, Q-15). How the screens meet it:

| Need | Screens | Design rule |
|---|---|---|
| Follow a route without a map (US-05, R-43) | S-02, S-10, S-16, S-22, S-27 | The ordered text route is the first content and holds every fact the map shows (order, times, transfer minutes, unverified segments). The map is a tab, has a text summary, and is skipped by keyboard with one Tab |
| Compare two options without seeing colour | S-16, S-17, S-27 | Changes are marked by words ("replaced", "+12 min", "₹520–600 per person") and icons with text, never by colour alone; the side-by-side layout becomes a list below 600 px |
| Answer by keyboard | S-13, S-15, S-17, S-23 | Every response is a native radio group or button; no swipe or long-press; the active revision is named in the accessible label ("Accept revision 5") |
| Reorder without dragging (R-59) | S-07, S-20 | Move up and Move down buttons on each stop, plus drag as an extra |
| Private values stay private on screen readers | S-15, S-16 | Fit labels are read only to their owner; nothing private is put in an `aria-live` region that a shared screen reader could announce later |
| Live updates without losing place | S-10, S-16, S-18 | One polite live region per screen ("2 of 5 answered"); focus never moves on stream events; errors and access ended use an assertive announcement |
| Forms with clear errors | S-05, S-07, S-12, S-15, S-24, S-38, S-41, S-46 | Labels always visible; errors in text next to the field and in a summary at the top that links to each field; focus moves to the summary |
| Time limits | S-17, S-05 | Expired action grants and magic links never lose input; the screen offers a fresh one |
| Images and media | S-02, S-07, S-08, S-26 | Photo alt text is required at upload; the link-preview card has a text equivalent |
| Narrow screens and zoom | All participant screens | Usable at 320 px and 200% zoom; targets ≥ 44 px for Try this, I'd go if…, Accept, Decline, Did you go? (ADR-027) |
| Read and write in a chat (CR-01) | S-48, S-49, S-50 | The message list is a `log` region; new messages are announced politely only while the chat has focus, and a mention of you is announced once; the composer is a labelled multi-line text field (Enter sends, Shift+Enter breaks a line, a visible Send button); the @mention picker is a keyboard combobox; each message's actions (edit, delete, report) are reachable by keyboard from the message; "Jump to first unread" is a button |
| Private chat and memory stay private (CR-01) | S-49, S-52 | The "Only you see this" banner is in the page heading's accessible name; suggested conditions and memory entries are never placed in a live region that a shared screen reader could repeat later; memory chips are text ("Used: Sunday mornings"), not icons |
| Staff consoles | S-34–S-47 | Tables with headers and sortable columns by keyboard; filters are forms, not drag interactions; agent candidates are labelled "candidate" in text, not only by style |

## Languages

- **English only in the pilot** (NFR-26, Q-14). One message catalogue, keyed by screen (`s16.option.fitsYourLimit`), so later languages are additive (ADR-033). No machine translation.
- **Fixed product words** come from the PRD and are used exactly: **Try this**, **I'd go if…**, **Plan the next one**, **Did you go?**, **What would you change for the next group?**, **Share**, **Publish**. CR-01 adds: **Chat**, **@Isla**, **Ask Isla privately**, **Only you see this**, **Plan an outing**, **Start a plan for this group**, **What Isla remembers**.
- **Money:** INR with the rupee sign and Indian digit grouping (₹1,00,000), formatted by `Intl` with `en-IN`; amounts and ranges come from the server already rounded (ADR-012) and ranges never hide a straddle. Historical spend always says when ("what I spent on 23 Nov 2026").
- **Time:** local times in Asia/Kolkata with the date ("Sun 7 Dec, 4:30 pm"); relative times only for freshness ("refreshed 3 min ago").
- **Tone:** plain and neutral. No pressure to explain a decline (R-50), no streaks (R-84); research messages say they are from the research team (R-84).

## Requirements → screens

Derived from the screen tables above; `check_ui_trace.py` fails if the two disagree. Pilot R-01–R-122 and R-137–R-155 (CR-01); travel R-123–R-136 have no screens (X-01).

<!-- trace:start -->
| R-xx | Requirement | Priority | Screens |
|---|---|---|---|
| R-01 | Publish an experience with its required fields | Must | S-07, S-08 |
| R-02 | Historical cost is distinct from a current estimate | Must | S-02, S-07 |
| R-03 | Drafts survive refresh | Must | S-06, S-07 |
| R-04 | Photo is optional and rights are confirmed | Must | S-07, S-08 |
| R-05 | Author preview shows exactly what readers will see | Must | S-08, S-26 |
| R-06 | Publication states | Must | S-03, S-06, S-08 |
| R-07 | Updating a published experience creates a new version | Must | S-06, S-08, S-09, S-19 |
| R-08 | Corrections flag affected plans for review | Should | S-10, S-30 |
| R-09 | Unpublishing revokes the public route and previews | Must | S-03, S-06, S-09 |
| R-10 | Share and Publish are distinct actions | Must | S-08, S-10, S-11 |
| R-11 | Inspect a guide before sign-up | Must | S-02 |
| R-12 | Curated local collection and direct links | Must | S-01 |
| R-13 | Reading alone creates no plan | Must | S-02 |
| R-14 | Neutral unavailable page | Must | S-03 |
| R-15 | No matching guides | Should | S-01 |
| R-16 | Content provenance labels; demo data excluded | Must | S-01, S-02, S-37 |
| R-17 | Editorial check before listing | Must | S-01, S-37 |
| R-18 | Creator permission is recorded for seeded guides | Must | S-37 |
| R-19 | Try this creates one private workspace pinned to a version | Must | S-02, S-05, S-10, S-27 |
| R-20 | Scoped invite links | Must | S-03, S-11, S-13 |
| R-21 | Lightweight guest join | Must | S-13 |
| R-22 | Guest access recovery | Must | S-13, S-14 |
| R-23 | Server-side roles | Must | S-10, S-18, S-20 |
| R-24 | Leaving a workspace | Must | S-18 |
| R-25 | Owner manages members and closes the workspace | Must | S-11, S-18, S-21 |
| R-26 | Closing a plan without an outing | Should | S-21 |
| R-27 | Capture outing constraints | Must | S-12, S-15 |
| R-28 | "I'd go if…" on a specific stop or time | Must | S-15, S-49 |
| R-29 | Private conditions stay private | Must | S-15 |
| R-30 | Reusable preferences kept separate from workspace values | Could | S-12, S-32, S-52 |
| R-31 | Smallest change first | Must | S-16 |
| R-32 | At most two feasible options | Must | S-16 |
| R-33 | Side-by-side comparison | Must | S-16 |
| R-34 | Feasibility validated in code | Must | S-16, S-36 |
| R-35 | Unknowns stay visible | Must | S-10, S-16, S-36 |
| R-36 | No feasible option leaves the plan open | Must | S-15, S-16 |
| R-37 | Guest checks their own fit privately | Must | S-16 |
| R-38 | Per-person cost arithmetic | Must | S-10, S-16 |
| R-39 | Grounded, sourced places with stable IDs | Must | S-16, S-29, S-36 |
| R-40 | Compare against approved budget and private limits | Must | S-16 |
| R-41 | Local shortlist | Should | S-20 |
| R-42 | Start from a pasted link or note | Must | S-28, S-29, S-50 |
| R-43 | Text route and external map links | Must | S-02, S-10, S-22 |
| R-44 | Typed Companion output and bound actions | Must | S-16, S-17, S-48, S-49 |
| R-45 | Response types bound to a revision | Must | S-17 |
| R-46 | Response progress | Must | S-10, S-18 |
| R-47 | Conditional interest never becomes an automatic yes | Must | S-15, S-17 |
| R-48 | Agreement rule | Must | S-17, S-18 |
| R-49 | No one answers for someone else | Must | S-17, S-18 |
| R-50 | Declines need no explanation | Must | S-17 |
| R-51 | Draft and approved values are visibly distinct | Must | S-10, S-16 |
| R-52 | Change preview | Must | S-17, S-20 |
| R-53 | Atomic, idempotent commits against the current revision | Must | S-17 |
| R-54 | Stale edits cannot overwrite | Must | S-17, S-20 |
| R-55 | Material changes need reacceptance | Must | S-17, S-20, S-30 |
| R-56 | Undo by compensating revision | Should | S-19 |
| R-57 | Revision and decision history | Must | S-19 |
| R-58 | Recovery after an interrupted confirm | Must | S-17 |
| R-59 | Basic stop edits with a keyboard equivalent | Should | S-20 |
| R-60 | Day view of the approved plan | Must | S-22 |
| R-61 | Offline cached plan is read-only | Must | S-22 |
| R-62 | Closed or unknown venue on the day | Must | S-16, S-22, S-36 |
| R-63 | No bookings, availability guarantees or payment | Must | S-01, S-02, S-10, S-22 |
| R-64 | "Did you go?" | Must | S-23 |
| R-65 | Partial attendance by stop | Must | S-23 |
| R-66 | Did you try the changed stop? | Must | S-23 |
| R-67 | One reminder; silence is unknown; reports are private | Must | S-23 |
| R-68 | Outcome reconciliation | Must | S-44 |
| R-69 | Private memory and actual spend | Could | S-23 |
| R-70 | Ask what would change for the next group | Must | S-23, S-25 |
| R-71 | A correction attaches to the original stop | Must | S-25, S-26 |
| R-72 | Correction preview and exclusions | Must | S-26 |
| R-73 | Leaving without publishing | Must | S-25 |
| R-74 | Choose either route | Must | S-02, S-27 |
| R-75 | Separate permission to name or show a participant | Must | S-25, S-26, S-31 |
| R-76 | Moderators remove withdrawn personal material from derived views | Must | S-09, S-34 |
| R-77 | Plan the next one | Must | S-05, S-28, S-29, S-33 |
| R-78 | Nothing carries over except an attribution reference | Must | S-28, S-33, S-40 |
| R-79 | Report content into moderation | Must | S-02, S-04, S-34 |
| R-80 | Hide content exposing personal details pending triage | Must | S-03, S-04, S-34 |
| R-81 | Unpublish, revoke and block | Must | S-03, S-13, S-34, S-35 |
| R-82 | Operational kill switch | Should | S-35 |
| R-83 | In-product first; external only with opt-in and a reason | Must | S-11, S-30, S-32 |
| R-84 | Notification hygiene | Must | S-30, S-32 |
| R-85 | Creators cannot see who tried their post | Must | S-06, S-09 |
| R-86 | Creators see consent-safe evidence their guide helped | Should | S-06, S-09 |
| R-87 | Separate consents | Must | S-13, S-23, S-24, S-31, S-52 |
| R-88 | Declining research keeps the full social experience | Must | S-23, S-31 |
| R-89 | Research withdrawal | Must | S-31, S-47 |
| R-90 | Adults only | Must | S-13, S-24, S-31 |
| R-91 | Study setup and freeze | Must | S-38 |
| R-92 | Crossover assignment per group | Must | S-10, S-38, S-40 |
| R-93 | Control-arm outcome form and comparable effort questions | Must | S-24, S-40 |
| R-94 | Operator intervention log | Must | S-40 |
| R-95 | Initiation labels | Must | S-38, S-40 |
| R-96 | Recruitment and membership records | Must | S-38, S-39 |
| R-97 | Consent-checked intake | Must | S-41 |
| R-98 | Normalization | Must | S-41 |
| R-99 | Case reconstruction | Must | S-42, S-43 |
| R-100 | Qualitative coding with the versioned codebook | Must | S-43 |
| R-101 | Deterministic metric queries | Must | S-44 |
| R-102 | Triangulation | Must | S-42, S-43 |
| R-103 | Research record states | Must | S-41, S-42, S-43 |
| R-104 | Corrections and withdrawals propagate | Must | S-43, S-45, S-47 |
| R-105 | Reproducibility record | Must | S-44, S-45 |
| R-106 | Research runtime permissions | Must | No screen: Enforced by the research tool gateway and database grants (ADR-010, ADR-016); visible only as denied calls in traces |
| R-107 | Agent-drafted synthesis | Should | S-45 |
| R-108 | Human review of cases and claims | Must | S-43, S-45 |
| R-109 | Weekly brief from a frozen snapshot | Must | S-45 |
| R-110 | Required brief contents | Must | S-45 |
| R-111 | Research interface | Must | S-39, S-42, S-43 |
| R-112 | Decision log | Must | S-46 |
| R-113 | Case intake form | Must | S-41 |
| R-114 | Event envelope | Must | No screen: Server-side analytics shape (ADR-011) |
| R-115 | Pilot event families at authoritative triggers | Must | No screen: Server-side; the render beacons are sent by S-02, S-16 and S-27 without any visible control |
| R-116 | Exposure to a correction | Must | S-27, S-44 |
| R-117 | Acquisition attribution without fingerprinting | Must | No screen: A first-party cookie set by the server; disclosed in the notice on S-13 and S-31, with no control of its own |
| R-118 | Metric calendar | Must | S-44 |
| R-119 | Small-cohort suppression | Must | S-39, S-44 |
| R-120 | Usage metering and cost attribution | Must | S-44 |
| R-121 | Spend and review-capacity caps | Must | S-10, S-16, S-38, S-39, S-45 |
| R-122 | Show usage before expensive work | Could | S-10, S-16 |
| R-137 | Group chat per plan | Must | S-10, S-18, S-22, S-48 |
| R-138 | Chat access follows membership | Must | S-48 |
| R-139 | Plan events in the chat | Must | S-48 |
| R-140 | Private Companion chat | Must | S-15, S-49 |
| R-141 | Private stays private | Must | S-49 |
| R-142 | Companion in the group chat | Must | S-16, S-48 |
| R-143 | What the Companion reads | Must | S-48 |
| R-144 | Solo planning | Must | S-33, S-50 |
| R-145 | Unread and notifications | Should | S-10, S-30, S-32, S-33, S-48 |
| R-146 | Report a message | Must | S-34, S-48, S-51 |
| R-147 | Message retention and erasure | Must | S-31, S-48 |
| R-148 | Messages are not research data | Must | No screen: Enforced by grants and the content-free analytics schema (ADR-010, ADR-011 as amended); stated to people on S-31 and in the notice, with no control of its own |
| R-149 | Conversation usage caps | Must | S-48, S-49 |
| R-150 | Personal memory | Must | S-49, S-50, S-52 |
| R-151 | Groups and group memory | Must | S-33, S-52 |
| R-152 | Confirm before remembering | Must | S-49, S-52 |
| R-153 | What Isla remembers | Must | S-52 |
| R-154 | Memory in context | Must | S-16, S-48, S-49 |
| R-155 | Memory boundaries | Must | S-52 |
<!-- trace:end -->
