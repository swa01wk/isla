"""CR-01 screens S-48–S-52 and their state variants, plus the J-11 solo variants of S-10 and S-49. Full fidelity, 360 px.

Specified in UI_DESIGN.md (CR-01 rows of the screen tables, state matrix, navigation with the Chat tab).
"""
from chat import *
from screens_b import ws_top

S = {}

SOLO_TITLE = "Saturday at Ulsoor"
SOLO_DATE = "Sat 20 Dec"


def reg(key, title, h):
    def d(fn):
        S[key] = (title, fn, h)
        return fn
    return d


def bottom(comp, tab="chat", **kw):
    CAP["chatbottom"] = comp
    return f'<div style="margin-top:auto;position:sticky;bottom:0;z-index:2">{comp}{tabbar(tab, **kw) if tab else ""}</div>'


def sheet(inner, label):
    return (f'<section aria-label="{label}" style="margin:0 -16px -16px;padding:16px 16px 20px;background:{T["surface"]};border-radius:16px 16px 0 0;'
            f'box-shadow:{E3};display:flex;flex-direction:column;gap:8px">{inner}</section>')


# ---------------- S-48 Group chat ----------------
@reg("S-48", "Group chat", 1500)
def s48():
    body = (notice('<a href="#unread" style="color:#1A56A8;font-weight:600">Jump to first unread</a> · 3 new · you were mentioned once', "info", "chat")
            + log(group_thread()))
    return phone("Group chat", body, chat_top(), bottom(composer()), h=1500)


@reg("S-48-mention", "Group chat · @mention and Isla replying", 1100)
def s48mention():
    tail = [msg("Meera", "10:12 am", "Paper Kite opens at 11 on Sundays, I called them", own=True),
            msg("Kabir", "10:13 am", '<a href="#" style="color:{0};font-weight:600;text-decoration:none">@Isla</a> what time would we finish with option A?'.format(T["info"])),
            isla_working()]
    picker = (f'<div role="listbox" aria-label="Mention someone" style="margin:0 12px;border:1px solid {T["border_strong"]};border-radius:12px;background:{T["surface"]};box-shadow:{E2};overflow:hidden">'
              + "".join(f'<div role="option" aria-selected="{"true" if i == 0 else "false"}" style="display:flex;gap:10px;align-items:center;min-height:48px;padding:6px 12px;'
                        f'background:{T["primary_soft"] if i == 0 else T["surface"]};border-bottom:1px solid {T["border"]}">{avatar(n)}'
                        f'<span style="flex:1;font-size:15px;font-weight:600">{lbl}</span><span style="font-size:12px;color:{T["subtle"]}">{sub}</span></div>'
                        for i, (n, lbl, sub) in enumerate([("Isla", "@Isla", "Companion · reads the last 30 messages"), ("Divya", "@Divya", "Member"), ("Arjun", "@Arjun", "Member")]))
              + "</div>")
    comp = composer(value="@I", hint="↑↓ to choose, Enter to insert")
    body = log(group_thread(unread=False)[-3:] + tail) + cap("The Companion reads at most the last 30 messages, and only when someone mentions it. A mention never commits anything.")
    return phone("Mention", body, chat_top(), bottom(f'<div style="background:{T["sunken"]};padding-top:8px">{picker}</div>' + comp), h=1100)


