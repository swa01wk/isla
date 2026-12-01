"""Workspace and decision screens S-10–S-21 and run-state variants (J-02). Full fidelity, 360 px."""
from data import *

S = {}


def reg(key, title, h):
    def d(fn):
        S[key] = (title, fn, h)
        return fn
    return d


def ws_top(back=None):
    return topbar(PLAN_TITLE, back=back, sub=f"{PLAN_DATE} · from {CREATOR}'s guide, version 2",
                  right=iconbtn("share", "Share", F("S-11")))


def igo(n, name):
    return (f'<a href="{F("S-15")}" aria-label="I\'d go if… for stop {n}, {esc(name)}" style="display:inline-flex;align-items:center;justify-content:center;'
            f'min-height:44px;padding:0 14px;border-radius:10px;border:1px solid {T["border_strong"]};background:{T["surface"]};color:{T["primary"]};'
            f'font-size:14px;font-weight:600;text-decoration:none;white-space:nowrap">I\'d go if…</a>')


def ask_privately(href=None):
    """CR-01: "Ask Isla privately" entry on the plan (S-49)."""
    return (f'<a href="{href or F("S-49")}" style="display:flex;gap:10px;align-items:center;padding:12px;border-radius:12px;border:1px solid {T["private"]};background:{T["private_bg"]};'
            f'color:{T["private"]};text-decoration:none"><span style="flex:none">{icon("lock", 18, T["private"])}</span>'
            f'<span style="flex:1"><span style="display:block;font-weight:600">Ask Isla privately</span>'
            f'<span style="display:block;font-size:14px;line-height:20px;color:{T["ink"]}">Say what doesn\'t work for you in your own words. Only you see this chat.</span></span>{icon("chev", 18, T["private"])}</a>')


def chat_peek():
    """CR-01: the plan's chat with its unread count and mention (mobile: the Chat tab is the way in)."""
    return (f'<a href="{F("S-48")}" style="display:flex;gap:10px;align-items:center;padding:10px 12px;border-radius:12px;border:1px solid {T["border"]};background:{T["surface"]};color:{T["ink"]};text-decoration:none">'
            f'{icon("chat", 20, T["primary"])}<span style="flex:1;min-width:0"><span style="display:block;font-size:14px;line-height:20px;font-weight:600">Chat · 4 new · Rohan mentioned you</span>'
            f'<span style="display:block;font-size:14px;line-height:20px;color:{T["muted"]};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">Arjun: Option A works for me</span></span>{icon("chev", 18, T["muted"])}</a>')


def plan_stop(n, name, time, meta, cost, tag="", proposal=False):
    extra = f'<div style="margin-top:8px;display:flex;gap:8px;flex-wrap:wrap">{igo(n, name)}</div>'
    return stop(n, name, time, meta, cost, extra=extra, tag=tag, kind="proposed" if proposal else "neutral")


