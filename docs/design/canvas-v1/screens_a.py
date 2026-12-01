"""Public and creator screens S-01–S-09 (J-01, J-09). Full fidelity, 360 px."""
from data import *

S = {}


def reg(key, title, h):
    def d(fn):
        S[key] = (title, fn, h)
        return fn
    return d


def guide_card(title, by, meta, label, href, visited):
    return (f'<a href="{href}" style="display:flex;flex-direction:column;gap:8px;padding:16px;border:1px solid {T["border"]};border-radius:16px;'
            f'background:{T["surface"]};box-shadow:{E1};color:{T["ink"]};text-decoration:none">'
            f'{row(badge(label, "neutral"), cap("Visited " + visited), justify="space-between")}'
            f'<span style="font-family:{HEAD_FONT};font-size:18px;line-height:24px;font-weight:600">{title}</span>'
            f'<span style="font-size:14px;line-height:20px;color:{T["muted"]}">{by}</span>'
            f'<span class="tn" style="font-size:14px;line-height:20px;color:{T["muted"]}">{meta}</span></a>')


@reg("S-01", "Explore", 980)
def s01():
    filt = row(*[(f'<button type="button" aria-pressed="{"true" if on else "false"}" style="min-height:36px;padding:0 12px;border-radius:999px;'
                  f'border:1px solid {T["primary"] if on else T["border_strong"]};background:{T["primary_soft"] if on else T["surface"]};'
                  f'color:{T["primary"] if on else T["ink"]};font-size:14px;font-weight:600;font-family:{BODY_FONT}">{t}</button>')
                 for t, on in [("Indiranagar", True), ("Under ₹800", False), ("Half day", True), ("Step-free", False)]], wrap=True)
    body = (h("Outings people have actually done", 1, 22)
            + small("Checked by the Isla editors. Costs are what the author spent on the day they went.")
            + card(row(icon("chat", 20, T["primary"]), col(p("<strong>Have your own idea?</strong>", 15), small("Talk it through with Isla. You'll sign in first; nobody is invited until you share."), gap=0), align="flex-start")
                   + btn("Plan an outing", F("S-50"), "secondary", True, "plus", False), pad=12, gap=8)
            + filt
            + guide_card(GUIDE_TITLE, "by " + CREATOR + " · creator", "4 stops · about 4 h · ₹1,050 per person on the day · step-free: partly unknown",
                         "Observed visit", F("S-02"), "23 Nov 2026")
            + guide_card("Ulsoor Lake morning and idli", "by Farhan K. · creator", "3 stops · about 2.5 h · ₹320 per person · step-free: yes",
                         "Observed visit", F("S-02"), "16 Nov 2026")
            + guide_card("CMH Road bookshops and chaat", "Isla demo guide", "5 stops · about 3 h · ₹450 per person · step-free: unknown",
                         "Demo", F("S-02"), "9 Nov 2026")
            + card(small("Nothing quite right?") + row(link("Widen a filter", "#"), link("Start from a blank idea", F("S-05")), gap=16, wrap=True), pad=16))
    top = topbar("Isla", right=iconbtn("search", "Search guides") + link("Sign in", F("S-05"), 14) + '<span style="width:8px"></span>')
    return phone("Explore", body, top, h=980)


@reg("S-02", "Experience page", 1500)
def s02():
    head = (row(badge("Observed visit", "neutral"), badge("Editor-checked", "agreed", "check"), wrap=True)
            + h(GUIDE_TITLE, 1, 28)
            + small(f'By <strong style="color:{T["ink"]}">{CREATOR}</strong> · visited {VISITED} · about 4 hours · 4 stops'))
    facts = card(
        row(icon("clock", 20, T["muted"]), small("Rough duration: 4 h, 8:30 am to 12:30 pm"), align="flex-start")
        + row(icon("route", 20, T["muted"]), small("What I spent on 23 Nov 2026: <strong class='tn' style='color:#17211E'>₹1,050 per person</strong>. Prices may have changed."), align="flex-start")
        + row(icon("accessible", 20, T["muted"]), small("Step-free route: <strong style='color:#17211E'>unknown</strong> for the park path; other stops step-free."), align="flex-start"),
        gap=10)
    tip = card(cap("The firsthand tip", T["primary"], 600) + p("“Ask for the benne dosa before 9:30. It runs out, and the counter by the window is the quietest seat.”"), bg=T["primary_soft"], border=T["primary_soft"])
    corr = card(row(badge("2 tried versions", "proposed"), small("A group swapped the coffee stop on 7 Dec."), wrap=True)
                + link("Compare the routes", F("S-27"), 16, "chev"), gap=8)
    body = (head + facts + tabs2("route") + guide_route() + cap(OSRM) + tip + corr
            + row(link("Report this guide", F("S-04"), 14, "flag"), cap("Link preview shows title, author and visit date only"), justify="space-between", wrap=True))
    top = topbar("Guide", back=F("S-01"), right=iconbtn("share", "Share this guide"))
    bar = actionbar(btn("Try this", F("S-10")), note="Starts a private plan from this exact version. Nothing is posted.")
    return phone("Experience page", body, top, bar, h=1500)


