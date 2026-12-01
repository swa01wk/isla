"""Day of, outcome, corrections, next outing, settings: S-22–S-33 (J-03, J-04, J-05). Full fidelity, 360 px."""
from data import *

S = {}


def reg(key, title, h):
    def d(fn):
        S[key] = (title, fn, h)
        return fn
    return d


def day_top():
    return topbar("Today · " + PLAN_TITLE, sub="Agreed: revision 2", right=iconbtn("share", "Share", F("S-11")))


@reg("S-22", "Day view", 1240)
def s22():
    nxt = card(row(badge("Next", "dark"), cap("Refreshed 3 min ago · revision 2"), justify="space-between")
               + h("Kaapi Katte at 10:30 am", 1, 22) + small("Filter coffee · 12th Main · walk 5 min from the park")
               + row(btn("Open in maps", "https://www.openstreetmap.org/", "secondary", False, "ext", False)), gap=8, shadow=True)
    alert = card(row(badge("Hours unknown today", "proposed", "tilde")) + p("<strong>Paper Kite Books</strong> hasn't confirmed Sunday hours.")
                 + btn("Find alternatives", V("S-16-run"), "secondary", True, None, False)
                 + cap("Starts the Companion on revision 2 (venue unavailable)."), border=T["proposed_border"], dashed=True, gap=8)
    body = (nxt + tabs2("route") + plan_route(kaapi=True) + cap(OSRM) + alert
            + card(small("Meet at <strong style='color:#17211E'>Hoysala Tiffin Room, 8:30 am</strong>. 5 people agreed revision 2.")
                   + cap("No booking, table or payment is made by Isla."), pad=12, gap=4))
    return phone("Day view", body, day_top(), tabbar("plan"), h=1240)


@reg("S-22-offline", "Day view · offline", 1060)
def s22off():
    ban = (f'<div role="status" style="display:flex;gap:8px;align-items:center;padding:10px 16px;background:{T["ink"]};color:#fff;font-size:14px;line-height:20px">'
           f'{icon("offline", 18, "#FFFFFF")}<span class="tn">Offline · last refreshed 10:05 am · revision 2</span></div>')
    body = (card(row(badge("Next", "dark")) + h("Kaapi Katte at 10:30 am", 1, 22) + small("Filter coffee · 12th Main"), gap=8)
            + tabs2("route") + plan_route(kaapi=True)
            + notice("Map isn't available offline. The text route above has every stop and time.", "neutral", "map")
            + card(btn("Find alternatives", None, "secondary", True, None, False).replace("<button", "<button disabled")
                   + cap("Needs a connection. Nothing is saved to send later."), pad=12, gap=6))
    return phone("Day view offline", body, day_top() + ban, tabbar("plan"), h=1060)


@reg("S-23", "Did you go?", 1500)
def s23():
    stops = "".join(checkbox(n, c) for n, c in [("Hoysala Tiffin Room", True), ("Murals and Defence Colony Park", True), ("Kaapi Katte", True), ("Paper Kite Books", False)])
    body = (h("Did you go?", 1, 22) + small(f"{PLAN_TITLE}, {PLAN_DATE}. Only you see your answer.")
            + radios("Your answer", [("Yes", ""), ("Partly", "Some of the stops"), ("No", ""), ("Prefer not to say", "")], "went", 1)
            + card(cap("Which stops did you go to?") + stops, gap=2)
            + radios("Did you try the changed stop (Kaapi Katte)?", [("Yes", ""), ("No", ""), ("Skip", "")], "tried", 0)
            + private_panel(field("What you actually spent (optional)", "520", "", "", "spent", "text", None, "₹")
                            + textarea("Private note (optional)", "Left before the bookshop, it was shut.", "", "", "pn", 2))
            + btn("Save my answer", None)
            + divider()
            + card(p("<strong>What would you change for the next group?</strong>") + small("Tell them which stop you changed. Your friends stay private.")
                   + btn("What would you change for the next group?", F("S-25"), "secondary", True, None, False), gap=8)
            + card(p("<strong>Have your own idea?</strong>") + small("Start a new outing. No one from this one is added.")
                   + btn("Plan the next one", F("S-28"), "secondary", True, None, False), gap=8)
            + card(cap("From Isla's research team", T["info"], 600) + small("May we use this answer in our study? Optional; your answer above counts either way.")
                   + link("Choose in Privacy", F("S-31"), 14), bg=T["info_bg"], border=T["info_bg"], pad=12, gap=4))
    return phone("Did you go?", body, topbar("After the outing", back=F("S-22")), h=1500)