@reg("S-10", "Plan", 1560)
def s10():
    hdr = card(row(badge("Revision 1 · not agreed yet", "neutral"), cap("Updated 4 min ago"), justify="space-between", wrap=True)
               + h(PLAN_TITLE, 1, 22) + small(f"{PLAN_DATE} · 8:30 am to about 12:30 pm · 5 people")
               + small(f'Started from <a href="{F("S-02")}">{GUIDE_TITLE}</a>, version 2'), gap=6)
    prop = card(row(badge("Proposed", "proposed"), cap("2 options · 3 of 5 answered"), justify="space-between")
                + p("<strong>A change to stop 3, Roastery Lane</strong>") + small("Someone's limit doesn't fit this stop. The Companion found two smaller changes.")
                + btn("Compare the options", F("S-16"), "primary", True, None, False),
                border=T["proposed_border"], dashed=True, gap=8)
    rt = route(
        plan_stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast · 100 Feet Road · 45 min", "₹160–220 per person"),
        leg("Walk 6 min"),
        plan_stop(2, "12th Main murals to Defence Colony Park", "9:30 am", "Walk · 50 min · step-free path: unknown", "Free"),
        leg("Walk 8 min"),
        plan_stop(3, "Roastery Lane", "10:30 am", "Coffee tasting flight · 60 min", "₹600–700 per person",
                  tag=badge("1 condition", "private", "lock") + badge("change proposed", "proposed")),
        leg("Auto 12 min · ₹70–90"),
        plan_stop(4, "Paper Kite Books", "11:45 am", "Browse · 40 min · Sunday hours: unknown", "₹0–250 per person",
                  tag=badge("hours unknown", "proposed", "tilde")),
    )
    totals = card(row(small("<strong style='color:#17211E'>Per person, whole outing</strong>"), p("<span class='tn'><strong>₹780–1,200</strong></span>", 16), justify="space-between")
                  + cap("Ranges come from the venue catalogue. Unknowns are not counted as zero."), pad=12, gap=4)
    usage = notice("Companion: 3 of 4 proposals left for this plan.", "info", "route")
    ask = ask_privately()
    acts = (row(btn("Share invite", F("S-11"), "secondary", False, "share", False), wrap=True)
            + card(row(btn("Publish", None, "secondary", False, None, False).replace("<button", "<button disabled aria-describedby=\"pub-why\"").replace(f"color:{T['primary']}", f"color:{T['subtle']}"),
                       f'<p id="pub-why" style="margin:0;font-size:14px;line-height:20px;color:{T["muted"]}">Opens after the outing: share what your group changed.</p>', align="center"), pad=12))
    owner = row(link("Outing constraints", F("S-12"), 14), link("Edit stops", F("S-20"), 14), link("Close the plan", F("S-21"), 14), gap=16, wrap=True)
    body = (hdr + prop + chat_peek() + tabs2("route") + rt + cap(OSRM) + totals + usage + ask + acts
            + card(cap("Organizer tools (shown only to Rohan)") + owner, pad=12, gap=6))
    return phone("Plan", body, ws_top(F("S-33")), tabbar("plan"), h=1560)


@reg("S-10-map", "Plan · map tab", 1000)
def s10map():
    body = (card(row(badge("Revision 1 · not agreed yet", "neutral")) + h(PLAN_TITLE, 1, 22) + small(f"{PLAN_DATE} · 4 stops"), gap=6)
            + tabs2("map") + map_panel()
            + small("The text route has every fact the map shows. Tap a number to jump to that stop in the list.")
            + cap("Loaded only when this tab opens. Tiles come from Isla's own server (ADR-035); offline it says “Map isn't available offline”."))
    return phone("Plan map", body, ws_top(F("S-33")), tabbar("map"), h=1000)


@reg("S-11", "Share invite", 980)
def s11():
    inv = lambda lbl, meta: (f'<li style="list-style:none;display:flex;gap:8px;align-items:center;padding:12px 0;border-bottom:1px solid {T["border"]}">'
                             f'<div style="flex:1"><span style="display:block;font-weight:600">{lbl}</span><span style="font-size:14px;color:{T["muted"]}">{meta}</span></div>'
                             f'{btn("Revoke", None, "danger", False, None, False)}</li>')
    body = (h("Invite your group", 1, 22)
            + small("Paste the link in your group chat. Anyone with it can see the plan and answer. Nothing becomes public.")
            + radios("Link works for", [("7 days", "Until Sun 7 Dec, the outing day"), ("24 hours", ""), ("Until I revoke it", "")], "exp", 0)
            + card(cap("Your invite link") + p("<span style='font-family:JetBrains Mono, monospace;font-size:15px'>isla.app/i/m4T9-qRw2</span>")
                   + row(btn("Copy link", None, "primary", False, "copy", False), btn("Share…", None, "secondary", False, "share", False), wrap=True), gap=8)
            + h("Active invites", 2, 16)
            + f'<ul style="margin:0;padding:0">{inv("Group chat link", "Created today · opened by 4 · ends Sun 7 Dec")}'
              f'{inv("Link for Arjun", "Created yesterday · not opened · ends Sat 6 Dec")}</ul>'
            + cap("Revoking ends the link at once. People already in the plan stay in it.")
            + link("Back to the plan", F("S-10"), 16))
    return phone("Share invite", body, topbar("Share", back=F("S-10")), h=980)