@reg("S-03", "Unavailable", 640)
def s03():
    body = (f'<div style="display:flex;flex-direction:column;gap:12px;padding:48px 8px 0;align-items:flex-start">'
            + icon("alert", 32, T["muted"]) + h("This page isn't available", 1, 22)
            + p("It may have been removed or made private.", 16, T["muted"])
            + '<div style="height:8px"></div>' + btn("Explore guides", F("S-01"), "secondary") + "</div>")
    return phone("Unavailable", body, topbar("Isla"), h=640)


@reg("S-03-invite", "Unavailable · invite no longer valid", 640)
def s03invite():
    body = (f'<div style="display:flex;flex-direction:column;gap:12px;padding:48px 8px 0;align-items:flex-start">'
            + icon("alert", 32, T["muted"]) + h("This invite is no longer valid", 1, 22)
            + p("Ask the person who sent it for a new link.", 16, T["muted"])
            + '<div style="height:8px"></div>' + btn("Explore guides", F("S-01"), "secondary") + "</div>")
    return phone("Invite no longer valid", body, topbar("Isla"), h=640)


@reg("S-04", "Report this content", 900)
def s04():
    body = (h("Report this guide", 1, 22) + small(f"“{GUIDE_TITLE}” by {CREATOR}")
            + radios("What's wrong?", [("It shows my personal details", "We hide it right away while we check"),
                                        ("It's abusive or harassing", ""), ("It's inaccurate", "A closed place, a wrong price, a wrong route"),
                                        ("Something else", "")], "reason", 0)
            + textarea("Anything we should know? (optional)", "", "A short note is enough", "Don't include anyone's phone number or address.", "note", 3))
    bar = actionbar(btn("Send report", V("S-04-sent")))
    return phone("Report", body, topbar("Report", back=F("S-02")), bar, h=900)


@reg("S-04-sent", "Report this content · sent", 640)
def s04sent():
    body = (row(icon("check", 28, T["agreed"], 2.25), h("Report sent", 1, 22))
            + card(p("<strong>Case R-2041</strong>") + small("The guide is hidden while the operator checks it. We won't tell the author who reported it."), gap=6)
            + btn("Back to Explore", F("S-01"), "secondary"))
    return phone("Report sent", body, topbar("Report"), h=640)


@reg("S-05", "Sign in", 700)
def s05():
    body = (h("Sign in to keep this plan", 1, 22)
            + small("No password. We email you a link that brings you back here, to the plan you were starting.")
            + field("Email", "rohan.k@example.in", "", "We only use it to sign you in and for messages you choose.", "email", "email"))
    bar = actionbar(btn("Email me a sign-in link", V("S-05-sent")))
    return phone("Sign in", body, topbar("Sign in", back=F("S-02")), bar, h=700)


@reg("S-05-sent", "Sign in · check your email", 640)
def s05sent():
    body = (row(icon("mail", 28, T["info"]), h("Check your email", 1, 22))
            + small("We sent a link to <strong style='color:#17211E'>rohan.k@example.in</strong>. It works once, for 15 minutes, and opens the plan you were starting.")
            + btn("Open the plan (demo of the link)", F("S-10"), "primary")
            + link("Send a new link", F("S-05"), 14)
            + cap("An expired or used link lands here with “That link has expired. Send a new link”."))
    return phone("Check your email", body, topbar("Sign in", back=F("S-05")), h=640)


@reg("S-05-staff", "Sign in · staff code", 640)
def s05staff():
    body = (h("One more step", 1, 22) + small("Staff accounts also need the 6-digit code from your authenticator app.")
            + field("Authenticator code", "", "6 digits", "", "totp", "text", "Wrong code. 4 tries left.")
            + btn("Continue", F("S-34")))
    return phone("Staff code", body, topbar("Sign in"), h=640)