@reg("S-48-limits", "Group chat · Isla can't reply, send failed", 1000)
def s48limits():
    rec = (f'<p role="status" style="margin:0;align-self:center;display:inline-flex;gap:6px;align-items:center;padding:4px 10px;border-radius:999px;background:{T["ink"]};'
           f'color:#fff;font-size:12px;line-height:16px;font-weight:600">{icon("spinner", 14, "#FFFFFF", 2.25)}Reconnecting…</p>')
    items = [msg("Kabir", "6:40 pm", '<a href="#" style="color:{0};font-weight:600;text-decoration:none">@Isla</a> any brunch place near the park instead?'.format(T["info"])),
             isla("6:40 pm", "I've reached today's limit for this plan. I'll be able to reply again tomorrow. The plan and its options still work as usual."),
             msg("Divya", "6:52 pm", '<a href="#" style="color:{0};font-weight:600;text-decoration:none">@Isla</a> is Kaapi Katte step-free?'.format(T["info"])),
             isla("6:52 pm", "Isla can't reply right now. You can keep chatting, and the plan is unchanged."),
             msg("Meera", "6:55 pm", "I'll check with them tomorrow", own=True, state="failed"),
             msg("Meera", "6:56 pm", "Night all", own=True, state="sending")]
    body = (rec + log(items)
            + card(cap("Other states") + f'<ul style="margin:0;padding-left:18px;font-size:14px;line-height:22px;color:{T["muted"]}">'
                   f'<li><strong>Rate-limited:</strong> “Slow down a little”</li><li><strong>Posting switched off:</strong> “Chat is paused for this plan”; reading continues</li>'
                   f'<li><strong>Access ended:</strong> read-only with the reason, no composer</li><li><strong>Empty:</strong> “No messages yet. Say hello, or type @Isla to ask the Companion”</li></ul>', pad=12, gap=4))
    return phone("Chat limits", body, chat_top(), bottom(composer()), h=1000)


@reg("S-48-offline", "Group chat · offline on the day", 960)
def s48offline():
    ban = (f'<div role="status" style="display:flex;gap:8px;align-items:center;padding:10px 16px;background:{T["ink"]};color:#fff;font-size:14px;line-height:20px">'
           f'{icon("offline", 18, "#FFFFFF")}<span class="tn">Offline · last refreshed 10:05 am</span></div>')
    items = [divider_label("Today, Sun 7 Dec"),
             sysmsg("Agreed: revision 2", "check", F("S-22")),
             msg("Rohan", "8:24 am", "At Hoysala, got the table by the window"),
             msg("Kabir", "8:31 am", "5 min away, parking the scooter"),
             msg("Meera", "9:58 am", "Heading to Kaapi Katte now", own=True),
             msg("Divya", "10:03 am", "Running 10 late, start without me")]
    body = log(items, "Group chat messages, cached") + cap("Cached group messages only, read-only. Nothing you type offline is saved to send later. Private chats are never cached.")
    return phone("Chat offline", body, topbar("Today · " + PLAN_TITLE, sub="Group chat") + ban,
                 bottom(composer(disabled_reason="You're offline. Messages can't be sent until you reconnect."), unread=0, mention=False), h=960)


@reg("S-48-actions", "Group chat · message actions", 1000)
def s48actions():
    items = [msg("Kabir", "10:20 am", "Divya's flat is the one above the bakery on 12th Main, we could all meet there after"),
             msg("Meera", "10:21 am", "Let's keep it to the plan", own=True),
             msg("Arjun", "10:22 am", "", state="hidden")]
    s = sheet(cap("Message from Kabir · 10:20 am")
              + f'<button type="button" style="display:flex;gap:10px;align-items:center;min-height:48px;padding:0 12px;border:0;border-radius:10px;background:{T["sunken"]};color:{T["ink"]};font-size:16px;font-weight:600;font-family:{BODY_FONT}">{icon("copy", 20)}Copy text</button>'
              + f'<a href="{F("S-51")}" style="display:flex;gap:10px;align-items:center;min-height:48px;padding:0 12px;border-radius:10px;background:{T["danger_bg"]};color:{T["danger_text"]};font-size:16px;font-weight:600;text-decoration:none">{icon("flag", 20, T["danger_text"])}Report this message</a>'
              + btn("Cancel", None, "ghost")
              + cap("On your own messages: Edit and Delete. Deleted messages show “Message deleted” to everyone."), "Message actions")
    body = log(items) + f'<div style="flex:1;min-height:40px"></div>' + s
    return phone("Message actions", body, chat_top(), "", h=1000)


# ---------------- S-49 Companion private chat ----------------
def private_top(title=PLAN_TITLE):
    return topbar("Ask Isla privately", back=F("S-10"), sub=title) + only_you_banner("Only you see this · Isla never posts this to the group")