@reg("S-12", "Outing constraints", 1340)
def s12():
    def hp(name):
        return radios("How firm is it?", [("Must", ""), ("Nice to have", "")], name, 0, vertical=False)
    body = (h("What can the group actually do?", 1, 22)
            + small("Every field is optional. The Companion checks proposals against what you fill in, and nothing else.")
            + field("Date", "Sun 7 Dec 2026", "", "", "d")
            + field("Group size", "5", "", "", "gs")
            + field("Starting area", "Indiranagar metro station", "", "Coarse area only. We never ask for anyone's home.", "area")
            + field("Time available", "8:30 am to 1:00 pm", "", "", "time")
            + hp("time-h")
            + field("Most anyone should spend, per person", "1,000", "", "", "max", "text", None, "₹")
            + checkbox("Not sure yet", False, "Saved as “not sure”, never as ₹0.")
            + hp("spend-h")
            + textarea("Anything the plan must allow for? (optional)", "Step-free seating for one person", "", "Shown to the group. Private limits go in I'd go if… instead.", "needs", 2)
            + checkbox("Use my saved planning preferences", True, "From Preferences: vegetarian options, no long walks after noon."))
    bar = actionbar(btn("Save constraints", F("S-10")), btn("Skip for now", F("S-10"), "ghost"))
    return phone("Constraints", body, topbar("Outing constraints", back=F("S-10")), bar, h=1340)


@reg("S-13", "Invite and join", 1380)
def s13():
    pv = card(row(badge("You're invited", "info"), cap("by Rohan")) + h(PLAN_TITLE, 2, 18) + small(f"{PLAN_DATE} · 4 stops · about 4 hours")
              + route(stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast", ext=False), stop(2, "Murals to Defence Colony Park", "9:30 am", "Walk", ext=False),
                      stop(3, "Roastery Lane", "10:30 am", "Coffee tasting", ext=False), stop(4, "Paper Kite Books", "11:45 am", "Browse", ext=False))
              + cap("You'll see who answered after you join. No one sees your private answers."), gap=8)
    body = (pv + h("Join the plan", 2, 18)
            + field("Your name in this plan", "Meera", "", "Your friends see this name.", "name")
            + checkbox("I'd like to take part in planning this outing", True, f'Read <a href="{F("S-31")}">how Isla uses your answers</a>.')
            + checkbox("I'm 18 or older", True)
            + card(cap("Optional, separate", T["info"], 600) + checkbox("Isla's research team may use my answers in its study", False, "You can say no and still join. Change it anytime in Privacy."),
                   bg=T["info_bg"], border=T["info_bg"], pad=12, gap=4)
            + col(link("I've joined before: use my personal link", F("S-14"), 14), link("Email my personal link to me", F("S-05"), 14),
                  link("Join as someone new", "#", 14), gap=4))
    bar = actionbar(btn("Join", F("S-14")))
    return phone("Invite and join", body, topbar("Isla"), bar, h=1380)