@reg("S-06", "My guides", 820)
def s06():
    def gl(title, status, kind, meta, href):
        return (f'<li style="list-style:none"><a href="{href}" style="display:flex;gap:12px;align-items:center;padding:12px;border-radius:10px;'
                f'background:{T["surface"]};border:1px solid {T["border"]};color:{T["ink"]};text-decoration:none">'
                f'<div style="flex:1;min-width:0">{row(badge(status, kind), wrap=True)}<span style="display:block;font-weight:600;margin-top:4px">{title}</span>'
                f'<span style="font-size:14px;color:{T["muted"]}">{meta}</span></div>{icon("chev", 20, T["muted"])}</a></li>')
    body = (row(h("My guides", 1, 22), btn("New guide", F("S-07"), "primary", False, "plus", False), justify="space-between")
            + h("Drafts", 2, 16)
            + f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">{gl("Koramangala thali crawl", "Draft", "neutral", "Saved 2 days ago · 2 of 4 stops", F("S-07"))}</ul>'
            + h("Published", 2, 16)
            + f'<ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            + gl(GUIDE_TITLE, "Published · v2", "agreed", "Tried by at least one group", F("S-09"))
            + gl("Old Madras Road breakfast", "Withdrawn", "danger", "Unpublished by you on 2 Nov", F("S-09")) + "</ul>")
    return phone("My guides", body, topbar("Isla", right=iconbtn("more", "Menu")), h=820)


@reg("S-07", "Guide editor", 1460)
def s07():
    def es(n, name, meta, err=None):
        e = (f'<p style="margin:4px 0 0;display:flex;gap:6px;font-size:14px;color:{T["danger"]};font-weight:500">{icon("alert", 16, T["danger"])}{err}</p>' if err else "")
        bd = T["danger"] if err else T["border"]
        return (f'<li style="list-style:none;display:flex;gap:8px;align-items:flex-start;padding:12px;border:1px solid {bd};border-radius:10px;background:{T["surface"]}">'
                f'{stepnum(n)}<div style="flex:1;min-width:0"><span style="display:block;font-weight:600">{name}</span>'
                f'<span style="font-size:14px;color:{T["muted"]}">{meta}</span>{e}</div>'
                f'<div style="display:flex;flex-direction:column">{iconbtn("up", f"Move stop {n} up")}{iconbtn("down", f"Move stop {n} down")}</div></li>')
    body = (row(badge("Draft", "neutral"), cap("Saved 10 s ago"), justify="space-between")
            + notice('<a href="#spend" style="color:#A3201A;font-weight:600">Add what you spent at Roastery Lane</a>', "danger", "alert", "1 thing to fix before you publish")
            + field("Title", GUIDE_TITLE, "", "", "title")
            + field("City", "Bengaluru · Indiranagar", "", "", "city")
            + h("Stops, in order", 2, 16)
            + f'<ol style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
            + es(1, "Hoysala Tiffin Room", "From the catalogue · ₹180")
            + es(2, "12th Main murals to Defence Colony Park", "Free text · free")
            + f'<li style="list-style:none;display:flex;flex-direction:column;gap:10px;padding:12px;border:1px solid {T["danger"]};border-radius:10px;background:{T["surface"]}">'
            + row(stepnum(3), col(p("<strong>Roastery Lane</strong>"), small("From the catalogue"), gap=0, extra="flex:1"),
                  f'<div style="display:flex;flex-direction:column">{iconbtn("up", "Move stop 3 up")}{iconbtn("down", "Move stop 3 down")}</div>', align="flex-start")
            + field("What you spent here, per person", "", "e.g. 650", "Shown as “what I spent on 23 Nov”, never as today's price.", "spend", "text", "Enter what you spent, or 0 if it was free", "₹")
            + "</li>"
            + es(4, "Paper Kite Books", "From the catalogue · ₹220") + "</ol>"
            + btn("Add a stop", None, "secondary", True, "plus")
            + field("Visit date", "23/11/2026", "", "", "date")
            + field("Rough duration", "About 4 hours", "", "", "dur")
            + textarea("One tip for the next group", "Ask for the benne dosa before 9:30. It runs out.", "", "", "tip", 2)
            + radios("Who can see it", [("Anyone with the link", "Listed in Explore only after an editor checks it"), ("Only me", "")], "vis", 0)
            + card(cap("Photo (optional)") + row(f'<div aria-hidden="true" style="width:72px;height:72px;border-radius:10px;background:{T["primary_soft"]}"></div>',
                                                 col(small("dosa-counter.jpg · 1.2 MB"), btn("Replace photo", None, "secondary", False, None, False), gap=6), align="flex-start")
                   + field("Describe the photo for people who can't see it", "Benne dosa on a steel plate by the window counter", "", "Required with a photo.", "alt")
                   + checkbox("I took this photo or have permission to share it", False, "Needed before the photo can be published."), gap=10))
    bar = actionbar(btn("Preview", F("S-08")), note="Autosaves as you type")
    return phone("Guide editor", body, topbar("Edit guide", back=F("S-06")), bar, h=1460)


