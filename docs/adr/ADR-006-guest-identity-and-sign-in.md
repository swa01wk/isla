# ADR-006: Guest identity and sign-in: in-house invite sessions with a personal recovery link; email magic links for account holders

Status: Accepted    Date: 2026-11-30
Owner: Tech lead · **Approved by the product owner on 2026-11-30** (Stage 2a thread; Q-32, auth)

**Context.** A guest responds after consenting to join, without a full account; later edits use a scoped session; Isla never asks for contact upload (R-21). A guest who loses their session or reopens the invite on another device recovers access without exposing a private condition or creating a duplicate vote or workspace (R-22). Invite links can expire or be revoked, and revocation is immediate, including on open old screens (R-20, NFR-05). Writes require authentication (NFR-05). Adults only, confirmed at consent by self-declaration (R-90, A-29). The accepted answer to Q-32 (A-32) is a scoped, revocable invite session with a recovery link for guests, and passwordless sign-in for creators and organizers. No fingerprinting (NFR-12).

**Decision.**
- **Account holders** (creators, organizers, and guests who upgrade): email **magic link**. Single use, valid 15 minutes, stored as a hash. Consuming it creates a server-side session.
- **Sessions:** a row in `core.auth_session`, referenced by an opaque random cookie (`HttpOnly`, `Secure`, `SameSite=Lax`). Rolling expiry (14 days for accounts, 30 days for guest sessions; tunable). Revocation deletes the row, so it is immediate. Cookie-authenticated writes also carry a CSRF token.
- **Guests:** opening a valid invite shows the plan and a join step: display name, participation consent and an 18+ self-declaration (R-90, A-29). Joining creates a guest user and a session **scoped to that workspace**; it cannot read any other workspace.
- **Recovery link:** at join, the guest sees a personal recovery link once, with "copy" and "send to myself" (the device's share sheet) and an optional email field to have it sent. The link is a bearer token scoped to that guest and workspace, stored hashed. Using it creates a fresh guest session for the same member: their own response and condition reappear and nothing is duplicated (R-22). The guest can regenerate it, which revokes the old one; leaving or removal revokes it.
- **Reopened invite on a new device:** the page offers "I've joined before: use my personal link or email it to me" and "Join as someone new". Joining as someone new creates a different member who cannot see the first guest's condition (R-22, second criterion). Join is idempotent per session and idempotency key.
- **Upgrade:** a guest who wants to own a workspace (Plan the next one, R-77) adds an email and confirms a magic link; the guest user becomes an account with the same user ID, so history and attribution stay attached.
- **Staff** (operator, editor, creator lead, research roles, product lead): magic link plus a TOTP second factor, roles granted explicitly in `core.staff_role`, shorter sessions.
- **Every request** re-checks session, membership, role and invite validity on the server; SSE streams re-check before each batch and close when access ends (NFR-05, NFR-06).
- **Not collected:** phone numbers, contacts, device fingerprints.

**Alternatives.**
- *Managed identity provider (Cognito, Clerk, Auth0) for account holders:* guests would still need in-house invite sessions, so it adds a vendor without removing the hard part; some providers store data outside India. Rejected.
- *Phone OTP for everyone:* familiar in India, but collects phone numbers, costs per code, needs DLT sender registration for SMS, and raises the joining barrier for guests. Rejected.

**Consequences.**
- Easier: one session model for guests and accounts; recovery never needs a phone number or an account.
- Harder: we own security-sensitive code (token generation, hashing, expiry, CSRF). It gets threat-modelled in SECURITY.md (Stage 2b) and tested in M0.
- Must now: the guest access and recovery walkthrough the PRD recommends (*Recommended preparation*) becomes an E2E test set: reopened invite, expired or revoked link, lost session, retry after a poor connection.

**Verification.** R-22 criteria; NFR-05 (an already-open page whose invite was revoked gets a permission error on its next action); NFR-29 role matrix (owner, member, removed member, external reader).

**Rollback.** Sessions are behind an `identity` module interface; an external provider could later replace the magic-link part without changing guest sessions.