def suggested_condition():
    return (f'<article aria-label="Suggested condition" style="max-width:290px;border:1px solid {T["private"]};border-radius:12px;background:{T["private_bg"]};padding:12px;display:flex;flex-direction:column;gap:8px">'
            f'<p style="margin:0;display:flex;gap:6px;align-items:center;font-size:12px;line-height:16px;font-weight:700;color:{T["private"]}">{icon("lock", 14, T["private"])}SUGGESTED CONDITION</p>'
            f'<p style="margin:0;font-size:15px;line-height:22px;font-weight:600">At most ₹400 per person at Roastery Lane</p>'
            + radios("How firm?", [("Hard limit", ""), ("Preference", "")], "firm", 0, vertical=False)
            + row(btn("Save", F("S-15"), "primary", False, "check", False), btn("Not now", None, "ghost", False, None, False))
            + cap("Nothing is saved until you press Save. The group only sees that someone has a condition on this stop.") + "</article>")


@reg("S-49", "Companion private chat", 1300)
def s49():
    items = [isla("9:44 am", "Ask me anything about this plan. Only you see this chat."),
             msg("Meera", "9:45 am", "honestly the tasting flight is too much for me this month, anything under 400 is fine", own=True),
             isla("9:45 am", "Understood. Want me to save that as a private condition on Roastery Lane?", suggested_condition()),
             msg("Meera", "9:47 am", "saved. are there options that would fit?", own=True),
             isla_working("Looking for the smallest change to Roastery Lane…")]
    body = log(items, "Your private chat with Isla")
    return phone("Ask Isla privately", body, private_top(), bottom(composer("Message Isla privately", "pm", "Only you see this"), "more"), h=1300)


@reg("S-49-memory", "Companion private chat · options and a memory suggestion", 1340)
def s49memory():
    opt = (f'<article style="max-width:290px;border:1px dashed {T["proposed_border"]};border-radius:12px;background:{T["surface"]};padding:12px;display:flex;flex-direction:column;gap:8px">'
           + row(badge("Option A", "proposed"), cap("for the whole group")) + f'<p style="margin:0;font-size:15px;line-height:22px;font-weight:600">Swap to Kaapi Katte</p>'
           + private_panel(row(fit("fits")) + small("₹120–160 per person fits your ₹400 limit."), "Your fit · only you see this")
           + btn("See both options", F("S-16"), "primary", True, None, False) + "</article>")
    mem = (f'<article aria-label="Memory suggestion" style="max-width:290px;border:1px solid {T["private"]};border-radius:12px;background:{T["surface"]};padding:12px;display:flex;flex-direction:column;gap:8px">'
           f'<p style="margin:0;display:flex;gap:6px;align-items:center;font-size:12px;line-height:16px;font-weight:700;color:{T["private"]}">{icon("brain", 14, T["private"])}REMEMBER THIS?</p>'
           f'<p style="margin:0;font-size:15px;line-height:22px;font-weight:600">You prefer quiet places for coffee</p>'
           + small("Isla would use it in your future plans. Only you see it, and you can edit or delete it any time.")
           + row(btn("Remember", None, "primary", False, None, False), btn("No", None, "ghost", False, None, False))
           + f'<p style="margin:0;font-size:13px;line-height:18px;color:{T["muted"]}">Memory is off for you. Remember turns it on. <a href="{V("S-52-off")}">What memory does</a></p></article>')
    items = [msg("Meera", "9:47 am", "are there options that would fit?", own=True),
             isla("9:50 am", "Two smaller changes are now on the plan for everyone. This one fits your limit:", opt),
             msg("Meera", "9:52 am", "nice. also I always prefer the quieter places, the flight bar is so loud", own=True),
             isla("9:52 am", "Noted for this plan.", mem)]
    body = log(items, "Your private chat with Isla") + cap("Cap reached: “I've reached today's limit for you.” Offline: “You're offline” (private chat is never cached).")
    return phone("Options and memory", body, private_top(), bottom(composer("Message Isla privately", "pm", "Only you see this"), "more"), h=1340)


@reg("S-49-solo", "Companion private chat · solo plan", 960)
def s49solo():
    items = [isla("4:10 pm", "Ask me anything about this plan. Only you see this chat."),
             msg("Meera", "4:12 pm", "will the lake walk be ok if it rains?", own=True),
             isla("4:12 pm", "The Ulsoor Lake promenade has little cover, per the venue catalogue. If rain looks likely I can suggest a covered stop nearby. Want options?",
                  "", mem_chips("Quiet places (you)", private=True))]
    body = log(items, "Your private chat with Isla") + cap("Same screen as in a group plan. In a solo plan nobody else is in the plan yet; inviting people later keeps this chat private.")
    return phone("Solo private chat", body, private_top(SOLO_TITLE), bottom(composer("Message Isla privately", "pm", "Only you see this"), "more", unread=0, mention=False), h=960)


