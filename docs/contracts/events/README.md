# Event contracts

Version **0.1.0** (draft, Stage 2a). Rules: [ADR-015](../../adr/ADR-015-contract-schemas-and-versioning.md). Delivery: transactional outbox, at least once, consumers deduplicate by `event_id` ([ADR-005](../../adr/ADR-005-postgres-job-queue-leases-fencing.md), [ADR-013](../../adr/ADR-013-authoritative-state-and-transactions.md)).

| Schema | Holds | Read by |
|---|---|---|
| [domain-event.schema.json](domain-event.schema.json) | Every state change's event, with a typed payload per `type` | Workers: projectors, streams, notifications, analytics projector, consent filter |
| [execution-event.schema.json](execution-event.schema.json) | Agent-run events (`ExecutionEvent`) | Run stream (projected to AG-UI), `agent_control`, operators |
| [analytics-event.schema.json](analytics-event.schema.json) | Pilot product analytics with the PRD envelope | `research-api` metrics (KPI queries) |

**Privacy rule for every event:** no private condition values, private notes, budgets of named people, message bodies, addresses, raw page text or raw prompts (NFR-08, R-114). Domain events may carry internal user and member IDs because the outbox is internal; analytics events carry only pseudonymous keys, and per-viewer streams strip IDs a viewer may not see.

## Domain events

Naming: past-tense PascalCase. `aggregate_seq` equals the aggregate's `row_version` after the change.

| Type | Aggregate | Producer | Consumers |
|---|---|---|---|
| `ConsentChanged` | user | `consent` | consent_filter, analytics, notifications |
| `WithdrawalRequested` | user | `consent` | research-api withdrawal, consent_filter |
| `ExperienceVersionPublished` | experience | `publishing` | public_pages, workspaces (review notice), analytics, creator_insights |
| `ExperienceUnpublished` | experience | `publishing` | public_pages (purge), moderation |
| `ExperienceListed` | experience | `publishing` | public_pages |
| `MediaRemoved` | experience | `publishing` | public_pages (purge renditions) |
| `WorkspaceCreated` | workspace | `workspaces` | analytics, study, streams |
| `InviteCreated` | workspace | `workspaces` | streams |
| `InviteRevoked` | workspace | `workspaces` | streams (close guest streams) |
| `MemberJoined` | workspace | `workspaces` | streams, analytics, notifications |
| `MemberLeft` | workspace | `workspaces` | constraints, proposals (stale), streams, jobs (revalidate) |
| `MemberRemoved` | workspace | `workspaces` | constraints, proposals (stale), streams, jobs (revalidate) |
| `WorkspaceClosed` | workspace | `workspaces` | outcomes (cancel prompts), streams, analytics |
| `SourceVersionSuperseded` | workspace | `workspaces` | streams (review notice), notifications |
| `GroupConstraintsUpdated` | workspace | `constraints` | proposals (stale check), streams |
| `ConditionSet` | workspace | `constraints` | proposals, streams (count only) |
| `ConditionWithdrawn` | workspace | `constraints` | proposals, streams |
| `ProposalRequested` | workspace | `proposals` | agent_control (admission) |
| `ProposalPresented` | workspace | `proposals` | streams, notifications, analytics (render beacon confirms) |
| `ProposalBlocked` | workspace | `proposals` | streams, notifications |
| `ProposalClosed` | workspace | `proposals` | streams |
| `ResponseRecorded` | workspace | `proposals` | streams, analytics, notifications |
| `RevisionCommitted` | workspace | `revisions` | streams, notifications (affected only), analytics, day_of |
| `VenueStatusChanged` | venue | `catalogue` | day_of, streams |
| `OutcomePromptIssued` | workspace | `outcomes` | notifications |
| `AttendanceReported` | workspace | `outcomes` | outcomes (reconcile), consent_filter, analytics |
| `OutcomeReconciled` | workspace | `outcomes` | analytics, consent_filter |
| `ContentReported` | moderation_case | `moderation` | public_pages (hide if personal), notifications (operator) |
| `ModerationDecided` | moderation_case | `moderation` | public_pages, publishing |
| `UserBlocked` | user | `moderation` | identity (revoke sessions), workspaces |
| `KillSwitchChanged` | kill_switch | `moderation` | agent_control, platform, public_pages |
| `NotificationQueued` | notification | `notifications` | notifications (dispatch) |
| `NotificationSent` | notification | `notifications` | — |
| `NotificationOutcomeUnknown` | notification | `notifications` | operator view |
| `NotificationSuppressed` | notification | `notifications` | — |
| `StudyRevisionFrozen` | study | `study` | workspaces (assignment gating), analytics |
| `StudyAmended` | study | `study` | metrics, briefs |
| `GroupAssigned` | study | `study` | workspaces (feature gating) |
| `OfferExposed` | study | `study` | analytics |
| `InterventionLogged` | study | `study` | analytics, briefs |
| `EvidenceIngested` | evidence | `evidence_intake` | cases |
| `EvidenceQuarantined` | evidence | `evidence_intake` | operator view |
| `EvidenceWithdrawn` | evidence | `withdrawal` | briefs (flag), snapshots, cases |
| `CaseUpdated` | case | `cases` | briefs (flag dependent) |
| `ReviewRecorded` | review | `review` | cases, coding, briefs, analytics (claim_reviewed) |
| `SnapshotFrozen` | snapshot | `snapshots` | metrics, briefs |
| `BriefStatusChanged` | brief | `briefs` | research_console |
| `DecisionRecorded` | decision | `decision_log` | research_console |
| `UsageRecorded` | usage | `metering` | metrics (cost) |