@reg("S-14", "Personal recovery link", 760)
def s14():
    body = (row(icon("check", 24, T["agreed"], 2.25), h("You're in, Meera", 1, 22))
            + private_panel(p("This is your personal link. It brings you back to <strong>your own</strong> answers on any phone. Don't share it with the group.")
                            + p("<span style='font-family:JetBrains Mono, monospace;font-size:15px'>isla.app/r/8hZk…Lq2</span>")
                            + row(btn("Copy", None, "private", False, "copy", False), btn("Email it to me", None, "private", False, "mail", False), wrap=True),
                            "Shown once · only you see this")
            + cap("Lost it? Make a new one from More › Personal link. The old one stops working.")
            + link("Make a new link", "#", 14))
    bar = actionbar(btn("Go to the plan", F("S-10")))
    return phone("Recovery link", body, topbar("Joined"), bar, h=760)


def cond_form(note_value="", ran=False):
    stop_card = card(row(stepnum(3), col(p("<strong>Roastery Lane</strong>"), small("10:30 am · coffee tasting flight · ₹600–700 per person"), gap=0)), pad=12)
    return (stop_card
            + radios("What would make it work for you?", [("Spending", "A most-I'd-spend at this stop"), ("Time", "When I can arrive or must leave"), ("A need", "Step-free, food, quiet…")], "ct", 0)
            + field("Most I'd spend here, per person", "400" if ran else "", "e.g. 400", "", "lim", "text", None, "₹")
            + checkbox("Not sure", False)
            + radios("How firm is it?", [("A hard limit", "Options over it won't be suggested to the group"), ("A preference", "Nice if possible")], "hard", 0))


@reg("S-15", "I'd go if…", 1360)
def s15():
    body = (h("I'd go if…", 1, 22)
            + private_panel(cond_form()
                            + textarea("Or say it in your own words (optional)", "anything under 400 is fine, saving this month", "", "Private. Only used to suggest a value you confirm.", "note", 2)
                            + btn("Turn my note into a value", None, "private", True, None, False)
                            + f'<p style="margin:0;font-size:14px;line-height:20px">Rather say it in your own words? <a href="{F("S-49")}" style="color:{T["private"]};font-weight:600">Tell Isla privately</a>. You confirm the value it suggests here.</p>')
            + small("The group sees only that <strong>someone</strong> has a condition on this stop, never what it is or who set it."))
    bar = actionbar(btn("Save and ask for options", V("S-16-run")), btn("Cancel", F("S-10"), "ghost"))
    return phone("I'd go if…", body, topbar("Roastery Lane", back=F("S-10")), bar, h=1360)


@reg("S-15-run", "I'd go if… · interpreting a note", 1180)
def s15run():
    rp = run_panel("Reading your note", [("Reading what you wrote", "done"), ("Finding a value", "done", "Spending · ₹400 per person"), ("Checking the result", "now")],
                   "verifying")
    res = card(cap("Suggested from your note", T["private"], 600) + p("<strong>Spending: at most ₹400 per person · hard limit</strong>")
               + small("Not used until you confirm it.")
               + row(btn("Use this", None, "primary", False, "check", False), btn("Edit", None, "secondary", False, "edit", False), wrap=True),
               border=T["private"], gap=8)
    body = (h("I'd go if…", 1, 22) + private_panel(textarea("Your note", "anything under 400 is fine, saving this month", "", "", "note2", 2) + rp + res)
            + cap("States of this panel: Starting… → steps → verifying → suggestion to confirm. If it can't tell: “Couldn't tell. Enter the value yourself.”"))
    bar = actionbar(btn("Save and ask for options", V("S-16-run")))
    return phone("Interpreting", body, topbar("Roastery Lane", back=F("S-15")), bar, h=1180)