@reg("S-08", "Publication preview", 1180)
def s08():
    prev = (f'<div style="border:2px solid {T["ink"]};border-radius:16px;overflow:hidden;background:{T["surface"]}">'
            f'<p style="margin:0;padding:6px 12px;background:{T["ink"]};color:#fff;font-size:12px;font-weight:600">Exactly what readers will see</p>'
            f'<div style="padding:16px;display:flex;flex-direction:column;gap:12px">'
            + row(badge("Observed visit", "neutral"), wrap=True) + h(GUIDE_TITLE, 2, 22)
            + small(f"By {CREATOR} · visited {VISITED} · about 4 hours") + small("What I spent on 23 Nov 2026: ₹1,050 per person")
            + route(stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast · 45 min", ext=False),
                    stop(2, "12th Main murals to Defence Colony Park", "9:30 am", "Walk · 50 min", ext=False),
                    stop(3, "Roastery Lane", "10:30 am", "Coffee tasting · 60 min", ext=False),
                    stop(4, "Paper Kite Books", "11:45 am", "Browse · 40 min", ext=False))
            + small("“Ask for the benne dosa before 9:30…”") + "</div></div>")
    lp = card(cap("Link preview in a chat") + row(f'<div aria-hidden="true" style="width:56px;height:56px;border-radius:8px;background:{T["primary_soft"]}"></div>',
                                                    col(p("<strong>" + GUIDE_TITLE + "</strong>", 14), cap("Isla · Ananya R. · visited 23 Nov 2026"), gap=2)),
              pad=12, gap=8)
    body = (h("Check before you publish", 1, 22) + prev + lp
            + card(small("<strong style='color:#17211E'>Audience:</strong> anyone with the link. Listed in Explore after an editor's check.")
                   + small("<strong style='color:#17211E'>Never shown:</strong> your email, who you went with, your draft notes."), gap=6)
            + notice("Publish is blocked until the photo-rights box is ticked or the photo is removed.", "danger", "alert",
                     action=f' <a href="{F("S-07")}" style="color:#A3201A;font-weight:600">Fix in the editor</a>')
            + cap("Variant shown: one blocking reason. With none, Publish asks once: “Publish version 1 for anyone with the link?”"))
    bar = actionbar(btn("Publish", F("S-09")), btn("Back to edit", F("S-07"), "secondary"))
    return phone("Publication preview", body, topbar("Preview", back=F("S-07")), bar, h=1180)


@reg("S-09", "Guide versions and activity", 1000)
def s09():
    def ver(v, when, note, kind):
        return (f'<li style="list-style:none;display:flex;justify-content:space-between;gap:8px;padding:12px 0;border-bottom:1px solid {T["border"]}">'
                f'<div><span style="font-weight:600">Version {v}</span><span style="display:block;font-size:14px;color:{T["muted"]}">{note}</span></div>'
                f'<div style="text-align:right">{badge(when, kind)}</div></li>')
    body = (h(GUIDE_TITLE, 1, 22) + row(badge("Published · v2", "agreed", "check"), cap("Link: isla.app/e/7KQ2"), wrap=True)
            + card(h("Activity", 2, 16) + p("<strong>Tried by at least one group</strong>")
                   + small("We never show who tried it or when. Counts under 3 are shown as “at least one” to protect small groups.")
                   + row(badge("2 tried versions", "proposed"), link("See the correction", F("S-27"), 14), wrap=True), gap=8)
            + card(h("Versions", 2, 16) + f'<ul style="margin:0;padding:0">'
                   + ver(2, "Current", "Fixed the bookshop's Sunday hours · 28 Nov", "agreed")
                   + ver(1, "Replaced", "First published · 24 Nov", "neutral") + "</ul>", gap=4)
            + notice("Nothing removed by a moderator.", "neutral", "shield")
            + row(btn("Edit as new version", F("S-07"), "secondary", False, "edit", False), btn("Unpublish", None, "danger", False, None, False), wrap=True)
            + cap("Unpublish asks once, then readers of the link see S-03."))
    return phone("Guide activity", body, topbar("Guide", back=F("S-06")), h=1000)