## Execution events

`RunCreated`, `RunAdmitted`, `TaskDispatched`, `AgentStarted`, `StepStarted`, `StepFinished`, `ModelInvoked`, `ToolRequested`, `ToolAuthorized`, `ToolDenied`, `ToolCompleted`, `ArtifactProduced`, `TaskResultProposed`, `TaskAccepted`, `TaskRejected`, `TaskFailed`, `BudgetExhausted`, `TaskCancelled`. Meaning and lifecycle: [AGENT_ARCHITECTURE.md, Lifecycle](../../architecture/AGENT_ARCHITECTURE.md#lifecycle-and-state-owners). Projection to AG-UI: [agui/README.md](../agui/README.md).

## Analytics events

The PRD's pilot event families (*Event contract*), emitted only at these triggers (R-115). A model invocation is never a conversion. Author previews, staff test traffic, bots and demo content are stored with `excluded` set and never counted. KPI definitions and the events each is measured by are owned by [REQUIREMENTS.md, KPIs](../../product/REQUIREMENTS.md#kpis). Every event named there for KPI-02–KPI-12 exists in this schema (checked 2026-12-01). KPI-01 and KPI-05 come from coded cases and paired comparisons in `research-api`; KPI-10 comes from `ops.usage_record`. Dashboards are in OBSERVABILITY.md (Stage 2b).

| Event | Authoritative trigger |
|---|---|
| `experience_viewed` | Public page rendered for a non-author, non-staff viewer (client beacon validated by server) |
| `try_started` | Workspace committed from Try this |
| `invite_opened` | Valid invite opened |
| `proposal_presented` | Options rendered to a member (client beacon validated against the presented proposal) |
| `member_responded` | Response persisted |
| `revision_approved` | Agreed revision committed |
| `attendance_reported` | Individual report submitted |
| `outcome_reconciled` | Derived outcome status computed |
| `version_published` | Explicit publish |
| `followup_initiated` | A distinct new workspace attributable to a prior participant is created |
| `correction_options_seen` | Both routes visible in a consented group context |
| `correction_selected` | A person selects the corrected version (workspace created from it) |
| `followup_responded` | First deliberate non-owner response in a former guest's new workspace |
| `corrected_step_reported` | Participant's yes/no/skip about the specific correction |
| `operator_intervened` | Operator logs an intervention, including off-platform reminders |
| `consent_changed` | Consent given or withdrawn |
| `claim_reviewed` | Reviewer acts on a claim |

