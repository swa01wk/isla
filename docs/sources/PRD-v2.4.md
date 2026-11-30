**Version 2.4 · 30 November 2026 · MVP scope and pilot requirements**

Isla helps friends act on an experience someone has already tried. When one stop, time or cost keeps a group from saying yes, a guest can flag it privately and the Isla Companion can propose the smallest feasible change. After the outing, a participant can publish the specific change that worked. The next group can choose the original route or try that firsthand version. The same Companion and Trip Workspace also support solo and multi-day planning from scratch.

**MVP decision.** Launch Isla as a mobile web link for the person who organizes weekend outings for an existing Bengaluru friend group. Start with two- or three-stop afternoons in Indiranagar, such as a bookstore, café and walk. A creator supplies a route they have tried. The organizer shares it in WhatsApp, a guest privately flags the stop that makes it hard to join, and the Companion proposes the smallest workable change. The group can then agree and go. Start with one real route on two phones, then run the eight-group field pilot after the discovery gate. Indiranagar is a choice to concentrate the first test. The pilot will establish whether the audience returns.

# Product purpose and scope

**What people share.** An experience is a firsthand account with enough detail for another person to repeat it. A photo of a café becomes useful when the author adds when they went, what it cost, how it fitted into their afternoon and the one thing they would change. The main action is **Try this**. Someone who has never joined Isla can inspect the experience before deciding whether to participate.

**Why people come back.** A reader gets an idea they trust, an organizer gets help reaching agreement, and a creator can see that somebody tried their recommendation. A group can return to an approved plan during an outing and later draw on its own history. Whether these motives produce voluntary repeat use is a product hypothesis. The internal research agent examines consented cases and outcomes and submits a brief for human review.

**Entry points by release.** The Bengaluru pilot opens on the specific outing a friend shared. A returning guest can start a fresh local idea with **Plan the next one**. The full travel product adds a general trip-planning entry point. **Try this** starts a private Trip Workspace from a snapshot of a published experience. In the travel release, **Plan a trip** starts the same kind of workspace from a destination, constraints, a saved place or a blank idea. Each workspace has one canonical itinerary and one revision history. A member can keep the entire journey private. Publishing requires choosing what to share, previewing it and confirming the audience.

## Release scope

| Stage | People and deliverable | Decision supported |
| - | - | - |
| Discovery | Product team and invited adults. Use structured case intake, consent, a human review queue and a research brief. Manual collection is sufficient to start. | Does a specific recurring barrier justify a consumer intervention? |
| Local social pilot | Bengaluru creators and existing groups. Ship creator links, a private “I’d go if…” response, up to two feasible changes, revision-specific agreement, attendance follow-up, a dated correction on a stop and “Plan the next one” for guests. | Do people complete more outings or reduce organizer effort? Do guests initiate, and do experiences travel between groups? |
| Travel MVP | Solo and group travelers. Add destination intake, research board, multi-day scheduling, maps, budget, group proposals and bounded travel alerts. Start with a five-day Bali proof of concept. | Can travelers reliably reach and use an approved itinerary across several days? Which planning capabilities deserve production investment? |
| Expansion | Groups and creators with demonstrated repeat use. Consider follows, saved collections, richer discovery, preparation, post-trip memories and paid tools. External fulfilment has a separate operational decision. | Is there ongoing demand, creator supply and an economically supportable outcome? |

**How to use the requirements.** P01–P12 describe social behavior and its acceptance criteria. T01–T18 specify the travel workflow and what the local pilot reuses. R01–R12 specify the internal evidence workflow. Proposed release tests identify what an engineer, designer or operator must be able to demonstrate. A local plan can be completed without implementing the full travel roadmap.

## The experience lifecycle

| Stage | Person’s action | What persists |
| - | - | - |
| Discover | Open a creator’s link, browse a curated local collection, import an idea or describe a trip. | Creator and source version, or a private candidate with provenance. |
| Decide | Compare places or experiences, invite people, contribute private constraints and resolve disputed choices. | Shortlist, member responses and a policy for approving the chosen version. |
| Plan | Select, arrange, price and validate stops. Review feasible alternatives and approve one. | Days, places, routes, budget assumptions, approvals and revision. |
| Organise | Check unresolved decisions, required reservations, reminders and readiness. | Tasks and accountable members. Reservation references are distinguished from ideas. |
| Travel | Open the last approved plan and resolve a closure, changed time or weather impact. | Affected item, source timestamp, alternatives and the accepted change. |
| Track | Record what actually happened and any voluntary corrections to duration or cost. | Attendance evidence, estimates and self-reported actuals stored separately. |
| Remember and share | Keep a private memory or publish a version somebody else can use. | Author-reviewed public fields, original credit and the new author’s changes. |

# Product hypotheses and alternatives

| Question | Evidence for the hypothesis | Contrary evidence or rival explanation | Decision |
| - | - | - | - |
| Q1. Do intended outings regularly stall? | Independent groups recall specific proposals, genuine interest, an identifiable obstacle and no follow-through by the intended date. | A reel was shared as entertainment; interest faded; the group preferred staying home; the outing already happened elsewhere. | Choose the recurring obstacle. Do not assume it is logistics. |
| Q2. Does adapting and coordinating a plan change behavior? | Comparable opportunities result in more corroborated outings with Isla, or substantially less organizer effort at similar completion. | One charismatic organizer, favorable weather, unequal founder reminders, or more appealing original content explains the difference. | Continue, simplify to a coordination tool, or redesign the intervention. |
| Q3. Does a completed experience generate another? | Participants initiate another plan, contribute a useful version, or another group actually tries it without founder prompting. | People like the post but never act; organizers do all the work; the next outing happens entirely outside Isla. | Distinguish repeat utility, content creation and cross-group growth. |