# ---------------- S-50 Plan an outing ----------------
def draft_list(compact=False):
    choice = radios("Which Filter House?", [("Filter House, 12th Main", "0.4 km from the lake"), ("Filter House, Double Road", "1.6 km")], "fh50", 0)
    return (f'<section aria-label="Draft stops" style="border:1px solid {T["border"]};border-radius:16px;background:{T["surface"]};padding:12px;display:flex;flex-direction:column;gap:8px">'
            + row(badge("Draft · not a plan yet", "proposed"), cap("3 stops"), justify="space-between")
            + f'<ol style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            + f'<li style="list-style:none">{card(row(stepnum(1, "proposed"), col(p("<strong>Idli at Filter House</strong>", 15), small("Two places match. Pick one."), gap=0)) + ("" if compact else choice), pad=10, gap=8, border=T["proposed_border"], dashed=True)}</li>'
            + f'<li style="list-style:none">{card(row(stepnum(2), col(p("<strong>Ulsoor Lake promenade walk</strong>", 15), small("Matched · source: venue catalogue"), gap=0)), pad=10)}</li>'
            + f'<li style="list-style:none">{card(row(stepnum(3, "muted"), col(p("<strong>Chaat at Sri Sagar stall</strong>", 15), small("Not found. Enter where it is."), gap=0)) + ("" if compact else field("Street or landmark", "", "e.g. near the lake's north gate", "", "u50")), pad=10, gap=8)}</li></ol>'
            + "</section>")


def check_bar(note="Nothing is created until you check the stops."):
    return (f'<div style="padding:10px 16px;background:{T["surface"]};border-top:1px solid {T["border"]};display:flex;flex-direction:column;gap:6px">'
            + btn("Check these stops", F("S-29"), "primary", True, None, False) + cap(note) + "</div>")


def solo_top(sub="Only you so far. Nobody is invited until you share it."):
    return topbar("Plan an outing", back=F("S-33"), sub=sub)


@reg("S-50", "Plan an outing", 1500)
def s50():
    items = [isla("4:02 pm", "Tell Isla where you'd like to go, and when."),
             msg("Meera", "4:03 pm", "saturday morning near ulsoor. idli somewhere, a walk by the lake, then chaat. nothing too loud", own=True),
             isla("4:03 pm", "Here's a first draft. Check the stops below; one needs a choice and one I couldn't find.", draft_list(),
                  mem_chips("Quiet places (you)", "Vegetarian (you)", private=True))]
    body = log(items, "Conversation with Isla") + cap("The plan will be yours. Isla used your memory because it's on; the chips say what.")
    return phone("Plan an outing", body, solo_top(), bottom(check_bar() + composer("Tell Isla more", "po", ""), None), h=1500)


@reg("S-50-empty", "Plan an outing · start", 820)
def s50empty():
    body = (col(h("Plan an outing", 1, 22), small("Talk it through with Isla. It drafts the stops as you go; you check them before anything is created."), gap=6)
            + log([isla("", "Tell Isla where you'd like to go, and when.")], "Conversation with Isla")
            + card(small("Rather type the stops yourself?") + link("Enter stops myself", F("S-29"), 14), pad=12, gap=4)
            + cap("Signed out? You'll sign in first and come back here with your words kept."))
    return phone("Plan an outing start", body, solo_top(), bottom(composer("Where and when?", "po0", ""), None), h=820)


@reg("S-50-unavailable", "Plan an outing · Isla unavailable", 1080)
def s50unavail():
    items = [msg("Meera", "4:03 pm", "saturday morning near ulsoor. idli, lake walk, then chaat", own=True),
             isla("4:03 pm", "Isla can't reply right now. Enter your stops yourself; your message stays here beside them.")]
    manual = card(h("Your stops", 2, 16)
                  + field("Stop 1", "Idli at Filter House", "", "", "m1") + field("Stop 2", "Ulsoor Lake walk", "", "", "m2") + field("Stop 3", "", "Name or landmark", "", "m3")
                  + btn("Add a stop", None, "secondary", True, "plus", False), gap=10)
    body = log(items, "Conversation with Isla") + manual
    return phone("Isla unavailable", body, solo_top(), bottom(check_bar("You'll check each stop before the plan is created."), None), h=1080)