@reg("S-16-run", "Proposal · Companion working", 1000)
def s16run():
    rp = run_panel("Looking for the smallest change to Roastery Lane",
                   [("Finding nearby options", "done", "4 candidates found"), ("Checking hours and travel", "done", "1 segment unverified"),
                    ("Checking costs", "now"), ("Choosing up to two", "todo")], "running")
    other = card(cap("Other states of the same panel") +
                 f'<ul style="margin:0;padding-left:18px;font-size:14px;line-height:22px;color:{T["muted"]}">'
                 f'<li><strong>Starting…</strong> until the first event (≤ 2 s)</li><li><strong>Waiting:</strong> “Busy right now. Trying again at 10:42.”</li>'
                 f'<li><strong>Trying again (1 of 2)</strong></li><li><strong>Checking the result</strong></li>'
                 f'<li><strong>The plan changed while we were working.</strong> Ask again on the latest revision</li>'
                 f'<li><strong>Proposals used up:</strong> the agreed plan, manual edits and rule-based options remain</li>'
                 f'<li><strong>Reconnecting…</strong> then the same step</li><li><strong>Stopped</strong> · Start again</li></ul>', gap=6)
    body = (h("A change to Roastery Lane", 1, 22) + small("Started by a condition on this stop · on revision 1. Who set it, and what it is, stay private.") + rp
            + f'<div aria-hidden="true" style="display:flex;flex-direction:column;gap:8px">{skeleton(120)}{skeleton(120)}</div>' + other
            + link("See the result", F("S-16"), 14))
    return phone("Proposal running", body, topbar("Proposal", back=F("S-10")), h=1000)


def option(letter, title, change, spend, travel, fitkind, notes_, fresh, href, chips=""):
    return (f'<article style="background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:10px">'
            + row(badge(f"Option {letter}", "proposed"), cap(fresh), justify="space-between")
            + h(title, 2, 18)
            + f'<dl style="margin:0;display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:14px;line-height:20px">'
              f'<dt style="color:{T["muted"]}">Change</dt><dd style="margin:0">{change}</dd>'
              f'<dt style="color:{T["muted"]}">Per person</dt><dd class="tn" style="margin:0">{spend}</dd>'
              f'<dt style="color:{T["muted"]}">Travel</dt><dd class="tn" style="margin:0">{travel}</dd></dl>'
            + private_panel(row(fit(fitkind)) + small(notes_[0]), "Your fit · only you see this")
            + f'<ul style="margin:0;padding-left:18px;font-size:14px;line-height:20px;color:{T["muted"]}">' + "".join(f"<li>{n}</li>" for n in notes_[1:]) + "</ul>"
            + chips + btn("See what changes", href, "primary", True, None, False) + "</article>")


def _chips(*names):
    from chat import mem_chips
    return mem_chips(*names)


S16_CHIPS_A = _chips("Sunday mornings", "Walking between stops")
S16_CHIPS_B = _chips("Sunday mornings")


def s16_source():
    """CR-01: where the request came from (R-142)."""
    return (f'<p style="margin:0;display:flex;gap:8px;align-items:center;flex-wrap:wrap;font-size:14px;line-height:20px;color:{T["muted"]}">'
            f'{icon("chat", 16, T["muted"])}<span>From I\'d go if… on this stop · <a href="{F("S-48")}">also asked in the chat by Kabir</a></span></p>')


@reg("S-16", "Proposal: compare the smallest change", 1440)
def s16():
    a = option("A", "Swap to Kaapi Katte", "Replace stop 3 with filter coffee at Kaapi Katte, 12th Main, 10:30 am",
               "₹120–160 at this stop · whole outing ₹300–660", "Walk 5 min instead of 8; auto 14 min instead of 12 · ends about 25 min earlier",
               "fits", ["Kaapi Katte fits your ₹400 limit.", "Hours checked 2 days ago from the venue's own page",
                        "A 30-minute stop instead of 60, so the bookshop is reached at 11:20 am"], "Sources checked 2 days ago", F("S-17"), S16_CHIPS_A)
    b = option("B", "Keep Roastery Lane, one pour-over", "Same stop, a single pour-over instead of the tasting flight",
               "₹350–450 at this stop · whole outing ₹530–950", "No change",
               "may", ["The range crosses your ₹400 limit, so it may go over.", "Provisional: price from the menu photo, 3 weeks old",
                       "Tasting flight not included"], "Menu 3 weeks old", F("S-17"), S16_CHIPS_B)
    body = (h("Two smaller changes for Roastery Lane", 1, 22)
            + small("At most two options. Everything else in the plan stays as agreed. Unknowns are marked, not hidden.")
            + s16_source()
            + row(badge("3 of 5 answered", "neutral"), badge("1 condition on this stop", "private", "lock"), wrap=True)
            + a + b
            + cap("Below 600 px the options are a list; wider, side by side. Changes are named in words, never shown by colour alone."))
    return phone("Proposal", body, topbar("Proposal", back=F("S-10")), tabbar("plan"), h=1440)