@reg("S-24", "Outcome form (ordinary-chat arm)", 1380)
def s24():
    body = (cap("From Isla's research team", T["info"], 600) + h("About your Sunday outing", 1, 22)
            + small("A short form for groups planning in their own chat. About 2 minutes.")
            + checkbox("I agree to take part in this study", True, "Read the notice") + checkbox("I'm 18 or older", True)
            + radios("Did the group go?", [("Yes", ""), ("Partly", ""), ("No", ""), ("Don't know", "")], "g", 0)
            + textarea("Which stops did you go to?", "Breakfast on 100 Feet Road, the park, a coffee place", "", "", "which", 2)
            + field("Hands-on minutes you spent organizing this outing", "35", "", "Count the time you spent messaging, checking places and confirming, from first message to the day.", "mins")
            + radios("Did anyone repeat a task in the chat or in Maps?", [("Yes", ""), ("No", ""), ("Not sure", "")], "rep", 0))
    bar = actionbar(btn("Send", None))
    return phone("Outcome form", body, topbar("Isla research"), bar, h=1380)


@reg("S-25", "What would you change?", 1240)
def s25():
    body = (h("What would you change for the next group?", 1, 22)
            + small("Based on revision 2, which you tried on 7 Dec.")
            + radios("Which stop did you change?", [("Hoysala Tiffin Room", ""), ("Murals and park", ""), ("Roastery Lane → Kaapi Katte", "Changed in revision 2"), ("Paper Kite Books", "")], "cs", 2)
            + textarea("What we changed", "Swapped the tasting flight for filter coffee at Kaapi Katte. Same walk, much cheaper, and we still had time for the books.", "", "", "wc", 4)
            + field("Date tried", "Sun 7 Dec 2026", "", "", "dt")
            + textarea("One tip (optional)", "Sit upstairs, it's quieter.", "", "", "tip", 2)
            + notice("You mentioned Kabir. We'll ask his permission before his name can appear. Until then it shows as “a friend”.", "private", "lock"))
    bar = actionbar(btn("Preview", F("S-26")), btn("Leave without publishing", F("S-23"), "ghost"), note="Leaving keeps your attendance counted.")
    return phone("Correction draft", body, topbar("Correction", back=F("S-23")), bar, h=1240)


@reg("S-26", "Correction preview and publish", 1220)
def s26():
    pv = (f'<div style="border:2px solid {T["ink"]};border-radius:16px;overflow:hidden;background:{T["surface"]}">'
          f'<p style="margin:0;padding:6px 12px;background:{T["ink"]};color:#fff;font-size:12px;font-weight:600">What becomes public</p>'
          f'<div style="padding:16px;display:flex;flex-direction:column;gap:10px">'
          + row(badge("Tried version", "proposed"), wrap=True) + h(GUIDE_TITLE, 2, 18)
          + small(f"Original by {CREATOR}, version 2 · adapted by Meera S. · tried Sun 7 Dec 2026")
          + card(cap("What we changed") + small("<strong style='color:#17211E'>Stop 3:</strong> Roastery Lane → Kaapi Katte. Swapped the tasting flight for filter coffee. Same walk, much cheaper, and we still had time for the books.")
                 + small("Tip: sit upstairs, it's quieter."), pad=12, gap=6, bg=T["sunken"]) + "</div></div>")
    excl = card(cap("Never published") + f'<ul style="margin:0;padding-left:18px;font-size:14px;line-height:22px;color:{T["muted"]}">'
                f'<li>Who else went, and the group roster</li><li>Anyone\'s private conditions or spend</li><li>Starting areas or home locations</li>'
                f'<li>Research notes and answers</li><li>Kabir\'s name, until he agrees</li></ul>', gap=6)
    body = (h("Check what becomes public", 1, 22) + pv + excl
            + checkbox("Show my name as the adapting author", True, "Untick to publish as “a participant”."))
    bar = actionbar(btn("Publish correction", F("S-02")), btn("Back to edit", F("S-25"), "secondary"))
    return phone("Correction preview", body, topbar("Preview", back=F("S-25")), bar, h=1220)