@reg("S-50-next", "Plan an outing · from Plan the next one", 1260)
def s50next():
    dl = draft_list(compact=True)
    items = [isla("7:40 pm", "Tell Isla where you'd like to go, and when."),
             msg("Meera", "7:41 pm", "saturday: idli at filter house, then the ulsoor lake walk, end with chaat at sri sagar stall", own=True),
             isla("7:41 pm", "Here's a draft. Check these stops: one needs a choice and one I couldn't find.", dl, mem_chips("Quiet places (you)", private=True))]
    body = (notice("A new plan you'll own. No one from “Sunday in Indiranagar” is added; you choose whom to invite.", "agreed", "check")
            + log(items, "Conversation with Isla")
            + card(row(icon("mail", 20, T["info"]), small("You joined as a guest. Confirm an email so this plan is yours."), align="flex-start")
                   + link("Confirm my email", F("S-05"), 14), bg=T["info_bg"], border=T["info_bg"], pad=12, gap=6))
    return phone("Plan the next one by talking", body, topbar("New outing", back=F("S-28"), sub="Talk it through with Isla"),
                 bottom(check_bar("Closing before you check the stops creates nothing.") + composer("Tell Isla more", "pn", ""), None), h=1260)


# ---------------- S-51 Report a message ----------------
@reg("S-51", "Report a message", 1000)
def s51():
    q = (f'<blockquote style="margin:0;padding:12px;border-left:0;border:1px solid {T["border"]};border-radius:12px;background:{T["surface"]};display:flex;gap:8px">'
         f'{avatar("Kabir")}<div><p style="margin:0;font-size:12px;line-height:16px;color:{T["subtle"]}"><strong style="color:{T["ink"]}">Kabir</strong> · 10:20 am</p>'
         f'<p style="margin:2px 0 0;font-size:15px;line-height:22px">Divya\'s flat is the one above the bakery on 12th Main, we could all meet there after</p></div></blockquote>')
    body = (h("Report this message", 1, 22) + q
            + radios("What's wrong?", [("It exposes someone's personal details", "Hidden for everyone right away while we check"),
                                        ("It's abusive or harassing", ""), ("It's spam", ""), ("Something else", "")], "mr", 0)
            + textarea("Anything we should know? (optional)", "", "A short note is enough", "", "mrn", 2)
            + notice("The Isla team sees only this message, who sent it and when. Not the rest of the chat, and not the plan.", "neutral", "shield"))
    bar = actionbar(btn("Send report", V("S-51-sent")), btn("Cancel", F("S-48"), "ghost"))
    return phone("Report a message", body, topbar("Report", back=F("S-48")), bar, h=1000)


@reg("S-51-sent", "Report a message · sent", 640)
def s51sent():
    body = (row(icon("check", 28, T["agreed"], 2.25), h("Report sent", 1, 22))
            + card(p("<strong>Case M-3107</strong>") + small("Because it exposes personal details, the message now shows “Hidden while we check a report” to everyone. We won't tell Kabir who reported it."), gap=6)
            + btn("Back to the chat", F("S-48"), "secondary"))
    return phone("Report sent", body, topbar("Report"), h=640)


# ---------------- S-52 What Isla remembers ----------------
def mem_tabs(active):
    def t(lbl, k, href):
        on = k == active
        c = T["primary"] if on else T["muted"]
        return (f'<a href="{href}" role="tab" aria-selected="{"true" if on else "false"}" style="flex:1;display:flex;align-items:center;justify-content:center;min-height:44px;'
                f'border-bottom:2px solid {T["primary"] if on else "transparent"};color:{c};font-size:15px;font-weight:600;text-decoration:none">{lbl}</a>')
    return (f'<div role="tablist" aria-label="Whose memory" style="display:flex;border-bottom:1px solid {T["border"]}">'
            + t("You", "you", F("S-52")) + t("This group", "group", V("S-52-group")) + "</div>")