@reg("S-16-blocked", "Proposal · blocked", 900)
def s16blocked():
    body = (h("No option fits everyone's limits", 1, 22)
            + notice("The plan stays open. Nothing has changed.", "danger", "alert", "Blocked")
            + private_panel(small("Every option the Companion found is over your ₹150 limit at this stop. You can change your own limit, or leave it as it is.")
                            + btn("Revise my limit", F("S-15"), "private", True, "edit", False), "Only you see this")
            + card(cap("Others see") + small("“No option fits everyone's limits. The plan stays open.” Nobody is named."), gap=4)
            + card(row(badge("Picked by rules, not the Companion", "neutral")) + small("When the model is unavailable, options come from fixed rules with plain explanations. The agreement steps work the same."), gap=6)
            + link("Back to the plan", F("S-10")))
    return phone("Proposal blocked", body, topbar("Proposal", back=F("S-10")), h=900)


def s17_diff():
    diff = (f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            f'<li style="list-style:none;display:flex;gap:8px">{badge("Removed", "danger", "x")}<span style="font-size:14px;line-height:20px">Roastery Lane, 10:30 am · ₹600–700</span></li>'
            f'<li style="list-style:none;display:flex;gap:8px">{badge("Added", "agreed", "plus")}<span style="font-size:14px;line-height:20px">Kaapi Katte, 10:30 am · ₹120–160</span></li>'
            f'<li style="list-style:none;display:flex;gap:8px">{badge("Moved", "proposed")}<span style="font-size:14px;line-height:20px">Paper Kite Books 11:45 → 11:20 am</span></li></ul>')
    return card(cap("What changes in revision 2") + diff
                + f'<dl class="tn" style="margin:0;display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:14px;line-height:20px">'
                  f'<dt style="color:{T["muted"]}">Per person</dt><dd style="margin:0">₹780–1,200 → <strong>₹300–660</strong></dd>'
                  f'<dt style="color:{T["muted"]}">Travel</dt><dd style="margin:0">26 min → 25 min</dd>'
                  f'<dt style="color:{T["muted"]}">Finish</dt><dd style="margin:0">12:25 pm → 12:00 pm</dd></dl>'
                + small("Needs the organizer and at least one other person to accept this exact option."), gap=10)


def s17_fit():
    return private_panel(row(fit("fits")) + small("Your condition on this stop is met. Accepting confirms it for revision 2."), "Your fit · only you see this")


def s17_buttons():
    return [btn("Accept revision 2", V("S-17-agreed"), aria="Accept revision 2"), btn("Decline", F("S-10"), "secondary"),
            row(btn("Suggest a change", F("S-20"), "ghost", False, None, False), btn("I'd go if…", F("S-15"), "ghost", False, None, False), justify="center", wrap=True)]


@reg("S-17", "Respond and confirm", 1100)
def s17():
    body = (h("Option A: Swap to Kaapi Katte", 1, 22) + s17_diff() + s17_fit()
            + small("Decline needs no reason. Your answer counts only for revision 2."))
    bar = actionbar(*s17_buttons(), note="Sending… → Saved, or “We're checking whether that went through…”")
    return phone("Respond", body, topbar("Respond", back=F("S-16")), bar, h=1100)