@reg("S-27", "Compare routes", 1300)
def s27():
    def ver(lbl, kind, by, date, rows, href):
        return (f'<article style="background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:10px">'
                + row(badge(lbl, kind), cap(date), justify="space-between") + small(by) + route(*rows) + btn("Try this", href, "primary", True, None, True,
                                                                                                         aria=f"Try this: {lbl}") + "</article>")
    o = ver("Original · v2", "neutral", f"By {CREATOR}", "Visited 23 Nov 2026",
            [stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast", ext=False), stop(2, "Murals and park", "9:30 am", "Walk", ext=False),
             stop(3, "Roastery Lane", "10:30 am", "Tasting flight · ₹650", ext=False), stop(4, "Paper Kite Books", "11:45 am", "Browse", ext=False)], F("S-10"))
    t = ver("Tried version", "proposed", f"Adapted by Meera S. from {CREATOR}'s v2", "Tried 7 Dec 2026",
            [stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast", ext=False), stop(2, "Murals and park", "9:30 am", "Walk", ext=False),
             stop(3, "Kaapi Katte", "10:30 am", "Filter coffee · ₹120–160", ext=False, kind="proposed", tag=badge("Changed", "proposed")),
             stop(4, "Paper Kite Books", "11:20 am", "Browse", ext=False)], F("S-10"))
    body = (h("Compare the routes", 1, 22) + small("One stop differs. Try this pins the exact version you pick.") + o + t
            + cap("On screens wider than 600 px the two routes sit side by side with the changed stop aligned."))
    return phone("Compare routes", body, topbar(GUIDE_TITLE, back=F("S-02")), h=1300)


@reg("S-28", "Plan the next one", 1000)
def s28():
    body = (h("Plan the next one", 1, 22)
            + small("Your own outing. No one from the last one is added; you choose whom to invite.")
            + textarea("Paste a link or a note", "Saturday: idli at Filter House, then the Ulsoor Lake walk, end with chaat at Sri Sagar stall", "", "A reel, a map list or your own words.", "idea", 4)
            + btn("Read my idea", V("S-29-run"))
            + link("Start blank instead", F("S-20"), 14)
            + card(row(icon("mail", 20, T["info"]), small("You joined as a guest. Confirm an email so this plan is yours."), align="flex-start")
                   + link("Confirm my email", F("S-05"), 14), bg=T["info_bg"], border=T["info_bg"], pad=12, gap=6)
            + cap("Closing before the plan is created saves nothing."))
    return phone("Plan the next one", body, topbar("New outing", back=F("S-33")), h=1000)


@reg("S-29-run", "Review extracted stops · reading", 820)
def s29run():
    rp = run_panel("Reading your idea", [("Finding the places you named", "done", "3 places named"), ("Matching them to the catalogue", "now"),
                                         ("Checking order and travel", "todo")], "running")
    body = (h("Your stops", 1, 22) + small("From your note · nothing is created yet") + rp
            + f'<div aria-hidden="true" style="display:flex;flex-direction:column;gap:8px">{skeleton(72)}{skeleton(72)}{skeleton(72)}</div>'
            + card(cap("If the Companion is unavailable") + small("“We couldn't read that. Enter the stops yourself.” Manual entry opens with your note beside it."), pad=12, gap=4)
            + link("See the result", F("S-29"), 14))
    return phone("Extracting", body, topbar("New outing", back=F("S-28")), h=820)


@reg("S-29", "Review extracted stops", 1220)
def s29():
    choice = radios("Which Filter House?", [("Filter House, 12th Main, Indiranagar", "0.4 km from Ulsoor Lake"), ("Filter House, Double Road", "1.6 km")], "fh", 0)
    body = (h("Check your stops", 1, 22) + small("From your note. Fix anything before the plan is made.")
            + f'<ol style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            + f'<li style="list-style:none">{card(row(stepnum(1, "proposed"), p("<strong>Idli at Filter House</strong>")) + choice, pad=12, gap=8, border=T["proposed_border"], dashed=True)}</li>'
            + f'<li style="list-style:none">{card(row(stepnum(2), col(p("<strong>Ulsoor Lake walk</strong>"), small("Matched · Ulsoor Lake promenade · source: catalogue"), gap=0)), pad=12)}</li>'
            + f'<li style="list-style:none">{card(row(stepnum(3, "muted"), col(p("<strong>Chaat at Sri Sagar stall</strong>"), small("Unresolved: not in the catalogue"), gap=0)) + field("Where is it?", "", "Street or landmark", "", "u3"), pad=12, gap=8)}</li></ol>'
            + btn("Add a stop", None, "secondary", True, "plus"))
    bar = actionbar(btn("Create my plan", F("S-11")), note="Creates revision 1 of a plan you own. Then you choose whom to invite.")
    return phone("Review stops", body, topbar("New outing", back=F("S-28")), bar, h=1220)