def entry(text, meta, actions, extra=""):
    return (f'<li style="list-style:none;padding:12px;border:1px solid {T["border"]};border-radius:12px;background:{T["surface"]};display:flex;flex-direction:column;gap:8px">'
            f'<p style="margin:0;font-size:16px;line-height:24px;font-weight:600">{text}</p>{cap(meta)}{extra}'
            f'<div style="display:flex;gap:8px;flex-wrap:wrap">{actions}</div></li>')


def mem_top():
    return topbar("What Isla remembers", back=F("S-33"))


@reg("S-52", "What Isla remembers", 1380)
def s52():
    sm = lambda lbl, ic, kind="ghost": btn(lbl, None, kind, False, ic, False)
    carry = lambda on: checkbox("Use in Sunday in Indiranagar", on)
    confirm = (f'<div role="alertdialog" aria-label="Delete this entry?" style="display:flex;flex-direction:column;gap:8px;padding:10px;border-radius:10px;background:{T["danger_bg"]}">'
               f'<p style="margin:0;font-size:14px;line-height:20px;color:{T["danger_text"]};font-weight:600">Delete “Comfortable up to ₹400 for a coffee stop”? It can\'t be undone.</p>'
               + row(btn("Delete", None, "danger", False, "trash", False), btn("Keep", None, "ghost", False, None, False)) + "</div>")
    lst = (f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
           + entry("Prefers quiet places for coffee", "You told Isla · private chat · 2 Dec", sm("Edit", "edit") + sm("Delete", "trash"), carry(True))
           + entry("Vegetarian options", "From your planning preferences · 1 Dec", sm("Edit", "edit") + sm("Delete", "trash"), carry(True))
           + entry("Comfortable up to ₹400 for a coffee stop", "You told Isla · private chat · 2 Dec", "", confirm)
           + "</ul>")
    body = (mem_tabs("you")
            + private_panel(small("Only you see these. Isla saves an entry only when you say yes, and uses it in your plans. It never shares them with a group."), "Your memory · only you see this")
            + row(badge("Memory on", "agreed", "check"), cap("3 entries"), justify="space-between")
            + lst
            + card(row(btn("Pause memory", None, "secondary", False, "pause", False), btn("Export", None, "secondary", False, "download", False), wrap=True)
                   + btn("Turn memory off", V("S-52-off"), "danger", True, None, False)
                   + cap("Turning it off deletes every personal entry. Pausing keeps them but stops using and saving."), pad=12, gap=8))
    return phone("What Isla remembers", body, mem_top(), h=1380)


@reg("S-52-group", "What Isla remembers · this group", 1340)
def s52group():
    sm = lambda lbl, ic: btn(lbl, None, "ghost", False, ic, False)
    lst = (f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
           + entry("Sunday mornings work best", "Added by Rohan · group chat · 2 Dec", sm("Edit", "edit") + sm("Remove", "trash"))
           + entry("Walking between stops", "Added by you · 2 Dec", sm("Edit", "edit") + sm("Remove", "trash"))
           + entry("Filter coffee over fancy cafés", "Added by Kabir · 1 Dec", "") + "</ul>")
    add = card(h("Add something for the group", 2, 16)
               + field("What should Isla remember?", "Keep it under ₹500 each", "", "", "ga", error="Not saved: group memory can't hold money amounts. Use I'd go if… for a private limit.")
               + notice("Everyone in this group sees this.", "neutral", "users")
               + btn("Add for the group", None, "primary", True, "plus", False), gap=10)
    body = (mem_tabs("group")
            + card(row(icon("users", 20, T["muted"]), col(p("<strong>Sunday in Indiranagar group</strong>"), small("5 people · carries over when someone starts a plan for this group"), gap=0), align="flex-start"), pad=12)
            + lst + cap("You can edit or remove your own entries. The organizer can remove any.")
            + add
            + btn("Leave this group", None, "danger", True, None, False) + cap("Leaving removes your entries from the group's memory."))
    return phone("Group memory", body, mem_top(), h=1340)


