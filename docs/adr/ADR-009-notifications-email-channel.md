# ADR-009: External notifications by opted-in email through Amazon SES; in-product inbox first

Status: Accepted; amended 2026-12-02 by CR-01 (chat digest)    Date: 2026-11-30
Owner: Tech lead · Decided by the tech lead (Stage 2a; Q-11 channel). Quiet hours are the research lead's to freeze with the study (A-11).

**Context.** Updates appear in the product first; external notifications need opt-in to the channel and one of three reasons: personal invitation, material change or outcome request (R-83). Duplicates are suppressed, quiet hours and opt-outs respected, human invitations distinguishable from researcher reminders, no streaks or pressure (R-84). At most one neutral outcome reminder (R-67). A-11 accepted one opt-in channel, web push or email, with quiet hours 21:00–09:00 IST. Isla does not integrate with WhatsApp, calendars or contacts (X-09).

**Decision.**
- **In-product inbox** for every notification (`core.notification`, `channel = in_product`), shown on the next visit and on the workspace stream.
- **One external channel: email via Amazon SES** (ap-south-1), sent only when the user has opted in to email and the notification's reason is `personal_invitation`, `material_change` or `outcome_request`. Researcher reminders are labelled "from the Isla research team" (R-84).
- **Address:** account holders already have one (magic link). A guest can add an email only by choice (the recovery-link email in ADR-006, or opt-in from settings). No email, no external notification.
- **Dedupe:** unique `dedupe_key` = reason + operation + revision + recipient. A second trigger for the same material change is suppressed (R-84).
- **Quiet hours:** non-urgent sends due between 21:00 and 09:00 Asia/Kolkata are deferred to 09:00 (A-11; the research lead may change the window at study freeze, R-91).
- **Effects and receipts:** SES message ID is the receipt; a timeout without a receipt leaves the send *unknown* and it is not retried automatically (ADR-005).
- **Unsubscribe:** every email has a one-click opt-out that takes effect before the next send.

**Alternatives.**
- *Web push:* on iOS it requires installing the site to the home screen, which most guests arriving by link will not do. Rejected for the pilot.
- *SMS or WhatsApp:* phone numbers, per-message cost, sender registration, and WhatsApp is out of scope (X-09). Rejected.

**Consequences.**
- Easier: one provider shared with sign-in; deliverability handled by SES.
- Harder: guests without email get only in-product updates; organizers keep using their group chat to nudge, which is the PRD's intended distribution channel.
- Must now: SES production access and a verified sending domain with SPF, DKIM and DMARC before staging (ADR-002).

**Verification.** R-83 (no opt-in → no email); R-84 (two triggers → one notification; quiet-hours deferral; research label); R-67 (exactly one reminder, including after a timeout).

**Rollback.** The `notifications` module has a channel interface; adding web push later is additive.

**Amendment, 2026-12-02 (CR-01, applied with [ADR-036](ADR-036-messaging-on-our-stack.md) and [ADR-037](ADR-037-companion-memory-map.md)).**
- **Chat stays in the product by default (R-83, R-145):** unread counts and mentions in the inbox (S-30) and on the plan; no notification per message, in product or by email.
- **One optional chat digest email (Q-42):** its own opt-in (`chat_digest_opt_in`, separate from the email opt-in above), reason `chat_digest`. At most one per person per day, sent at 19:00 Asia/Kolkata (before quiet hours) when the person has unread group messages since their last digest; dedupe key = `chat_digest` + recipient + local date (R-84). Never sent during quiet hours; a digest due inside them is skipped, not deferred, so there is never a second one that day.
- **Content:** plan names, unread counts and whether you were mentioned, with a link to the plan. **No message text, no private chat, no Companion reply**, so nothing a member wrote leaves Isla by email (NFR-08, R-141).
- R-83's three reasons still govern every other external notification.
- Verification adds: 12 unread messages with digest opt-in → one email that day, outside quiet hours; no opt-in → none; the digest body contains no message text (NFR-08 scan).