@reg("S-17-agreed", "Respond and confirm · agreed", 700)
def s17agreed():
    body = (card(row(icon("check", 28, T["agreed"], 2.25), col(h("Agreed: revision 2", 1, 22), small("Rohan and Meera accepted. Kabir, Divya and Arjun can still answer."), gap=2), align="flex-start"),
                 bg=T["agreed_bg"], border=T["agreed_bg"])
            + small("Kaapi Katte replaces Roastery Lane. Everyone in the plan gets one in-app notice.")
            + btn("Back to the plan", F("S-10")))
    return phone("Agreed", body, topbar("Respond", back=F("S-10")), h=700)


@reg("S-17-stale", "Respond and confirm · plan changed", 900)
def s17stale():
    body = (notice("Someone else's answer was saved first. Here is revision 3 and a fresh comparison. Your answer is kept where it still applies.", "proposed", "history", "The plan changed while you were looking")
            + card(cap("Now in revision 3") + small("Breakfast moved to 9:00 am. The coffee change is still open.")
                   + btn("Compare again", F("S-16"), "primary", True, None, False), gap=8)
            + cap("Shown after a 409 stale revision or an expired action grant. Nothing you entered is lost."))
    return phone("Plan changed", body, topbar("Respond", back=F("S-16")), h=900)


@reg("S-18", "Group: who answered", 1060)
def s18():
    def m(name, status, kind, own=False):
        rm = btn("Remove", None, "ghost", False, None, False) if own else ""
        if not name.startswith("Rohan"):
            rm = (f'<a href="{V("S-48-mention")}" aria-label="Mention {name} in chat" style="display:inline-flex;align-items:center;gap:4px;min-height:40px;padding:0 10px;border-radius:10px;'
                  f'border:1px solid {T["border_strong"]};color:{T["primary"]};font-size:14px;font-weight:600;text-decoration:none">{icon("at", 16, T["primary"])}Mention</a>') + rm
        acts = f'<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:6px">{rm}</div>' if rm else ""
        return (f'<li style="list-style:none;display:flex;gap:12px;align-items:flex-start;padding:10px 0;border-bottom:1px solid {T["border"]}">'
                f'<span aria-hidden="true" style="flex:none;width:36px;height:36px;border-radius:999px;background:{T["primary_soft"]};color:{T["primary"]};display:inline-flex;align-items:center;justify-content:center;font-weight:700">{name[0]}</span>'
                f'<div style="flex:1;min-width:0"><span style="display:block;font-weight:600">{name}</span>{badge(status, kind)}{acts}</div></li>')
    body = (h("Who answered", 1, 22)
            + card(p("<strong class='tn'>3 of 5 answered</strong> on option A", 18) + small("1 condition on Roastery Lane. What it is and whose it is stays private."), gap=4)
            + f'<ul aria-live="polite" style="margin:0;padding:0">'
            + m("Rohan (organizer)", "Accepted", "agreed") + m("Meera", "Accepted", "agreed", True)
            + m("Kabir", "Answered, not accepted", "neutral", True) + m("Divya", "Not answered yet", "neutral", True)
            + m("Arjun", "Hasn't confirmed this revision", "proposed", True) + "</ul>"
            + cap("Mention opens the chat with @name filled in. It never answers for them. Remove is shown only to the organizer; members see “Leave this plan” instead.")
            + btn("Leave this plan", None, "danger", True, None, False))
    return phone("Group", body, ws_top(), tabbar("group"), h=1060)