@reg("S-52-off", "What Isla remembers · memory off", 960)
def s52off():
    body = (mem_tabs("you")
            + h("Memory is off", 2, 18)
            + small("With memory on, Isla can remember things you tell it, like preferring quiet places, so you don't repeat yourself in your next plan.")
            + card(cap("How it works")
                   + f'<ul style="margin:0;padding-left:18px;font-size:14px;line-height:22px">'
                     f'<li>Isla asks first. Nothing is saved without your yes.</li><li>You see, edit, pause, export or delete every entry here.</li>'
                     f'<li>It never keeps health, religion, money troubles or other sensitive details.</li><li>Your entries are never shown to a group.</li></ul>', gap=6)
            + checkbox("I agree that Isla may remember what I confirm", False, "Separate from your other consents. Change it any time in Privacy."))
    bar = actionbar(btn("Turn on", F("S-52")), btn("Not now", F("S-33"), "ghost"))
    return phone("Memory off", body, mem_top(), bar, h=960)


# ---------------- S-10 More menu (mobile only: desktop shows these in the workspace sidebar) ----------------
@reg("S-10-more", "Plan · More menu (mobile only)", 900)
def s10more():
    def it(lbl, ic, href, sub="", kind=None):
        c = T["danger"] if kind == "danger" else (T["private"] if kind == "private" else T["ink"])
        s = f'<span style="display:block;font-size:13px;line-height:18px;color:{T["muted"]};font-weight:400">{sub}</span>' if sub else ""
        return (f'<li style="list-style:none"><a href="{href}" style="display:flex;gap:12px;align-items:center;min-height:52px;padding:6px 12px;border-radius:10px;'
                f'color:{c};text-decoration:none;font-size:16px;font-weight:600">{icon(ic, 20, c)}<span style="flex:1">{lbl}{s}</span>{icon("chev", 16, T["muted"])}</a></li>')
    menu = (f'<nav aria-label="More"><ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:2px">'
            + it("Ask Isla privately", "lock", F("S-49"), "Only you see this chat", "private")
            + it("What Isla remembers", "brain", F("S-52"), "You and this group")
            + it("History", "history", F("S-19")) + it("Share invite", "share", F("S-11"))
            + it("Outing constraints", "settings", F("S-12"), "Organizer") + it("Personal link", "lock", F("S-14"))
            + it("Privacy and consent", "shield", F("S-31")) + it("Close the plan", "x", F("S-21"), "Organizer")
            + it("Leave this plan", "x", F("S-18"), "", "danger") + "</ul></nav>")
    body = h("More", 1, 22) + menu + cap("Organizer-only items are hidden for members.")
    return phone("More", body, ws_top(), tabbar("more"), h=900)


# ---------------- J-11 solo variant of S-10 ----------------
@reg("S-10-solo", "Plan · solo, only you so far", 1180)
def s10solo():
    hdr = card(row(badge("Revision 1 · yours", "neutral"), cap("Created just now"), justify="space-between", wrap=True)
               + h(SOLO_TITLE, 1, 22) + small(f"{SOLO_DATE} · 8:00 am to about 11:30 am · only you"), gap=6)
    rt = route(stop(1, "Filter House, 12th Main", "8:00 am", "Idli · 40 min", "₹120–180 per person"), leg("Walk 9 min"),
               stop(2, "Ulsoor Lake promenade", "9:00 am", "Walk · 60 min · little cover", "Free"), leg("Walk 12 min"),
               stop(3, "Sri Sagar chaat stall", "9:44 am", "Entered by you · hours unknown", "Unknown", tag=badge("not in catalogue", "proposed", "tilde")))
    empty = card(p("<strong>Only you so far. Share when you're ready.</strong>") + small("Invite people and it becomes a group plan: they can answer, chat and agree changes.")
                 + btn("Share invite", F("S-11"), "primary", True, "share", False), gap=8)
    ask = (f'<a href="{V("S-49-solo")}" style="display:flex;gap:10px;align-items:center;padding:12px;border-radius:12px;border:1px solid {T["private"]};background:{T["private_bg"]};'
           f'color:{T["private"]};text-decoration:none;font-weight:600">{icon("lock", 18, T["private"])}<span style="flex:1">Ask Isla privately</span>{icon("chev", 18, T["private"])}</a>')
    body = hdr + empty + tabs2("route") + rt + cap(OSRM) + ask
    return phone("Solo plan", body, topbar(SOLO_TITLE, back=F("S-33"), sub=f"{SOLO_DATE} · your plan", right=iconbtn("share", "Share", F("S-11"))),
                 tabbar("plan", unread=0, mention=False), h=1180)
