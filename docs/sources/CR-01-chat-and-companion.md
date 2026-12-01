# CR-01: Chat space and Companion conversation

Received 2026-12-02 from the product owner, in the Stage 2c review thread. Stored unchanged (PROCESS.md, *Change control* step 1). The impact analysis is [plans/changes/CR-01-impact.md](../../plans/changes/CR-01-impact.md).

## The request, verbatim

> **2026-12-01 23:59 IST:** do we have chatspace?

> **2026-12-02 00:03 IST:** we want them sort of like how airbnb has right, there its between guest and host its 1 to 1 irrespective of solo or group ; here host and all guests, and also here we planning the entire experience right, places visiting and travelling etc -> we definitely need chatspace and agent interaction for both solo and group thats the driving factor, if we share the link to whatsapp how are we retaining the users here?

> **2026-12-02 02:40 IST:** i agree with your recommendations you can start with these changes

## Recommendations the product owner agreed to (2026-12-02)

These were proposed by the tech lead in reply to the second message and accepted in the third. They scope the request; they are not yet requirements.

1. **Who is in the chat.** One group chat per plan, with the host (organizer) and all guests.
2. **How the Companion takes part.** Each person also has a private Companion chat, where their own limits stay. The Companion answers in the group chat when someone @mentions it, and never quotes anyone's private limit there.
3. **What "solo" means.** One person planning a local outing in Bengaluru with the Companion. Planning trips elsewhere stays out (X-01, the Bali proof of concept).
4. **How to proceed.** Record the request as CR-01 and run the full impact analysis, changing no baselined doc until the product owner approves the scope and date impact.

Not decided in the thread: 1:1 messages between the host and one guest (asked, not answered). The impact analysis carries it as an open question.