@reg("S-19", "Plan history", 1140)
def s19():
    def rv(title, when, lines, kind="neutral", status=""):
        return card(row(badge(title, kind), cap(when), justify="space-between")
                    + f'<ul style="margin:0;padding-left:18px;font-size:14px;line-height:20px">' + "".join(f"<li>{l}</li>" for l in lines) + "</ul>"
                    + (small(status) if status else ""), pad=12, gap=6)
    body = (h("What changed", 1, 22)
            + rv("Revision 2 · agreed", "Today, 10:14 am", ["Roastery Lane replaced by Kaapi Katte", "Paper Kite Books moved to 11:20 am"], "agreed",
                 "Accepted by Rohan, Meera · sources checked 2 days ago")
            + rv("Proposal · option B", "Today, 9:50 am", ["Single pour-over at Roastery Lane"], "neutral", "Superseded by revision 2")
            + rv("Proposal · earlier", "Yesterday", ["Move breakfast to 9:00 am"], "neutral", "Expired: no second yes in 48 h")
            + rv("Revision 1", "Yesterday, 9:40 pm", [f"Started from {GUIDE_TITLE}, version 2"], "neutral", "Created by Rohan")
            + cap("Never shows anyone's private condition.")
            + btn("Undo revision 2", None, "secondary", True, "history", False)
            + cap("Organizer only. Undo makes a new revision and asks for agreement again."))
    return phone("History", body, ws_top(F("S-10")), tabbar("more"), h=1140)


@reg("S-20", "Edit stops", 1280)
def s20():
    def es(n, name, meta, locked=False):
        lk = badge("Locked", "neutral", "lock") if locked else ""
        return (f'<li style="list-style:none;padding:12px;border:1px solid {T["border"]};border-radius:10px;background:{T["surface"]};display:flex;flex-direction:column;gap:8px">'
                + row(stepnum(n), col(row(f'<span style="font-weight:600">{name}</span>', lk, wrap=True), small(meta), gap=0, extra="flex:1"),
                      f'<div style="display:flex">{iconbtn("up", f"Move stop {n} up")}{iconbtn("down", f"Move stop {n} down")}</div>', align="flex-start")
                + row(btn("Replace", None, "secondary", False, None, False), btn("Remove", None, "ghost", False, None, False),
                      btn("Note", None, "ghost", False, None, False), wrap=True) + "</li>")
    body = (h("Edit stops", 1, 22) + small("Changes are a draft until you preview and save them.")
            + f'<ol style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            + es(1, "Hoysala Tiffin Room", "8:30 am · breakfast", True) + es(2, "Murals to Defence Colony Park", "9:30 am · walk")
            + es(3, "Kaapi Katte", "10:30 am · filter coffee") + es(4, "Paper Kite Books", "11:20 am · browse") + "</ol>"
            + btn("Insert a stop", None, "secondary", True, "plus")
            + card(cap("Shortlist") + small("Roastery Lane (from option B) · Kaapi Katte") , pad=12, gap=4)
            + notice("Moving or replacing a stop is a material change: everyone is asked to accept again.", "proposed", "alert"))
    bar = actionbar(btn("Preview changes", F("S-19")), btn("Discard", F("S-10"), "ghost"))
    return phone("Edit stops", body, topbar("Edit stops", back=F("S-10")), bar, h=1280)


@reg("S-21", "Close the plan", 900)
def s21():
    body = (h("Close this plan?", 1, 22)
            + small("Some plans don't happen. That's fine. Closing stops reminders for everyone.")
            + radios("Why? (optional)", [("We went another time", ""), ("Dates didn't work", ""), ("Prefer not to say", ""), ("Other", "")], "why", 2)
            + card(small("<strong style='color:#17211E'>Close</strong>: the plan becomes read-only; no more prompts.")
                   + small("<strong style='color:#17211E'>Cancel the outing</strong>: also ends prompts, except research follow-up people agreed to.")
                   + small("<strong style='color:#17211E'>Archive</strong>: hides it from My plans."), gap=6))
    bar = actionbar(btn("Close the plan", F("S-33"), "danger"), btn("Cancel the outing", F("S-33"), "secondary"), btn("Keep it open", F("S-10"), "ghost"))
    return phone("Close", body, topbar("Close the plan", back=F("S-10")), bar, h=900)