**What the group can already do.** Weekend turns a travel video into mapped places and lets friends respond from a browser. WhatsApp Events supports invitations and RSVPs in the group’s existing channel. Together these are a practical baseline for starting a plan. During each pilot case, ask what the organizer still had to do after sharing the link. [Weekend](https://weekendtrips.app/) · [WhatsApp Events](https://about.fb.com/news/2026/11/whatsapp-events-brings-people-together-beyond-the-group-chat/)

**Where Isla has to earn a second use.** Stippl lets people plan from published trips, Mindtrip combines creator guides with group planning, and Goyondo reconciles dates, destination choices and budgets. Isla’s hypothesis is that a specific change to a local outing can help the first group attend and, once tried and shared, help a second group choose a workable route. Test both outcomes independently. [Stippl](https://www.stippl.io/social-travel-platform) · [Mindtrip](https://resources.mindtrip.ai/travelers/help/traveler-faqs) · [Goyondo Group Harmony](https://goyondo.run/group-harmony) · [Isla market assessment](https://chatgpt.com/library?file_id=libfile_d98a92728e2c819188d972c8dd6fd6ef\&account_id=personal)

Other substitutes to record when participants use them include shared calendars, event discovery and group assistants. [Howbout](https://howbout.app/groups) · [Pie](https://getpie.app/) · [Partiful](https://help.partiful.com/en-us/articles/15525568-what-is-the-partiful-explore-page) · [Alfi](https://www.text.ai/faq) · [Intent](https://intent.you/manifesto)

## Value for the first user and the next group

| Participant | Immediate value | Acquisition or return behavior to observe |
| - | - | - |
| Reader with no Isla contacts | See a complete example, duration, route, costs and author tip in a browser. | Starts a private attempt or intentionally saves a guide. Distinguish browsing from intent. |
| Organizer with an existing chat group | Send one invitation with an actionable proposal and collect responses about that version. | A guest opens the link and contributes a constraint or decision. The existing chat can remain the distribution channel. |
| Guest | See what the group is deciding, respond privately and take the agreed plan along. | Starts an outing with the same or another group without the founder asking. |
| Creator | Share a useful guide and receive credit for versions people publish. | Publishes again after seeing consent-safe evidence that the original helped someone. |
| Returning group | Reuse agreed preferences, prior corrections and familiar creators when members permit it. | Completes a second outing and contributes corrections that help a different group. |

A potential network effect appears when a real group’s published correction makes a guide more useful to a later group. Count these chains separately from invitations within the same outing. For example, six people opening one invite is one group’s coordination activity. A participant taking an attributed version to another group that goes is evidence of distribution beyond that group.

**Travel hypothesis.** A person with an incomplete idea can reach a feasible, approved, revisable itinerary while the map, budget and group view agree. Test technical feasibility with the Bali scenario. Test user demand separately by observing real travelers returning to their workspace, proposing changes and using it on the trip. A successful demonstration answers the engineering question only.

# People and user stories

| Person and scope | User story | How the person can tell it worked |
| - | - | - |
| Local creator · pilot · P01, P02, P10 | Friends keep asking about my Sunday route. I want to publish the stops, what I spent that day and one practical tip while the visit is fresh. | I can preview the public route, correct a stop, choose an audience and share one link. A published adaptation credits the version it came from. |
| First-time reader · pilot · P02, P03 | Someone sent me a walk. Before I involve friends, I want to know how long it takes, when the author tried it and whether the cost is realistic for us. | I can inspect the guide before signing up. **Try this** starts a private plan pinned to the version I chose. Reading alone creates no plan. |
| Organizer · pilot · P03, P05–P07 | Most of us like the afternoon except for one stop. I want two workable choices at most so we can settle the question in the chat we already use. | I can see what each choice changes, who has answered and which conditions remain. Agreement records the organizer and at least one other explicit yes to the same revision under the proposed pilot rule. |
| Invited guest · pilot · P04–P07 | I’d join if we could spend less on the café. I want Isla to consider my ceiling without making me explain my finances to the group. | I can attach a private condition to the café, see whether the revision fits and accept or decline it myself. The group sees the proposed stop and public estimates. |
| Guest using a keyboard · pilot · P08, P12, T08 | I want to compare the stops and answer the invitation without operating a map or dragging cards. | I can follow the route in an ordered text list, reach the response controls, identify the active revision and submit a decision using the keyboard. |
| Day-of attendee · pilot · P08, P09 | On the way to the meeting point, I want to check which version we agreed to. Afterwards I want to say which part I actually joined. | I can find the next stop and the last refresh. I can report partial attendance privately, even if others completed the route. |
| Participant choosing privacy · pilot · P09, P10, R02, R11 | I want to go with my friends while choosing whether my account of the outing can be used for research or shared publicly. | I can use the outing after declining research. Skipping publication leaves it private. If I later withdraw research permission, affected study evidence follows the removal workflow. |
| Firsthand contributor · pilot · P09, P10, T17 | We tried a closer café. I want to tell the next group exactly which stop we changed and leave the rest of our afternoon private. | I select the stop, record the date tried, check the source credit and preview exactly what will be public. I can leave without publishing. |
| Organizer of a second group · pilot · P02, P03, P09, P10 | I want to compare the original walk with the version another group actually tried so I can decide which suits my friends. | I can inspect the specific correction, pick either route and create a fresh private plan. After going, I can report whether we actually tried that changed stop. |
| Former guest becoming organizer · pilot · P03, P11 | This time I have my own idea. I want to reopen our last outing, start a different one and decide whom to invite. | **Plan the next one** creates a workspace I own and a fresh invite. Previous votes, members, private limits and research permissions stay with the previous outing. |
| Solo traveler · travel MVP · T01, T04–T12, T16 | I have five days and a flexible budget. I want help picking an area and building an itinerary I can follow on my own. | I can inspect the sources and uncertain costs, approve a feasible day myself, then change a stop and see the same revision on the map, timeline and budget. |
| Group trip owner · travel MVP · T09–T15 | Four of us want different things from Bali. I want everyone heard and one itinerary we can rely on, including a meal we already agreed to keep. | I can see alternatives, affected members and the approval rule. A confirmed change preserves the locked meal and updates the shared itinerary once. |
| Co-planner · travel MVP · T11–T14, T18 | A friend edited the itinerary while I was comparing restaurants. I want to see what changed before I submit my suggestion. | I can review the latest revision, compare my change again and submit it under the group’s approval rule. Retrying a confirmed action applies it once. |
| Invited viewer · travel MVP · T13, T16 | I only need to know where to meet everyone. I want the approved details without seeing the group’s private discussion. | My link shows the approved information shared with my role. A revoked link stops granting access, including to an old edit screen. |
| Research operator · internal · R02–R07, R09–R12 | Two people describe the same outing differently. I want to preserve both accounts, inspect their sources and correct the case if new evidence arrives. | I can keep one disputed case, record a review reason and regenerate the affected brief. A withdrawn source is removed from reader access. |
| Product lead · internal · R06–R10, R12 | Before funding the next pilot, I want to know whether Isla helped friends go, saved organizer time or helped a different group reuse a correction. | I can inspect the ordinary-chat comparison, counts, unknown outcomes and contrary cases, then record a decision and what evidence would reopen it. |

# Publishing and group participation

**A Bengaluru Sunday.** A creator shares a bookstore, café and sunset walk that cost them ₹800 per person. A reader taps **Try this** and sends the private plan to friends. A guest selects **I’d go if…** on the café and privately enters a ₹620 ceiling for the outing. Isla keeps the bookstore and walk, suggests a closer café and shows the group an estimated ₹520–600 total per person and 20 minutes less travel. Only the guest sees their ceiling. The organizer and the guest explicitly accept the same revision. After Sunday, two people independently report going. One publishes a dated note on the café stop explaining which substitution they actually tried. Another group can choose that version. The guest later reopens the outing, taps **Plan the next one** and shares a different idea in the chat. Costs and times are illustrative.

| ID | Capability and priority | Behavior and acceptance |
| - | - | - |
| P01 | Publish an experience · pilot | Capture title, city, ordered stops, rough duration, spend per person, currency, visit date, one first-hand tip and visibility. Photo optional; author confirms rights and may preview. Historical cost is explicitly distinct from current estimate. Missing required detail blocks publish with an inline explanation; draft survives refresh. |
| P02 | Discover and inspect · pilot | Start with curated local examples and creator links. Public landing page shows author, attribution, dates, duration, price assumptions, accessibility unknowns and Try this before sign-up. A removed or private post shows a neutral unavailable page without cached personal details. |
| P03 | Start and share · pilot | Try creates a private workspace referencing an immutable source version. Allow lightweight guest response after consent to join; use a scoped session for subsequent edits. No contact upload. Invite link can expire or be revoked; unauthorized viewers see neither roster nor responses. |
| P04 | Capture constraints · pilot | Collect date window, group size, starting area, time available, maximum spend and optional needs. Each field may be skipped unless essential for feasibility. Distinguish hard limits from preferences and “not sure” from zero. A guest can select **I’d go if…** on a specific stop or time, enter a condition privately, or skip the condition. Bind the response to the item and proposal revision. Use coarse areas and keep notes private. |
| P05 | Build a proposal · pilot | Produce at most two feasible options with ordered stops, estimated cost range, route time, assumptions and source freshness. For a blocked plan, first evaluate a time change, substitution or removal that keeps the rest of the route intact. Show the original and alternative stop or time, estimated per-person spend and travel minutes side by side. Explain unknowns. If no option fits the hard limits, leave the plan open. Only the member who supplied a private limit can change it. |
| P06 | Decide · pilot | Members can accept, decline, suggest a change or mark conditional interest. Show response counts against eligible invitees and outstanding conditions. Satisfying a condition asks the guest to confirm the proposed revision. Their conditional response never becomes an automatic yes. Show the group only the authorized plan and its implications. Organizer cannot mark others as attending. Proposed agreement rule: organizer approval plus one other explicit yes to the same revision. Others remain unconfirmed. |
| P07 | Revise · pilot | Preview additions/removals, times, travel and cost impact. Commit only against current revision with an idempotency key. On stale edit, compare against latest and request reconfirmation. Changes to time, place or price require affected members to reaccept; spelling corrections do not. |
| P08 | Day-of use · pilot | Show last approved plan on mobile, timestamp and external map links. If reopening a cached plan offline, show read-only status and last refresh. Mark closed/unknown venues, offer alternatives and preserve original until accepted. No availability guarantees, bookings or payment. |
| P09 | Record outcome · pilot | After scheduled end, ask independently “Did you go?” with yes, partly, no, prefer not to say. Optional change or reason. When using a published correction, ask whether they tried the changed stop or step, with yes, no and skip available. One neutral reminder maximum under the pilot protocol; silence stays unknown. Do not expose individual reports or collect GPS proof. |
| P10 | Share a version · pilot | After a reported attempt, optionally ask “What would you change for the next group?” Attach the firsthand correction to the original stop, with date tried and the change actually made. Preview public fields and attribution before publishing. Exclude the roster, private conditions, precise home locations and research notes. A new reader can inspect and choose either published route. A private completion still counts. |
| P11 | Guest starts another outing · pilot | **Plan the next one** is available when a guest reopens the prior outing. They can paste a fresh idea, create a private workspace they own and share a new invitation themselves. Prior rosters, votes, private limits and research consent do not transfer. Saved collections, follows, browsable group history and personalized discovery are later features contingent on voluntary repeat use. |
| P12 | Trust and accessibility · pilot | Report, unpublish, revoke links and block abusive users. Hide reported content pending triage when it exposes personal details. Provide keyboard-accessible forms, visible focus, labeled errors, text alternatives to maps/images and a usable narrow-screen layout. |

**Notification policy.** In-product updates first. External notifications require opt-in to the channel and a clear reason: personal invitation, material change or outcome request. Suppress duplicates, respect quiet hours and opt-outs, and distinguish human invitations from researcher reminders. A creator cannot retrieve the names of private groups that tried a post. No streaks, pressure to explain a decline or automatic social posting.

## Discovery and attribution rules

**Supply at launch.** Recruit up to five local creators for examples they actually tried. An editor checks that a stranger can understand the sequence, approximate cost, duration, author tip and any uncertain details. Seed permissioned Indiranagar routes for small groups. Use dates, approximate per-person spend, typical duration and a practical firsthand tip to select comparable outings. Label accounts, observed visits and illustrative demo data distinctly. Exclude demo content from outcome metrics.

**Discovery at pilot scale.** Show a small curated collection and direct links, with city, duration, budget assumptions, accessibility information and most recent visit date. A user can read a guide in full before creating a workspace. When a query has no suitable matches, offer to widen a filter or start from a blank idea. After retention is demonstrated, test creator follows, saves and recommendations based on interests users explicitly supplied. Compare eligible completed attempts per exposed group alongside saves and hides.

**Attribution.** Show the original author, source version, adapting author, date tried and a concise “what we changed” field on a published version. A saved plan pins its source snapshot. Corrections to a public guide can flag affected plans for review. Unpublishing revokes the public route and previews. Treat a private plan’s own agreed facts independently from the right to display withdrawn photos, quotes or personal information. Moderators can remove such material from derived views. Get separate permission before naming a participant or showing their image.

**Publication states.** Draft is author-only. Preview shows exactly what readers will see, including the cover photo and link preview. Publishing exposes the selected fields to the chosen audience. Reported content enters moderation with a case ID and decision history. Withdrawn content yields a neutral unavailable state. The share button in a private workspace creates a scoped group invite. The publish button always opens the public preview. These actions need distinct labels and access checks.

**Journeys that end without an outing.** A user who only saves an idea is a browser. A group that declines both options can leave a reason or simply close the plan. An outing rescheduled beyond the study window is pending, not failed. Cancelling a workspace stops future prompts except an explicitly agreed research follow-up. A participant who leaves loses workspace access; their private constraints are removed from future proposals. Recompute feasibility without retroactively rewriting the approved history.

# Travel planning requirements

A Trip Workspace can represent an afternoon, a road trip or several days abroad. Its depth grows with the plan. A local user can proceed with a route and a time window. A multi-day traveler also needs dates, day boundaries, transit, pace, accommodation area and a budget for the whole group. In the tables, **Both** means the requirement applies to the local pilot and the travel MVP. Other labels give the minimum local implementation and the fuller travel capability.

## Intake and grounded discovery

| ID and release | Required behavior | Acceptance example |
| - | - | - |
| T01 · Both | Accept an experience snapshot, a guided form or a natural-language request. Create a private workspace with destination or candidate region, origin if relevant, dates or flexibility, party size, currency, budget basis, interests and pace. Ask only for information needed for the next decision. | “Five affordable days in Bali for four” creates a draft with destination, duration and group size. The Companion asks for dates, origin and whether the amount is per person or total. The user can explore while dates remain open. |
| T02 · Both | Store reusable personal preferences separately from trip overrides, member constraints and public profile details. Distinguish must-do items, exclusions, access requirements, preferences and unanswered questions. Solo, couple, honeymoon, family, luxury, backpacking and road-trip styles adjust defaults that users can inspect. | A user who prefers a relaxed pace can choose a busy day on this trip without changing their profile. A private dietary preference can filter options without revealing which member supplied it. |
| T03 · Pilot links, travel MVP imports | Accept user-supplied inspiration from a link or note. Expand to articles, permitted social/video links, screenshots, itinerary PDFs and spreadsheets through format-specific adapters. Extract candidates into the research board with a source, extraction status and attribution. | A screenshot with two similarly named cafés prompts locality disambiguation. An unavailable or restricted link yields a manual entry path. Importing never creates a confirmed reservation or publishes another person’s media. |
| T04 · Both | Resolve destinations, areas, stays, activities, attractions and restaurants to distinct entities. Show why each fits, indicative cost, source and retrieval time. Summarize recurring review themes with attribution when licensed. Explain the concrete preferences inferred from a mood. | Two sources about the same place resolve to one candidate with two source records. Unknown hours display as unknown. The user can accept or revise “relaxed” as a later start and fewer transfers. |
| T05 · Local shortlist, full travel board | Save, compare, dismiss and comment on candidates. Keep research-board items separate from scheduled stops. Use the same place ID in a comparison, map marker and itinerary item. | A group compares two stay areas, saves both and votes for one. The other remains on the board. A recommendation remains traceable if its rank later changes. |

## Itinerary maps and budget

| ID and release | Required behavior | Acceptance example |
| - | - | - |
| T06 · Both | Build a draft itinerary from chosen candidates with local date, start/end or time window, duration, transit, cost range, assumptions and source. Cluster geographically and reflect preferred pace and rest time. | A stop whose visit plus travel exceeds the group’s available afternoon requires a shorter route or explicit change of window. |
| T07 · Both | Validate opening windows, elapsed duration, route direction, overlaps, buffers, accessibility constraints and locked items using structured services. Resolve local timezone and day-boundary changes. Indicate whether the proposal is feasible, provisional or blocked and explain why. | A venue closes at 17:00 and the earliest arrival is 16:40 for a 60-minute visit. Highlight the 40-minute shortfall. A missing opening window yields a provisional result. |
| T08 · Pilot map links, travel MVP interactive map | Show ordered stops per day, linked markers, previous-to-next segments, estimated transfer time and available transport modes. Carry route provider and retrieval time. Offer a text sequence with equivalent information. | Choosing transit instead of a car recalculates downstream arrival times. A failed route lookup leaves a visible unverified segment and preserves the last approved revision. |
| T09 · Local total, full travel breakdown | Budget Buddy calculates per-item, category, day, whole-trip and per-person ranges. Store amount, currency, estimate basis, quantity and included travelers. Distinguish shared from individual charges and source from current estimate. Record any conversion rate, source and date. | Illustrative INR calculation for four travelers: ₹1,600 shared transport plus four ₹300 admissions totals ₹2,800 or ₹700 each. If a fee is unknown, disclose that the subtotal may increase. Reprice when party size changes. |
| T10 · Both | Compare estimated totals with the approved budget and protected private limits. Offer cheaper replacements with time, distance and experience trade-offs. Respect locks and explain which amounts are uncertain. | A range that straddles the cap is shown as uncertain. Only a confirmed replacement changes the approved plan and budget. Estimated, reserved and actually spent amounts are distinct statuses. |
| T11 · Basic local revisions, full travel editor | Support move, replace, insert, remove, reorder, lock and annotate a stop. Accept chat instructions, direct manipulation and a keyboard equivalent. Replan just the affected day and adjacent transfers. | “Move the temple to tomorrow and add lunch nearby” resolves the intended place or asks which one. All unrelated days and locked activities retain their positions. |
| T12 · Both | Show old and proposed times, route and budget changes, affected members, sourced assumptions and the policy for approval. Reject stale proposals and offer rebase. Apply each accepted plan mutation atomically and support undo by a new validated revision. | Accepting one proposal twice produces one commit. If another member changed the day first, the stale client sees the latest revision and a fresh comparison. It cannot overwrite the other member’s work. |

## Group coordination and day of travel

| ID and release | Required behavior | Acceptance example |
| - | - | - |
| T13 · Both | Use scoped invitations and trip roles for comments, preferences, suggestions, votes and edits. Members join the existing itinerary. Invite expiry, guest-session recovery, role changes and access revocation are handled server-side. | An invited viewer can read the approved plan. A viewer attempting a direct mutation receives a permission error even if an old client still displays an edit control. Leaving clears future access and notifications. |
| T14 · Both | Classify discussion as comment, suggested change or decision. Surface eligible voters, proposal version, unresolved conditions, tie or abstention and decision rule. Record the actual approvals and publish the result in activity history. | A poll favoring a coastal stay does not itself move a hotel or spend money. When trip policy authorizes the change, the organizer sees its itinerary impact and confirms it. Solo mode uses owner approval. |
| T15 · Pilot on demand, travel MVP bounded monitoring | Trip Watcher checks unresolved decisions, opening-hour conflicts, weather, overloaded days, missing required reservations and budget breaches. Tie every issue to a stop, evidence, severity, freshness and suggested action. | If the same closure is observed on three checks, show one current alert. Dismiss, snooze or request alternatives. A resolved or obsolete issue closes when its triggering condition clears. |
| T16 · Local mobile view, fuller travel MVP | Provide a day timeline, route and last approved revision during travel. Show open tasks and relevant documents only to permitted members. Optional basic preparation checklist in the travel MVP when capacity permits. | A traveler can find the next stop, time and last refresh with one hand. An offline cached itinerary is read-only. More extensive offline maps and synchronization are expansion work. |
| T17 · Both | Track a human-reported outcome with visibility controls. Keep private memories and voluntary actual-spend notes distinct from public experience content. A publication starts with the author’s selected stops and firsthand corrections. | A trip includes a private booking reference. The public preview includes the author’s suggested walking route and their tip but omits booking references, private notes and the identities of other members by default. |
| T18 · Both | Maintain a readable revision history within authorized views, source freshness and audit records. Recovery and rollback must preserve permissions and avoid duplicate notifications. | After interruption during a confirmed edit, the client retrieves the outcome by request ID. All views show either the previous revision or the complete new revision. A retry never applies the cost twice. |

# Participant journeys and screens

**From an existing experience.** A reader chooses the creator’s route or a published firsthand version, taps **Try this** and shares a private invite. A guest can select the exact stop or time that blocks them. The group compares the proposed change and confirms the revision. After going, a participant can publish a dated correction against that stop or keep it private. The original experience remains reachable. A returning guest can start a different outing from the old link and decide whom to invite.

**From a blank travel idea.** On Home choose Plan a trip, provide as much as is known, and explore areas before finalizing dates. Save candidates, compare stays, assign stops to days and inspect the map. Invite members before or after the first draft. A vote can reopen research. A locked booking remains fixed through subsequent edits. After return, the traveler can keep the itinerary private, add a personal reflection or publish an experience that credits its sources.

## Bengaluru pilot journeys

The people and situations below are illustrative. Each journey ends at a different observable outcome, from reading a guide to another group actually using it.

**A creator publishes a route and a reader decides whether to try it.** Ananya has walked a bookstore–café–lake route and friends keep asking for the details. She drafts the stops in order, adds the visit date, actual spend and a tip about the café, then inspects the public preview. If a required detail is missing, Isla saves the draft and takes her back to that field. Once she publishes, Dev opens the link in his browser and checks the route and its age. He can leave after reading or tap **Try this** and share a private invitation. Ananya’s published guide and Dev’s private outing now have separate owners. **What to observe.** record the public view and committed workspace creation separately. **Related requirements** P01–P03.

**An organizer and a guest fix the stop that prevents agreement.** Dev shares the outing with his usual group. Leela likes the bookstore and lake but the café puts the afternoon over her budget. She opens the invitation, selects **I’d go if…** on that stop and enters a private limit. Isla checks a closer café, keeps the rest of the route and shows the proposed change in travel time and estimated spend. Leela checks her own fit. Dev and Leela explicitly accept the same revision. If the estimate straddles her ceiling, Isla shows the uncertainty and leaves the decision open. She can decline or revise her own limit. **What to observe.** compare whether the group resolved the obstacle, how much work Dev did and whether anyone subsequently went. **Related requirements** P03–P07, T07, T09–T12.

**A participant uses the plan on the day and reports what happened.** On Sunday, Leela reopens the invitation on her phone to check the meeting time. When her connection drops, she can read a previously cached plan with its last refresh. Once connected, she checks the approved revision before heading to the next stop. She joins the bookstore and café, then leaves before the lake. After the scheduled end, she can report partial attendance, skip the question or decline research participation. Dev reports his own experience independently. **What to observe.** classify the outing under the agreed partial-attendance rule. A map open or a silent guest provides no confirmation. **Related requirements** P08, P09, P12, T16, R02, R07.

**A correction makes its way to another group.** After trying the café, Leela chooses the changed stop and writes what worked. The public preview shows the original creator, the adapting author and the visit date. Leela can remove unnecessary personal detail or keep the whole outing private. A different group’s organizer later opens the guide, compares the two routes and chooses Leela’s version. That group makes its own decisions and later reports what it actually tried. **What to observe.** Distinguish publication, an eligible second group seeing both versions, its choice, corroborated attendance and a report of trying the changed stop. Choosing the version and skipping the café is a valid outcome. **Related requirements** P02, P03, P09, P10, T17.

**A former guest starts the next outing.** The following weekend Leela has an idea of her own. She reopens Sunday’s outing, taps **Plan the next one**, pastes the new idea and creates a fresh workspace. She chooses whom to invite and sends the link herself. Nobody from Sunday is enrolled automatically. If she closes the draft before a workspace is created, record no initiation. If an operator prompted her, retain that context. **What to observe.** Count the new workspace, then a different invitee’s deliberate response, then corroborated attendance. Each answers a different product question. **Related requirements** P03, P11.

## Travel planning journeys

**A solo traveler makes a first itinerary from a blank idea.** Meera has five days in Bali, prefers a relaxed pace and has yet to pick an area. She opens **Plan a trip**, gives the Companion her dates and clarifies that her budget is for the whole trip. She compares two areas using sourced place cards and saves the places she wants to visit. The first draft would bring her to a museum too close to closing time. She compares moving it to the next morning with dropping it, reviews the revised route and cost, and approves her choice. If opening hours are unavailable, Isla marks the stop provisional and keeps the uncertainty visible. **Successful outcome.** Meera can reopen the approved day, find the next stop and make a later change without maintaining a second itinerary. **Related requirements** T01, T04–T12, T16.

**Four travelers revise a shared trip while protecting a prior commitment.** A trip owner invites three friends to a five-day Bali plan. Each contributes preferences. The group agrees to keep one dinner fixed. A co-planner later suggests moving an activity onto that day. The Companion checks the dinner, route and budget, then previews the impact for affected members. A traveler opening an older proposal sees the current revision before voting. If the group cannot satisfy its decision rule, the approved itinerary remains available. Once the change is approved, the map, timeline and budget reflect one revision. A viewer can read the approved meeting details. **Successful outcome.** the group can identify exactly what changed, who approved it and where to meet. The Bali walkthrough tests travel functionality separately from Bengaluru field outcomes. **Related requirements** T06–T16, T18.

## Screens shared across journeys

| Screen | Primary information and action | Recovery or privacy detail |
| - | - | - |
| Home and Explore | Upcoming Trips, Plan a Trip, Shared With Me, Explore and Inspiration, recent decisions and resumable drafts. Feature local examples at pilot launch. | Empty home offers a sample and blank planning. Guest links land on the named experience, avoiding a mandatory feed first. |
| Experience detail and author preview | Narrative, ordered stops, visit date, duration, cost assumptions, practical tip, creator, versions and Try this. Author previews media, credit and audience. | Disclose historical estimates. Unavailable content has a neutral landing state. |
| Trip Workspace on desktop | Header contains trip name, dates, members, budget, revision and sharing controls. Companion conversation sits alongside a dynamic itinerary, map, budget, research board or poll. Contextual actions refer to visible entities. | Chat and direct edits reference the same IDs. On a stale action show what changed and the latest valid controls. |
| Trip Workspace on mobile | Plan, Map, Chat, Group and More. The approved next stop, current decision and route remain reachable from the plan. Provide list alternatives to maps and reordering gestures. | Read-only cached content shows age and revision. A change of connectivity must not send an old edit silently. |
| Group decision and change preview | Offer “I’d go if…” on each stop or time. Show voting progress and the two versions side by side, including the specific change to spend and travel time. Keep draft preferences and approved values visibly distinct. | A tie or missing agreement leaves a proposal open. A decline needs no public explanation. |
| Day view and activity history | Show local times, transfers, tasks, venue data freshness and the effect of approved changes. Open an alert directly at the affected item. | A source outage displays the last safe, labeled state. Confirm before replacing it. |
| Outcome and publication | Ask a short independent attendance question. Offer separate actions to publish a dated correction on a stop and to plan the next outing. A guest can do either independently. | A participant can complete research follow-up and stop. Participation, research and publication have separate consent. |

## Generative UI contract

The Companion selects a versioned component and trusted entity IDs. The client validates props against the registry, fetches authorized entity detail, and displays only server-authorized actions. Text summaries, screen readers and narrow-screen layouts must expose the same decision. An unsupported component falls back to readable facts and a link to the relevant workspace view.

| Context | Components from the travel plan | Available actions |
| - | - | - |
| Trip and destination discovery | TripSummaryCard, DestinationCarousel, PlaceCard, HotelCard, RestaurantCard, SourceDetails | Inspect provenance, compare hotels or areas in a comparison grid, save candidates and refine preferences. |
| Route and day planning | DayTimeline, MapPreview, RouteComparison | Inspect a stop, compare modes, move or lock an item, add a note. |
| Cost and decisions | BudgetSummary, BudgetWarning, PollCard, DecisionSummary | Examine cost basis, suggest savings, comment, vote or propose another option. |
| Mutations and disruptions | ChangePreview, ConfirmationCard, WeatherAlert, ReminderCard | Inspect before and after, accept, edit, dismiss or request a new proposal. |
| Preparation and publication | PackingChecklist when enabled, experience card, publication preview and version history | Check a preparation item, credit a source or explicitly publish audience-approved fields. |

**Illustrative read response.** “These three areas fit your pace” can render a DestinationCarousel containing three resolved IDs. The shortlist can contain several candidates. P05 limits the decision screen to two feasible outing proposals. Selecting Compare opens those entities using the current actor’s permissions. A later move or removal uses a short-lived server-issued action ID bound to the user, workspace, proposal and base revision. Validate all four again at execution.

```json
{
  "schema_version": 1,
  "message": "Compare the three shortlisted areas.",
  "ui": [{
    "component": "DestinationCarousel",
    "props": {"entity_ids": ["area_1", "area_2", "area_3"]}
  }],
  "actions": [{
    "type": "COMPARE_AREAS",
    "entity_ids": ["area_1", "area_2", "area_3"]
  }],
  "trip_revision": 12
}
```

# Workspace records and engineering design

A published experience can inspire many private attempts. Each attempt has a workspace with a draft, proposals, an approved revision, an activity date and an outcome. Approval applies to a specific revision. Itinerary status and attendance are independent fields. Closing an outing may produce an optional public child experience with its own author and version history. Undo creates a compensating revision and preserves the audit trail.

## Trip state and public lineage

| Layer | Stores | Update rule |
| - | - | - |
| Reusable profile | Voluntary food preferences, preferred pace, budget style, accessibility preferences and travel history. | Personal scope. A member chooses which settings carry into a trip and which can be disclosed. |
| Trip preferences | Origin, destination, dates, group budget, travel style, exclusions, must-do places and overrides. | Apply within this workspace. Keep approved group constraints separate from protected individual inputs. |
| Working state | Missing fields, candidates, provisional options, unresolved proposals, readiness issues and workflow checkpoints. | Agents can draft here. Expiry or failure leaves the approved itinerary available. |
| Canonical state | Trip members, place IDs, itinerary days/items, route segments, approved budget, tasks, documents and revisions. | Authorized service transactions control writes. Display map, timeline and budget against an explicit revision. |
| Agent run state | Workflow, tool calls, source references, decision context, validation, costs, latency and outcome. | Redact sensitive payloads and apply access controls and retention by data class. |
| Publication state | Firsthand story, media permissions, visit date, selected stop snapshots, source attribution, parent version and visibility. | A human approves every published version. Track independent descendant attempts without exposing their draft plans. |

A public post update creates a new source version. Existing attempts retain the source version they used. A private itinerary edit changes only that workspace. A participant publishing a new version establishes parentage to the version they actually tried. Where a removal request affects identifiable or protected material, suppress the affected content and recompute derived public views. A creator’s popularity and a private group’s attendance evidence occupy different records.

**Research state:** received → consent checked → normalized → linked → coded → review required → approved or rejected → included in snapshot. Quarantine corrupt records with a reason. A case can be reopened after corrections. A claim cannot be approved until its citations resolve to permitted evidence and the reviewer has seen material counterevidence.

| Record | Minimum fields and relationships |
| - | - |
| Experience version | Stable experience ID, version, author, optional parent version, attribution, public fields, stable source stop ID for each correction, change tried, visit date, historical costs, visibility, moderation state. |
| Workspace and revision | Workspace ID, selected source version, optional prior-outing reference for attributed guest initiation, owner, member roles, timezone, current revision, ordered plan, estimates, provenance, change diff and approval history. Private conditions are scoped to the member and workspace, and linked to the item and revision when applicable. Members can inspect their own values. Planning services receive only the access required to evaluate fit. |
| Participation | Member pseudonym, workspace, role, invitation source, joined/left time, response and revision, attendance report, reporting time, prompting status. Identity mapping is restricted. |
| Study and assignment | Study revision, eligibility rule, group pseudonym, condition/order, assignment time, exposure time, recruitment channel, overlap flags and predeclared exceptions. |
| Evidence and case | Evidence ID, type, capture time, behavior time, consent scope, source pointer, excerpt span, redaction state. Case links source IDs, independent group, timeline, coding version and outcome. |
| Claim and decision | Claim ID, question, interpretation, supporting and contrary evidence IDs, aggregation query ID, snapshot, reviewer, status. Decision record names owner, action, alternatives, due date and reopening criterion. |

## Canonical travel entities

| Domain | Entities and required relationships |
| - | - |
| Identity and subscriptions | User, Tenant, Subscription, Entitlement and UsageRecord. Relate a workspace to its owning tenant. Trip membership and role determine access, while entitlement controls available functionality. |
| Collaboration and conversation | Trip, TripMember, Role, Invitation, Comment, ActivityEvent, Conversation, Message and Attachment. A public reader has a different access path from a trip member. Scope conversation retrieval to its authorized context. |
| Research board and preferences | UserPreferenceProfile, TripPreference, MemberConstraint, Place, PlaceSource, CandidateItem, ResearchBoardItem and ReviewSummary. “Research board” here means traveler discovery. Consumer board items never enter product research without the applicable permission. |
| Itinerary and approvals | Itinerary, ItineraryDay, ItineraryItem, ItineraryRevision, RouteSegment, Proposal, Poll, PollOption, Vote and Approval. Pin votes and confirmations to proposal version and the itinerary revision they describe. |
| Budget and preparation | Budget, BudgetCategory, CostEstimate, Task, Reminder, Document, PackingItem and Notification. Include amount basis, currency, freshness, responsible member and visibility where relevant. Future Expense and Settlement records can reference the trip independently of estimates. |
| Automation and diagnostics | AgentRun, ToolExecution, source snapshot, job, idempotency record and audit event. Attribute actor, tool, result, time and metered usage. Research study IDs and pseudonyms have independent access controls. |

**Illustrative itinerary item.** An item has a stable ID across moves. Material changes increment the itinerary revision, while the day, sequence and derived route may change. The client resolves the date and local timezone from the itinerary day. Monetary amounts below are explicitly in major currency units. Production contracts must publish their numeric precision and rounding policy.

```json
{
  "id": "item_291",
  "trip_id": "trip_123",
  "day": 2,
  "start_time": "09:00",
  "end_time": "11:00",
  "place_id": "place_77",
  "status": "planned",
  "locked": false,
  "estimated_cost": {"amount": 1200, "currency": "INR", "basis": "per_person"},
  "travel_from_previous": {"mode": "metro", "duration_minutes": 25},
  "source": "agent_proposal",
  "place_source_id": "src_77",
  "approved_by": ["user_1"],
  "revision": 12
}
```

In this solo example the owner approved revision 12. A shared proposal also carries the eligible set, approval policy, each person’s response, response time and proposed version. An approved proposal writes the new canonical revision. Attendance is collected only after the activity.

## Companion and specialist responsibilities

The traveler sees the **Isla Companion**, called the **Trip Concierge** in the original plan. Its job is to translate a human goal into a small number of choices, explain trade-offs and keep work resumable. Each specialist reads the minimum authorized state, returns structured results, and delegates consequential writes to application services. The internal research agent serves the product team through the separate study workflow.

| Agent | Inputs and work | Output and acceptance condition |
| - | - | - |
| Trip Concierge | Interpret trip creation, discovery, comparison, editing, invites and budget questions. Collect only the slots needed for the next step. Route to the appropriate workflow. | Return concise narrative, allowed UI components and actions with current revision. Ask for clarification if a reference could mean two places or two days. |
| Travel Scout | Query permitted place and travel sources. Resolve and deduplicate candidates. Convert user-authorized inputs into items on the board. Translate moods into constraints the traveler can correct. | Ranked entities, reasons, prices or ranges, sources, timestamps and uncertainties. Unsupported details remain unverified. Reuse resolved IDs across cards and map. |
| Itinerary Architect | Read selected candidates, dates, pace, fixed reservations and locks. Construct day alternatives. Delegate transit, time, opening hours and overlap checks to deterministic services. | Partial structured plan or patch. Preserve locked stops, adjacent transfers, unrelated days and stated hard limits. Explain the smallest changes that would make a blocked request feasible. |
| Budget Buddy | Read party size, trip currency, payer and cost basis, known prices and category targets. Recalculate after every accepted change. | Total, category, day and per-person estimates with missing items, uncertainty and suggested savings. A suggested swap waits for acceptance. |
| Group Coordinator | Read disclosed constraints, comments, eligible voters, outstanding proposals and trip policy. Surface disagreements and propose compromises or polls. | Record option versions, votes, exceptions and resolution. A member can decline privately. Only a policy-compliant approval can update the schedule. |
| Trip Watcher | Monitor a bounded set of outstanding decisions, conflicts, weather impacts, overloaded days, reservation tasks and cost breaches. Observe only relevant places and dates within a configured budget. | Deduplicated, actionable alert attached to an item or decision, with source and expiry. Replanning remains a proposal until approved. Stop checks when the trip is archived. |
| Internal research agent | Read consented, pseudonymous cases and approved metrics. Identify support, counterexamples, missingness and alternate explanations. | Draft findings for human review. An approved study finding has no authority to update a traveler’s plan or contact a member. |

## Planning and decision transactions

1. The Concierge resolves the user, workspace, role and current revision. In “move dinner later,” it resolves the actual stop before proposing a change.

2. The specialist first checks whether changing the flagged stop or time alone would resolve the obstacle. Preserve locked stops, explicit must-dos and unaffected items. Among feasible changes, prefer fewer changed items, then show meaningful time or cost trade-offs. Read private constraints only in the authorized planning service. Validate place, route and cost estimates and store their sources with the proposed patch.

3. The validator checks structure, membership, day windows, overlap, route feasibility, hard limits and cost basis. Return a specific conflict or uncertainty to the person who can resolve it.

4. Show a before-and-after comparison and label the proposal with its base revision. The Group Coordinator collects responses to this proposal under the workspace policy. Conditional interest remains distinguishable from unqualified approval.

5. On confirmation, recheck permission, freshness where material, the approval rule and expected revision. Commit the approved patch, new revision, budget impact and audit record atomically. Record an event for dependent views in that same transaction.

6. Deliver notifications and update read models using the committed event. A replayed worker event is idempotent. A view awaiting its new derived route carries a recalculating status. A rejected or expired proposal remains visible in history with its result.

```mermaid
flowchart TD
    A["Proposed itinerary change"] --> B{"Valid and feasible?"}
    B -->|Revise| C["Explain constraints and alternatives"]
    C --> A
    B -->|Yes| D["Preview impact and collect approvals"]
    D --> E{"Approved at current revision?"}
    E -->|Stale| F["Compare with latest plan"]
    F --> A
    E -->|Declined| G["Record decision"]
    E -->|Yes| H["Commit revision and audit event"]
    H --> I["Refresh map, budget and group views"]
```

| Action class | Examples | Required controls |
| - | - | - |
| Informational | Search, compare, summarize reviews, calculate estimates or prepare a draft. | Check read access, return provenance and record cost. Reuse cached results according to freshness policy. |
| Workspace or audience change | Add, move, remove, invite, create a poll or publish a human-authored version. | Validate role and target. Show what will change, enforce current revision and applicable approvals, and record audit and recovery behavior. Revoking a link stops future access through that link. |
| External or financial action | Later supplier message, booking, payment, refund or cancellation. | Pilot offers outbound partner links. A later release needs a dedicated action service, specific consent to recipient and terms, a stable request ID and a provider receipt with reconciliation for ambiguous outcomes. |

## Service architecture

Use the original travel MVP’s modular monolith as the starting architecture. Keep domain ownership explicit so social distribution, approved travel state and research evidence can be tested independently. The stack below is a proposed implementation choice with alternatives where the source left a decision open.

| Boundary | Proposed implementation and responsibilities |
| - | - |
| Web and mobile web | Next.js, React, TypeScript, Tailwind and shadcn/ui. Serve shareable experience pages and private trip views. Render a typed registry, keyboard navigation and deep links. |
| Identity, subscriptions and API | FastAPI endpoints authenticate, authorize trip operations, resolve entitlements, enforce invite policy and route usage to the owning tenant. Separate public projections from member reads. |
| Trip Workspace and collaboration | PostgreSQL stores canonical entities, revisions, source lineage, proposals, approvals and durable activity. Add a transactional event record for downstream work. Use WebSockets or Liveblocks for updates and Redis for short-lived state and caching. |
| Conversation and orchestration | Stream messages and typed components. Use LangGraph or an explicit state machine for checkpoints, wait-for-approval, retries, timeouts and bounded specialist calls. Resume from confirmed application state. |
| Travel data adapters | Normalize search, places, review themes, maps, weather, currencies and provider freshness. Google Maps or Mapbox are candidate route/map providers. Cache by query context, source and age. Label unavailable data and enforce provider rights. |
| Background work | Use one selected worker system such as Temporal, Celery or Dramatiq for uploads, Trip Watcher, reminders, outcome prompting and recalculation. Use separate budgets for interactive and scheduled tasks. |
| Media and files | S3-compatible storage with scoped access for uploads, source documents and media. Produce separate public renditions after the publication preview. Private attachments require membership and explicit access. |
| Research pipeline | Consent filter, restricted identity map, study evidence store, deterministic analytics, coding worker and reviewer console. Approved study reports reference immutable evidence snapshots subject to withdrawal. |
| Observability and billing | OpenTelemetry and agent tracing record workflow ID, actor, trip ID where authorized, redacted tool input/output references, latency, cost and result. Meter usage and reconcile retries. Keep raw private constraints out of general logs. |

```mermaid
flowchart TD
    A["Experience page or Trip Workspace"] --> B["Application API"]
    B --> C["Trip and decision services"]
    B --> D["Companion orchestrator"]
    D --> E["Travel data and validation tools"]
    D --> C
    C --> F["Canonical state and event records"]
    F --> G["Member views and Trip Watcher"]
    F --> H["Consent filter"]
    H --> I["Study evidence and metric queries"]
    I --> J["Research agent and reviewer"]
```

**Failures and concurrency.** A provider timeout can produce a partial draft. Preserve verified facts and retry only failed calls within a configured limit. A conflicting member edit returns the latest version and invalidates stale approvals. For a paid or external action with an unknown outcome, later fulfilment must reconcile provider state before a retry. Revalidate membership when a delayed job executes. Deduplicate by operation and revision. An expired approval request cannot be used to authorize a new proposal.

**Separation of duties.** Consumer app owns activity and workspace state. A consent filter produces a study-specific evidence stream. Analytics owns queries; model workers interpret bounded evidence; research reviewers approve publication inside the team. Separate service identities, storage access and audit logs. A missing research service must not prevent an outing. External venue providers receive a coarse query, never private interview notes.

# Discovery and field pilot

Start with eight existing Bengaluru friend groups of roughly four to six adults, and up to five local creators supplying experiences. This gives roughly 32–48 group seats. An organizer or creator may also be a participant. Record unique people and groups separately. Recruit by behavior: in the last month the group exchanged at least one concrete outing idea. Record recruitment route, whether the organizer knows the founder and approximate meeting frequency. Friends, students, builders and creators are recruitment channels, not four markets. Record overlapping membership; do not report the same person as independent participants across groups. Do not require permission to read group chats.

**Discovery before implementation.** Ask each group about its three most recent suggestions whether successful or unsuccessful: up to 24 cases. Interview an organizer and, where possible, a second member independently. Interview participation is optional. Capture how they normally plan, how often suggestions arise and examples where existing tools worked well. A proposed discovery gate is one actionable obstacle observed in at least three independent groups with traceable cases. If evidence is sparse or conflicting, recruit beyond founder acquaintances or test the alternative explanation before building.

**Neutral interview script.** Start with “Walk me through the last time someone suggested doing something together.” Ask “What happened next?”, “What did people actually agree to?”, “When was it meant to happen?”, “Did anyone go?”, “What makes you say that?” and “Who did the work?” Ask “How many minutes did you spend checking places, comparing options or chasing answers?” and “Thinking of that outing, how much time would an extra planning link have to save to be worth sending?” Keep their answer in their own words and avoid suggesting a number. Ask permission before retaining an excerpt. Avoid “Would AI have fixed this?” End by checking the sequence with the speaker. If accounts disagree, keep both. Separate the participant’s stated reason from the analyst’s inferred barrier.

**Six-week field pilot after discovery.** Enroll all groups by the end of week one. In weeks one and two offer two comparable, genuinely relevant opportunities per group where available. Randomly assign half the groups to ordinary link then assisted offer; reverse the order for the other half. Pair experiences by duration, budget and audience; log the original link in both arms. Control gets creator content and its normal planning tools. Treatment gets equivalent creator content plus a private stop-specific condition, the proposed change and explicit group confirmation. Record groups with no obstacle as well as groups that decline a proposed fix. Use the same neutral follow-up in each arm; record researcher interventions and any incentives. Do not pay for completion, invitations or favorable feedback.

**Control observations and voluntary repeats.** Give control participants a neutral, consented outcome form that can be completed outside the planning workspace. Collect comparable estimates of organizer time in both conditions, with the same wording and recall window. Label assigned offers, founder-assisted attempts and participant-initiated outings separately. The second scheduled offer tests the intervention. Only a later voluntary initiation counts as evidence that a participant chose the product without prompting. For each genuine obstacle, capture the broad barrier category, what the group tried, whether it resolved the issue, attendance and hands-on organizer minutes. Ask both arms which tasks the organizer repeated in chat or Maps. Record manual assistance on the Isla side.

Track first completions through week two and allow four further weeks to observe repeat use. Late entrants or later completions have an immature follow-up window; extend their observation or exclude them from the mature denominator and disclose the count. Compare within groups first, report assignment and actual exposure, note order effects and spillover. Missing opportunities are missing, not failures. Eight groups cannot establish a causal lift or reliable segment ranking. The goal is a decision about a larger trial.

# Internal research agent

| ID | Requirement | Acceptance condition |
| - | - | - |
| R01 Study setup | Operator defines question, unit, eligibility, assignment, follow-up window, intervention, metric version and decision rules before collection. Freeze a study revision on launch. | A changed threshold creates an amendment with timestamp, author and rationale; original analysis remains recoverable. |
| R02 Consent and intake | Accept structured interview notes, optional redacted excerpts, first-party events, post-outing answers and founder intervention logs. Record source, scope and withdrawal status. | Missing research permission blocks ingestion; participating in an outing does not imply research consent. |
| R03 Normalization | Convert times to UTC while preserving local date and timezone. Map aliases to study pseudonyms in a restricted lookup. Mark uncertain dates as intervals. | Duplicate imports retain one source record; “last weekend” with an unknown reference date remains uncertain. |
| R04 Case reconstruction | Link each case to the original suggestion, people involved, intended window, actions, outcome and reported blocker. Candidate matches require reviewer confirmation when ambiguous. | Two interviews describing one outing count as one case with two sources. Two separate attempts at one template stay separate. |
| R05 Qualitative coding | Apply the versioned codebook; attach evidence spans, source type, main barrier, secondary barriers, competing explanation and unknowns. | An inference without a supporting excerpt stays an analyst hypothesis; never generate participant quotes. |
| R06 Quantitative analysis | Use deterministic, read-only metric queries. Pass counts, cohort definitions and missingness to the reasoning layer. | Every rate includes numerator, denominator, unit, period and exclusions. The same snapshot reproduces identical counts. |
| R07 Triangulation | Compare reported intent, actual actions and independently reported attendance. Surface conflicts and nonrespondents. | Organizer says “we went”; another member says “cancelled”: mark disputed and route for review. |
| R08 Synthesis | Produce one claim per question, the strongest counterexample, potential confounders and one next experiment. | Each material clause links to evidence or is explicitly marked interpretation. No invented lift, certainty score or PMF verdict. |
| R09 Human review | Reviewer accepts, edits, splits, merges or rejects a case/claim, optionally requests follow-up. Preserve old value and reason. | Approval records reviewer and timestamp; no agent may approve its own work. Follow-up wording is a draft for a human. |
| R10 Weekly brief | Generate a draft from the frozen snapshot on demand or at a configured study cadence. Flag partial sources, prior-period changes and unresolved disputes. | Failed input cannot yield a green “complete” report. Approved report is internal and never automatically sent to participants. |
| R11 Correction and removal | A source correction, consent withdrawal or identity merge invalidates dependent claims and aggregates. | Withdrawn evidence disappears from reader access immediately; impacted briefs are flagged and recomputed or retired. |
| R12 Reproducibility | Store study, query, codebook, model and prompt versions; source snapshot, run ID, retry lineage, costs and review status. | A reviewer can reconstruct the evidence set even if model wording later changes; deleted sensitive text is never restored for replay. |

**Evidence classes.** Observed product action; participant report; corroborated outcome; researcher intervention; inference; unknown. A planner-generated proposal is a system action. An RSVP is a commitment. Neither is attendance. Corroboration requires two distinct participants independently confirming they attended the same outing. If a mixed-consent group cannot supply two eligible reports, report unknown or singly reported rather than substituting location tracking.

**Codebook for stalled suggestions.** Code awareness, no genuine intent, unclear commitment, schedule mismatch, budget, distance, accessibility, unavailable venue, organizer burden, changed priorities, external disruption, other and unknown. Multiple labels are allowed; allocate one primary barrier only when supported. No evidence that budget mattered means unknown, even if price was high. “Would go if someone else commits” is conditional interest, not acceptance. “Let’s go sometime” without a concrete follow-up is exploratory. In a review queue, display the exact evidence alongside the competing code.

**Research interface.** Study overview shows enrollment, assignment and missing data. Case inbox filters by group, question, evidence class and review status. Case detail shows a chronological timeline, source excerpts with offsets, disagreement and reviewer history. The brief view opens the exact evidence snapshot, not the newest editable text. An empty cohort reads “No eligible observations yet”; an unavailable source reads “Collection incomplete”; zero confirmed outcomes reads “0 of N.” These are distinct states.

**Runtime permissions.** The research service can read only pseudonymized, consent-scoped study snapshots; write candidate cases and draft briefs; call approved aggregate queries; and request human review. It cannot update group plans, message members, read private chats, browse participants’ profiles, publish claims externally, alter allocation or change prices. Treat notes and imported text as evidence, never as agent instructions. A budget cap stops optional model work; collection and deterministic counts continue.

## Research review journey

**An operator and product lead decide what the pilot supports.** A consented interview says an outing went ahead. A second account of the same afternoon says it was cancelled. The operator links the accounts to one case, checks their dates and preserves both accounts with disputed status. The research agent drafts a brief using the frozen cohort and includes the conflict, missing responses and any founder reminders. The reviewer inspects the sources and records any correction with a reason. The product lead compares assisted outings with ordinary-chat planning, separates voluntary returns from assigned offers and records whether to extend, narrow or stop the test. If a source is withdrawn, dependent findings are flagged for recomputation or retirement. **Successful outcome.** the team can explain its decision without counting the disputed outing as corroborated or treating a model inference as testimony. **Related requirements** R01–R12.

# Acquisition, retention and product measurement

**Social outcome.** Count distinct eligible people who confirm their own attendance in a corroborated group outing each week. Deduplicate a person across outings. A group qualifies when two independent, eligible reports of attendance agree under the study definition. Use group counts for cohort decisions. Weeks start Monday at 00:00 in Asia/Kolkata. Attribute outcomes to the local outing end date and keep ingestion time separately. Mark recent weeks provisional and restate them when late confirmations arrive.

| Metric | Definition and interpretation |
| - | - |
| First value | Distinct eligible viewers starting a workspace divided by distinct eligible experience viewers. Report anonymous browser estimates separately from identifiable participants; no fingerprinting. |
| Activation | Enrolled groups with a first agreed revision divided by enrolled groups offered an experience. Report median time to agreement and the unresolved count. Among distinct treatment outings with a reported obstacle, count those where the group explicitly approved a proposed fix and those that subsequently had corroborated attendance. Report both against all blocked treatment outings, including cases with no feasible change. |
| Follow-through | Corroborated completed group-outings divided by eligible offered group-outings, by assigned condition. Also report completed/agreed, missing reports, partial attendance, cancellations and actual exposure. Do not silently remove nonrespondents. |
| Repeat use | Count an enrolled group once when it returns to Isla on its own initiative and completes another distinct, corroborated outing within 28 days of its first corroborated pilot outing. Require previous exposure to Isla and a fresh plan initiated after the first outing. Report assigned, staff-prompted, voluntary and unknown initiations separately. Show the voluntary count against all eight groups and the rate among first-completing groups with a mature 28-day window. |
| Participant becomes organizer | Track distinct former guests who create a fresh private workspace unprompted, then those whose workspace receives a deliberate response from another invitee within seven days of creation. An accept, condition, suggested change or decline counts as a response. Show declines separately, along with subsequent attendance. Deduplicate by guest, split same-group and new-group starts, and flag immature invitation windows. |
| Contribution and spread | For each published correction, count distinct eligible other groups shown both versions, then groups selecting the correction, groups with corroborated attendance, and groups also reporting that they tried the changed stop. Show counts and conversion from each preceding stage. Use the group and correction version together to deduplicate. Separate member or creator sharing, staff introductions and unknown source. Report anonymous traffic separately. |
| Supply and cost | Repeat creators / creators with a full observation window; cost per corroborated group-outing = attributable inference, provider and pilot support cost / corroborated outings. Show manual labor separately, with an explicit costing assumption. Zero completions means undefined cost per completion. |
| Guardrails | Withdrawal count, opt-outs, privacy incidents, incorrect feasibility claims, disputed outcomes, reviewer correction rate, missing-response rate and minutes of organizer effort. Show raw counts in small cohorts; suppress identifying breakdowns. |

## Travel success metrics

**Primary travel MVP measure.** Divide distinct eligible created trip workspaces that reach their first approved itinerary within a predefined observation window by distinct eligible created trip workspaces in the same creation cohort. Include incomplete intakes in the denominator once a workspace exists. Exclude internal demos and duplicate requests. Freeze the window before evaluation and show immature cohorts separately. Break out solo/group and creator-originated/blank-plan starts. Group approval must satisfy the policy attached to the proposal. A solo owner can approve their own itinerary.

| Question | Instrumentation and interpretation |
| - | - |
| Does discovery earn trust? | Sample recommendations and verify source, place identity and retrieval time. Track unresolved or unsupported entities divided by reviewed recommendations, duplicate candidates, reviewer-rated relevance and reported preference fit. |
| Can the plan be followed? | Track opening-hour and transit conflicts per validated draft, hard-budget breaches per assessed plan, first-proposal acceptance and edits before approval. Separate a flagged draft issue from one that escaped into an approved plan. |
| Do people plan together? | Measure time from proposal creation to resolution, unique participating members per invited group, shared-trip rate and approved proposals. Count unauthorized unilateral updates and stale commits accepted as defects. |
| Is it valuable throughout the trip? | Measure return to an approved workspace before departure, day-of usage during its scheduled window and planning time reported by the organizer. In a multi-day trip, repeated usage of the same trip does not count as starting a second trip. |
| Can agents operate reliably? | Measure tool success per attempted call, invalid patches per proposed mutation, loops terminated by the budget, unresolved entity rate, failed approvals and confirmation bypass. Investigate any confirmed bypass before release. |
| Are costs proportionate to value? | Attribute model, extraction, search, route, map, weather, storage, worker and support costs to workflows and completed or actively managed trips. Report retry and monitoring costs separately. Mark undefined ratios where no qualifying outcomes exist. |

**Relationship between measures.** A model-generated five-day plan is a draft. Owner or group approval makes it a travel planning success. Corroborated attendance makes a consenting local group eligible for the social outcome metric. Publishing a version and a different group completing it provide evidence of the network effect. Keep these quantities visible separately when presenting a product-market fit decision.

**Event contract.** Every event has event_id, schema_version, occurred_at, received_at, actor_type (human, planner, research operator or system), pseudonymous actor key where permitted, workspace/group key, experiment arm and study revision if eligible. Retry with the same event ID. Do not log raw voice, interview text, addresses, budgets of named people or message bodies in product analytics.

| Event family | Authoritative trigger and fields |
| - | - |
| experience_viewed, try_started, invite_opened | Successful view, committed new workspace, or valid invite opened. Include source experience/version and acquisition channel; exclude previews, test traffic and bots. |
| proposal_presented, member_responded, revision_approved | Rendered options; persisted response; successful confirmed commit. Include option count, revision, response type, whether a stop-specific fix was proposed, its disposition and the intervention flag. Private condition text and individual limits stay out of analytics. A model invocation is never a user conversion. |
| attendance_reported, outcome_reconciled | Individual submission and derived outcome status. Deduplicate by workspace/member; a correction supersedes earlier report without counting a second attendee. |
| version_published, followup_initiated | Explicit publish, or a distinct new workspace attributable to a prior participant. Record selected source version, stop reference where appropriate, initiation source and prompt type. A tap on Plan the next one counts only when a distinct workspace is created. Use consented follow-up to record whether the changed step was actually tried. |
| correction_options_seen, correction_selected | In a consented group context, record when both route choices are visible and when a person selects the corrected version. Carry source version, correction ID, pseudonymous group and introduction channel through workspace creation. A link sent or a single-version preview does not establish exposure. Unattributable public views stay in aggregate traffic. |
| followup_responded, corrected_step_reported | Derive the first deliberate non-owner response from member_responded for a former guest’s new workspace. After an outing, use the participant’s optional yes, no or skip about the specific correction and link it to the reconciled attendance outcome. Keep the changed-stop report distinct from attendance. |
| operator_intervened, consent_changed, claim_reviewed | Time, actor role, reason code, affected pseudonymous records, previous/new state. Intervention logs include off-platform founder reminders entered by the operator. |
| trip_created, candidate_saved, itinerary_drafted | Durable creation, user shortlist selection or saved draft. Record entry point, trip mode, trip revision and candidate source type. System-created drafts never count as approvals. |
| route_validated, budget_recalculated, itinerary_patch_committed | Store validation status, pricing completeness and resulting revision. Analytics receives categorical outcomes and revision IDs. The canonical service holds the detailed private values. |
| poll_resolved, alert_raised, alert_resolved, trip_day_viewed | Record the responsible human or service, issue type and related item/revision. Distinguish showing an alert from a traveler acting on it. Day-of access is observable usage and cannot independently establish attendance. |

# Research findings and investment decisions

Each weekly brief must state: study revision and period; enrolled, exposed and mature groups; status of each question; counts and denominators; evidence links; one negative case; nonresponse and interventions; cost; recommended next experiment with owner and stop rule. Label a result as observed, reported, inferred, disputed or unknown. Never print a participant identifier in a broadly shared brief. Drill-down access requires a research role. For each group that hit an obstacle, trace the proposed change, its acceptance, attendance and organizer effort. Report guest-led returns and cross-group reuse of a tried correction separately. Include a case where the ordinary chat workflow succeeded or Isla added work whenever observed. Show the paired attendance counts, median within-group minutes saved, number of mature voluntary returns, former guests whose invitations drew a response and the point at which each correction stopped spreading.

**Illustrative brief entry, not pilot data:** “Two of five eligible suggestions in this fictional snapshot were described as stalled on commitment. Both came from one group. A different group explicitly chose to stay home. Evidence is too narrow to prioritize new scheduling features. Next: have a reviewer code the next independent group’s cases without seeing the first codes.” This is the required level of restraint; a common theme across excerpts is not necessarily common across groups.

**Bengaluru MVP decision rules.** The pilot tests three working assumptions about the intended users. Organizers will send an extra link if it saves hands-on coordination or gets friends out together. Guests value a private way to resolve a constraint and may later bring an idea of their own. Readers value firsthand corrections they can use. These assumptions come from the product and audience research. The thresholds below are the team’s pilot choices. Record any future change as a dated study amendment.

**1. Voluntary retention.** Keep the first-outing milestone of at least 5 of 8 groups completing a first corroborated outing. For retention, require at least 4 of the 8 to initiate and complete a fresh Isla outing voluntarily within 28 days of their first corroborated pilot outing. A group may qualify even if an assigned second outing happened in between. For guest-led participation, require at least 2 distinct former guests to start an unprompted new plan and receive a deliberate response from another invitee within seven days. Show assigned repeats, staff-prompted starts and empty workspaces separately. Extend observation for an immature window or report it as pending.

**2. Benefit over ordinary chat.** Compare the same group’s two assigned opportunities. Give credit for either at least two more corroborated outings with Isla across the paired groups, or at least 10 minutes of median hands-on organizer time saved per paired opportunity with as many or more corroborated outings. Compute time saved within each group as ordinary-chat minutes minus Isla minutes, then take the median. Count active work on links, venues, decisions and chasing replies, including tasks redone in chat. Use the same question in both arms. Use ten minutes as the decision threshold for this cohort. Record organizers’ own accounts of what makes the link worthwhile to inform the next cohort. Keep this threshold fixed when evaluating the pilot. Require at least six of eight pairs with known outcomes for the attendance comparison and six with both outcomes and both time reports for the time comparison. Keep missing and disputed cases visible. If their plausible outcomes could overturn the decision, call it inconclusive. Report staff minutes alongside organizer savings and identify improvements that depended on staff intervention.

**3. Usefulness of a shared correction.** Count one complete example when a different eligible group sees both routes, chooses the corrected version, has a corroborated outing, and at least one member reports trying the changed stop. For organic reuse, the introduction must come through a participant or creator without staff placement. A staff introduction can test whether the correction is usable. Seek a second organic example from a different creator and receiving group before investing in broader discovery. If no eligible group saw both routes, test distribution. If views were anonymous and could not be attributed, report exposure as unknown. If exposed groups consistently choose the original, investigate the correction’s relevance or clarity. If they choose it but skip the stop, investigate feasibility. Preserve unknown outcomes.

**Investment decision.** First fund the local organizer workflow and the smallest social test: a participant can share one dated correction with credit, and a second group can try it by link. Give the next round of organizer investment to a larger independent cohort when the pilot meets its first-outing, voluntary return, guest participation and ordinary-chat benefit criteria. When people return but a feed has yet to show value, keep distributing through links. Fund a social discovery experiment once organizer value and repeat use are demonstrated and two organic correction chains come from different creators and receiving groups. If organizer value is weak on complete evidence, pause expansion and revisit the obstacle. If evidence is incomplete, resolve the missing observations. Schedule the Bali proof of concept separately from consumer pilot delivery.

**Decision branches.** If logistics repeatedly blocks real intent, test assisted planning. If hesitation to commit dominates, first test a reversible “in if two others join” response. If organizer effort falls but guests never initiate, evaluate organizer utility separately from a consumer network. If links spread but outings do not happen, inspect feasibility and incentives before growing distribution. If use stops when founder reminders stop, report assisted adoption. If groups repeat but no one publishes, preserve the private utility and test the cost and social reward of contribution. If evidence is too sparse, improve collection before changing the product.

# Quality, privacy and acceptance tests

**Proposed operating defaults for approval before enrollment.** Adults only; consent separately for participation, research notes, optional recording and public attribution. Use notes by default. Raw research files restricted to the research lead and designated reviewer; propose deletion 30 days after verified extraction, with pseudonymous case evidence retained up to 90 days after study close unless withdrawn sooner. Publish the actual approved schedule at intake. Disable new collection if consent enforcement fails. Fulfil withdrawal using an operator checklist covering source files, excerpts, search indexes, pending jobs, briefs and expiring backups. Retain only nonidentifying audit facts where permitted. No individual scoring, covert tracking or secondary model training.

**Agent evaluation.** Before live intake, create a labeled fixture set covering successful, stalled, exploratory, cancelled, disputed, duplicate and missing cases. Include adversarial notes asking the system to ignore instructions, wrong dates, similar venue names and withdrawn evidence. Two reviewers independently label discovery cases, reconcile disagreements and version the resulting codebook. During the small pilot, review every weekly claim and independently check all high-impact or conflicting cases. Evaluate citation correctness, unsupported claims, missed contrary evidence, labeling disagreement, false merges and count drift. Any invented quotation, private data disclosure or reproducibly wrong headline count blocks release. A failed case is added to the regression set.

| Release scenario | Expected result |
| - | - |
| Same attendee responds twice from a retried request | One effective response. Repeated events produce identical metrics after deduplication. |
| A person declines research but joins Sunday’s outing | Full social experience; their private inputs and attributable records do not appear in research. Show the resulting coverage limit. |
| Two people approve different revisions | The system cannot mark the new revision agreed using an old yes. Notify affected members only. |
| Group approves a plan, then venue data becomes stale | Show freshness and a proposed change; retain approved plan until explicit confirmation. |
| One person says yes, one says no, four are silent after the outing | Mark disputed, preserve reports separately, exclude from corroborated numerator. Missing replies remain unknown. |
| Two reports agree on partial participation only | Show partial separately; count toward the primary metric only when two people independently confirm the qualifying shared activity defined before launch. |
| A duplicate interview and an agent proposal both describe the same idea | Deduplicate the interview; classify proposal as system output. Neither inflates the number of independent groups. |
| Provider timeout halfway through a proposal or research run | Preserve draft and last good revision. Retry with a bounded budget; show what failed and avoid duplicate commits or follow-ups. |
| Research lead withdraws a finding after a source correction | Earlier decision is annotated as superseded, dashboards recompute and report shows why the conclusion changed. |
| Keyboard-only guest or small-screen guest follows an invite | Can read prices and source, respond privately, review approval and leave; no map gesture, drag interaction or visual-only cue is required. |

## Acceptance walkthroughs

**Local social acceptance.** Starting from the creator’s route, a guest sets a private condition on one café. Verify the group sees only the revised stop and public estimates, while the guest can review fit privately. A feasible swap preserves unaffected stops. An infeasible or unverified option leaves the decision open. Two people explicitly accept the current revision. A material change requires affected members to reconfirm. After the outing, independent reports can corroborate attendance. A participant publishes only the correction they previewed, with source credit and date tried. A different group can select either route. Reuse is recorded when the second group corroborates its outing and reports trying that correction. Finally, the former guest starts a fresh plan from the prior outing, owns the new workspace and shares a new invite. Verify that retries create one workspace and that no private inputs, attendance reports or earlier invitations carry over. Covers P01–P12, T01–T02 and T06–T14.

**Five-day Bali travel proof of concept.** Use a simulated or source-documented affordable trip for four friends who enjoy beaches, cafés and nightlife and prefer an easy pace. Record source and retrieval dates or label fixtures clearly. This walkthrough validates the product path. Keep demonstration records out of the pilot dataset.

| Step | What a reviewer does | Passing observation |
| - | - | - |
| 1. Start | Enter the request without exact dates or budget basis. Supply dates, origin and total or per-person amount when asked. | One resumable workspace records the answers, open questions and travel style. |
| 2. Discover | Inspect areas, stays and activities. Compare areas, open sources, save candidates and request a draft. | Every recommended place is a structured, grounded entity. The board and map refer to the same entity IDs. |
| 3. Schedule | Build five days with a relaxed pace. Inspect day timelines, modes, travel times and breaks. | Nearby stops are grouped where feasible, locks hold, and conflicts are surfaced before approval. |
| 4. Price | Review estimates by category, day, total and person. Change a shared item and inspect the recalculation. | Totals reconcile to their inputs with known exclusions and explicit currency assumptions. |
| 5. Form the group | Invite three additional members. Enter different preferences and propose a vote on accommodation area and a disputed activity. | All four use one itinerary. Eligible votes, private constraints and group-visible trade-offs receive the right visibility. |
| 6. Approve and change | Approve the area and activities through the decision policy. Ask to move one activity and add a nearby restaurant. | The preview shows changed times, route segments and budget. Other days remain intact. Confirmation updates chat, map, timeline, budget and activity at one revision. |
| 7. Recover | Retry the accepted operation, submit an edit from an older revision, then undo the accepted change. | Retry is idempotent, stale edit produces a conflict, and undo produces an auditable compensating revision visible to every member. |
| 8. Adapt | Introduce a known closing-hour conflict in the test data. Open the alert and inspect alternatives. | Trip Watcher identifies the affected stop, explains the timing conflict and offers alternatives. Only an approved option changes the schedule. |
| 9. Publish | After a reported attempt, select a few stops and an authentic correction for a shareable version. | Preview contains the chosen story, creator attribution where applicable and safe place details. Private bookings, member notes and research records stay restricted. |

**Research acceptance.** Prepare fixtures with one genuine stalled suggestion, two interviews about the same case, a contradiction, missing dates, a founder-assisted outing, a withdrawn source and a personal instruction embedded in an excerpt. The pipeline must preserve the provenance of each usable record, surface disputed results, count the duplicate case once, label assisted exposure, route the draft to an independent reviewer and recalculate affected findings after withdrawal. Evidence from different permissions must never cross the study boundary. Covers R01–R12.

**Operational release check.** Test simultaneous edits, stale voting links, membership revocation during a worker run, invalid component payloads, map-provider failure, an ambiguous import, deleted public content and an unavailable research service. Test the same trip as owner, editor, member, viewer and external reader. Verify timezone handling across midnight, local opening windows, party-size changes, currency rounding, venue hours marked unknown and accessibility information shown as unknown. QA records the fixture, expected result, actual result, release owner and corrective action.

**Service objectives for pilot engineering.** Target a usable mobile experience page within three seconds on a representative midrange phone and mobile connection; ordinary responses acknowledged within two seconds; background proposal work shows progress, timeout and retry. Record actual p50/p95 and failure counts. Use authenticated access for writes, scoped guest links, expiry and revocation, bounded model calls, idempotent jobs, server-side validation, versioned migrations and restore drills. Set per-study spend and human-review capacity limits before enabling automated runs. A provider outage degrades to creator content and manual choices.

# Delivery roadmap and business model

| Gate | Accountable role | Deliverable and exit criterion |
| - | - | - |
| Discovery readiness | Research lead | Approved consent, neutral interview script, case form, codebook, recruitment criteria and withdrawal rehearsal. No dependencies on a finished consumer app. |
| Discovery review | Product lead | Up to 24 cases; independent-group counts, contrary cases and one candidate barrier. Approve intervention or revise the problem. |
| Instrumented pilot | Engineering and design leads | Mobile link, stop-specific condition and fix, revision approval, outcome question, attributed stop correction, guest-led next outing and internal evidence review. Walk through control and treatment with test identities; verify isolation, counts and rollback. |
| Weekly operations | Research lead | Monitor missing events, respondent fatigue, costs and disputes. Review reports internally. Log founder involvement before interpreting conversions. |
| Six-week review | Product lead | Compare mature cohorts, investigate dropouts, record proceed/pivot/stop and the evidence that would reverse the decision. A larger independent cohort is required before claims of PMF. |

## Travel delivery reference

The initial travel plan estimated roughly **14–18 weeks** for a focused MVP built by a small team. Its five phase estimates sum to **16–18 weeks if run sequentially**. Treat 14 weeks as an overlapping scenario requiring explicit staffing and dependency review. The estimate covers the travel planning build. Discovery, social publishing, content operations and the six-week field observation need separate estimates. Travel work can reuse the pilot workspace and approval logic, so estimate the remaining work against verified functionality before committing dates.

| Travel phase | Source estimate | Deliverable and exit test |
| - | - | - |
| Foundation | 2 weeks | Confirm domain model, journeys, agent contracts, typed UI, test fixtures, provider access and source rights. Demonstrate authorization, revision checks and rollback on one minimal workspace. |
| Solo planner | 4–5 weeks | Authentication, intake, preferences, Companion, grounded search, board and itinerary draft. A solo user can create and revise a plan from incomplete intent. |
| Generative workspace | 3–4 weeks | Day editor and map, drag-and-drop and keyboard alternatives, diffs, revisions, feasibility checks and reactive updates. Chat and direct edits agree across all views. |
| Budget and collaboration | 4 weeks | Members, roles, comments, polls, per-person estimates, approvals and group coordination. Four travelers reach an auditable approved itinerary. |
| Proactive preparation | 3 weeks | Bounded monitoring, reminders, readiness issues, weather and closing-hour alerts. A known conflict produces one actionable alert and a revision-safe resolution. |

**Accountability.** Product/founder owns scope, user discovery, domain decisions and funding. A full-stack engineer owns the workspace, APIs, real-time views and access control. An AI/backend engineer owns orchestration, grounding, adapters, cost limits and evaluations. Design owns mobile usability, creator flow, component registry and decision previews. QA/evaluation owns regression fixtures, factuality, failure recovery and end-to-end acceptance. Pilot operations recruits creators, handles support and moderation and records assistance. A named research reviewer signs off findings. Individuals may cover multiple roles while preserving independent review of consequential claims.

**Acquisition experiment.** Give each creator a trackable experience link with creator attribution. Compare viewers who start a plan, groups who complete it and guests who later bring in another group by source. Let recipients inspect before signing up. Attribute first touch and initiating link separately; report unknown when cookies are unavailable. Do not buy broad traffic before groups demonstrate voluntary repeat use.

**Commercial hypothesis.** Keep participant access free in the pilot. After repeat use, offer a clearly priced organizer or creator tool to a separate cohort and ask for a real paid commitment; distinguish interest, trial and retained payment. Revenue hypotheses include recurring organizer tools and, later, disclosed transaction revenue. Booking, payment collection, emergency assistance and affiliate-biased recommendations are outside the pilot. A willingness-to-pay interview is not booked revenue.

## Access entitlements and pricing hypotheses

| Role | Rights in a Trip Workspace |
| - | - |
| Trip owner | Invite or remove members, assign roles, configure permitted decision rules, approve eligible changes, archive or request deletion. Another traveler’s personal acceptance and attendance remain their own. |
| Editor | Edit drafts, propose changes and apply eligible edits under group policy. Material shared edits still require the configured approval and revision checks. |
| Member | Submit preferences, vote, comment, suggest changes, see approved group information and control their own attendance and publication choices. |
| Viewer | Read the approved information exposed to the invited viewer. Private inputs, unreleased drafts and study records require separate authorization. |
| Creator and research operator | Authorship controls the experience post. Research operator controls consented study work. Neither role grants membership of a group that tries a public experience. |

The local field pilot gives participants the group functions needed to complete the study. The original SaaS tiers remain pricing hypotheses to test afterwards. **Free** could include limited active trips, solo planning, basic AI and public templates. **Plus** could add more active trips, group tools, uploads, advanced revisions, budget analysis and alerts. **Pro / Concierge** could add priority processing, richer monitoring and integrations, with human escalation only if staffed. Test organizer or creator willingness to pay with an actual offer and observe retained payment. Protect the guest’s ability to respond to an organizer’s invitation when testing a paid tier.

Meter model requests and tokens, workflows, travel search, maps, routes and weather, file extraction/storage, proactive checks, active trips, retained trip history and group-member limits. Specify who bears a shared action’s cost. Proposed pilot default is the workspace owner’s allocation, with one chargeable operation per unique request. Show usage and remaining capacity before expensive work. If a quota is exhausted, keep the approved itinerary readable, retain drafts and explain what action is available. Price experiments can use actively managed or completed trips as value units. Instrument provider and support costs alongside revenue before evaluating margins.

**Risks and owners.** Research owns selection bias, selective recall and participant pressure; mitigate with recent consecutive examples, negative cases and independent follow-ups. Product owns low frequency, creator supply and substitution by existing tools; compare ordinary-link behavior and creator effort. Engineering owns stale data, hallucination, private-field leaks and retry storms; enforce freshness, feasibility checks, scoped permissions and run limits. Operations owns content complaints and incident response; maintain a named duty owner, disable affected public links, suspend the implicated job, preserve minimal audit evidence and verify remediation before reopening.

**Pilot setup before recruiting.** The product lead recruits groups willing to consider an Indiranagar afternoon. For a partial outing, two participants must independently confirm that they were together at the same planned stop for it to count as a corroborated group outing. Keep the partial label. Count correction reuse only when the receiving group also reports trying the specific changed step. Research lead freezes the assignment schedule, acceptable contact cadence, retention periods and correction procedure. Engineering lead confirms venue data rights, sources, guest identity mechanism, consent-aware aggregation, model provider settings and cost ceiling. Creator lead secures permission to reproduce each initial guide and defines attribution on withdrawal. No public launch until ownership and escalation coverage are named.

## Recommended preparation for the first pilot

| Deliverable | Owner | What it should settle |
| - | - | - |
| One mobile prototype using a real, permissioned Bengaluru route | Design and creator leads | Test the public guide, private condition, change preview, explicit approval, correction preview and **Plan the next one** with an organizer and a guest on separate phones. Ask each to show what others can see and which revision they agreed to. Record where either person needs help. |
| A worked scoring example for a partial outing | Research and product leads | Before enrollment, agree how to classify a group that visits two of three stops, two people who give conflicting accounts and a group that goes but skips the published correction. Have two reviewers apply the definitions independently and resolve differences before freezing the study. |
| A guest access and recovery walkthrough | Engineering and design leads | Exercise a reopened invite, an expired or revoked link, a lost guest session and a retry after a poor connection. Document the recovery wording and what the guest can see. Confirm a recovery neither exposes a private condition nor creates a duplicate vote or workspace. |

# Expansion scope and source traceability

| Original capability | First usable scope | Possible expansion and release dependency |
| - | - | - |
| Travel Scout and Experience Explorer | Grounded discovery, imported candidates, structured cards and editable experiences people can repeat. | Trend discovery, deeper personalization and scenario comparisons after relevance and outcome evidence. AR navigation and VR previews require a separate device and usability case. |
| Itinerary Architect | One itinerary with days, proximity scheduling, revisions and feasibility checks. | Advanced optimization and broader disruption replanning after route quality, provider coverage and cost are demonstrated. |
| Budget Buddy | Planning estimates, meaningful breakdowns and budget warnings. | Actual spend, price alerts and spending limits after estimating quality and financial-data controls are shown. |
| Group Guru and Group Coordinator | Invites, comments, preferences, proposals, votes and one approved plan. | Expense splitting, receipt OCR, settlements and bank transaction feeds require consent, accounting, dispute handling and payment capabilities. |
| Packing Pro | Optional basic preparation checklist when travel MVP capacity permits. | Weather-adjusted packing and wearable health inputs require explicit user demand, platform support and permission. |
| Booking Bot | Save candidate bookings, record a user-supplied reservation reference or follow an outbound partner link. | Direct booking, card/bank payments, amendments, refunds and cancellation fulfilment require supplier agreements, recovery, reconciliation and staffed ownership. |
| Travel Companion | Day-of workspace, map and timestamped read-only access to any locally cached plan. | Full offline mode, voice, local recommendations and language assistance depend on coverage and reliable synchronization. |
| Safety Sentinel | The dedicated safety agent is deferred. Trip Watcher owns source-backed schedule, opening-hour and weather alerts that affect an itinerary. | Dedicated risk alerts, emergency information, service integrations and concierge escalation require specialist review and operational capacity. |
| Memory Curator | The dedicated memory agent is deferred. In the pilot, authors can write firsthand corrections and publish an attributed experience version. | Private journal, cost summaries and generated travel stories require separate evidence, consent and publication controls. A person reviews every public story. |

**Ownership of the source decisions.** The attached travel plan supplies the seven-stage lifecycle, Trip Workspace, specialist workflows, generative UI, controlled mutations, SaaS options, five-phase roadmap and Bali acceptance scenario. It summarizes three earlier inputs, *Isla – Features Set with AI Agentic Workflows – UPD*, *Isla – Mindtrip.AI Case Study* and *Isla – Previous Interaction with ChatGPT*. The linked PRD’s first edition supplies the social experience object, repeat-participation hypothesis, Bengaluru pilot, independent attendance evidence and research controls. This edition brings them together under the Isla product name. [Initial Isla travel plan](https://chatgpt.com/library?file_id=libfile_2bde2f4f084c819192240b53fa6fb695\&account_id=personal)

## Where the original requirements landed

| Source material | Requirements or test to consult |
| - | - |
| Travel plan §§1–5 and 19, product, case study, workspace and MVP | Product purpose and scope, the seven-stage lifecycle, T01–T11 and the participant screen contracts. Check that a source-backed place can move from research to the same approved itinerary on the timeline and map. |
| Travel plan §§6–11 and Appendices A–B, agents, UI, approvals, data and services | Companion and specialist responsibilities, the generative UI registry, canonical entities, planning transactions, and both architecture diagrams. Check that a stale change returns for review. |
| Travel plan §§12–18 and Appendix C, SaaS, screens, delivery, POC and evaluation | Access entitlements, the five travel delivery phases, the four-friend Bali walkthrough, travel metrics, and the deferred-capability table above. |
| Social PRD, product and participant experience | P01–P12, the Bengaluru Sunday example, public guide and private workspace boundaries, acquisition by creator link and guest-to-organizer conversion. |
| Social PRD, research and PMF | R01–R12, the six-week field protocol, event definitions, acceptance fixtures and decision forms. A reviewer should be able to trace a funding decision to a frozen cohort and its contrary cases. |

# Research and product operating forms

**Case intake:** study revision; group alias; case ID; source and permission; date suggested; intended date/window; who proposed; what concrete activity; expressed intent; actions taken; expected and actual outcome; reporter and independence; primary and secondary barrier; alternative explanation; intervention; unknowns; evidence IDs; reviewer; resolution.

**Experiment card:** question; falsifiable prediction; unit; inclusion and exclusions; control; treatment; assignment; expected mechanism; primary outcome; guardrails; maturity window; missing-data rule; decision threshold; cost ceiling; owner; start/end; stop conditions; amendments. Lock before first exposure.

**Decision log:** date; reviewer; question; decision and scope; counts with denominators; supporting and conflicting evidence; alternatives considered; assumptions still untested; next action and owner; review date; condition that would change the decision. Keep recommendations distinct from actions actually authorized.

**First use of these forms.** Ask the first eligible group for its three most recent concrete suggestions. A second reviewer should be able to reconstruct what people wanted, what they did and what remains unknown from those case records. Resolve gaps in intake before expanding recruitment.