@reg("S-30", "Inbox", 900)
def s30():
    def it(title, why, who, href, unread=False):
        dot = icon("dot", 12, T["primary"]) if unread else '<span style="width:12px"></span>'
        return (f'<li style="list-style:none"><a href="{href}" style="display:flex;gap:10px;align-items:flex-start;padding:12px;border-radius:10px;background:{T["surface"]};'
                f'border:1px solid {T["border"]};color:{T["ink"]};text-decoration:none">{dot}<div style="flex:1"><span style="display:block;font-weight:600">{title}</span>'
                f'<span style="font-size:14px;color:{T["muted"]}">{why}</span><span style="display:block;margin-top:4px">{badge(who, "info" if "research" in who else "neutral")}</span></div></a></li>')
    body = (h("Inbox", 1, 22)
            + h(PLAN_TITLE, 2, 16)
            + f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            + it("Revision 2 was agreed", "Why you see this: a material change to a plan you're in", "From Rohan", F("S-19"), True)
            + it("Did you go?", "Why: you agreed to be asked after the outing", "From Isla's research team", F("S-23")) + "</ul>"
            + h("Koramangala thali crawl", 2, 16)
            + f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            + it("You're invited", "Why: Divya shared an invite with you", "From Divya", F("S-13")) + "</ul>"
            + link("Email settings", F("S-32"), 14))
    return phone("Inbox", body, topbar("Isla", back=F("S-33")), h=900)


@reg("S-31", "Privacy and consent", 1460)
def s31():
    def tog(lbl, on, sub):
        return checkbox(lbl, on, sub)
    body = (h("Privacy and consent", 1, 22) + small("Each choice is separate. Saying no to research never stops you planning.")
            + card(tog("Take part in planning", True, "Needed to answer plans.")
                   + tog("Research use of my answers and notes", False, "Optional. Withdraw anytime; we remove it from every store.")
                   + tog("Optional interview recording", False, "")
                   + tog("Show my name on corrections I publish", True, ""), gap=4)
            + card(cap("Requests from others") + small("Meera asks to name you in a correction to “A slow Sunday in Indiranagar”.")
                   + row(btn("Allow", None, "secondary", False, None, False), btn("Don't allow", None, "ghost", False, None, False)), gap=8)
            + card(cap("Your data") + col(link("Download a copy of my data", "#", 14), link("Correct something", "#", 14), link("Erase my data", "#", 14), gap=4), gap=6)
            + card(cap("Grievance contact") + small("The product owner, at the pilot's monitored privacy mailbox. Replies within the time the law sets.") + link("Read the privacy notice", "#", 14), gap=6)
            + cap("Every change here is recorded with its time."))
    return phone("Privacy", body, topbar("Privacy", back=F("S-33")), h=1460)


@reg("S-32", "Notifications and planning preferences", 1020)
def s32():
    body = (h("Notifications", 1, 22)
            + checkbox("Email me about plans I'm in", True, "Invitations, agreed changes and the after-outing question.")
            + small("Quiet hours: no email 9 pm to 8 am. In-app messages always come first.")
            + checkbox("Email me from the research team", False, "Only if you've agreed to research.")
            + h("Planning preferences", 1, 22, 8)
            + small("Reused when you choose; never shared with a group unless you add them to a plan.")
            + checkbox("Vegetarian options", True) + checkbox("Step-free route", False) + checkbox("No long walks after noon", True))
    bar = actionbar(btn("Save", F("S-33")))
    return phone("Preferences", body, topbar("Settings", back=F("S-33")), bar, h=1020)


@reg("S-33", "My plans", 1080)
def s33():
    def pl(title, meta, role, status, kind, href, extra=""):
        return (f'<li style="list-style:none;padding:12px;border-radius:10px;background:{T["surface"]};border:1px solid {T["border"]};display:flex;flex-direction:column;gap:6px">'
                f'<a href="{href}" style="color:{T["ink"]};text-decoration:none;font-weight:600">{title}</a>'
                + row(badge(status, kind), cap(role), wrap=True) + small(meta) + extra + "</li>")
    body = (h("My plans", 1, 22)
            + h("Upcoming", 2, 16) + f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            + pl("Koramangala thali crawl", "Sat 13 Dec · invited by Divya", "Guest", "Not answered yet", "neutral", F("S-13")) + "</ul>"
            + h("Past", 2, 16) + f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            + pl(PLAN_TITLE, "Sun 7 Dec · you went to 3 of 4 stops", "Guest", "Agreed: revision 2", "agreed", F("S-10"),
                 btn("Plan the next one", F("S-28"), "secondary", True, None, False)) + "</ul>"
            + h("Drafts", 2, 16) + small("None"))
    top = topbar("Isla", right=iconbtn("inbox", "Inbox", F("S-30")) + iconbtn("settings", "Settings", F("S-32")))
    return phone("My plans", body, top, h=1080)
