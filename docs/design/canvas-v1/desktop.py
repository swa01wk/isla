"""Desktop browser layouts (1280 px) of the participant web app, S-01–S-33.

Same screens, wider layout (UI_DESIGN.md, Navigation model): a site header replaces the phone top bar,
the workspace tabs become a left sidebar, and actions sit inline. S-02, S-07, S-10, S-16, S-17 and S-27
get two-column layouts; the rest use one readable column.
"""
import re
from lib import *
from data import *
import screens_a
import screens_b
import screens_c
import screens_d
from chat import *

PHONE = {}
for m in (screens_a, screens_b, screens_c, screens_d):
    PHONE.update(m.S)


def D(name):
    """Desktop file name for a phone artboard file name."""
    return name.replace(".dc.html", "-desktop.dc.html")


def relink(html):
    phone_files = {F(k) if k in F_KEYS else V(k) for k in PHONE}
    return re.sub(r'href="([^"]+\.dc\.html)"', lambda m: f'href="{D(m.group(1))}"' if m.group(1) in phone_files else m.group(0), html)


F_KEYS = {f"S-{i:02d}" for i in range(1, 53)}

PUBLIC = {"S-01", "S-02", "S-03", "S-04", "S-05", "S-13", "S-27", "S-24"}


def header(signed_in=True):
    def nl(lbl, href):
        return f'<a href="{href}" style="color:{T["ink"]};text-decoration:none;font-size:15px;font-weight:600;padding:8px 4px">{lbl}</a>'
    nav = (nl("Explore", F("S-01")) + nl("My plans", F("S-33")) + nl("My guides", F("S-06"))) if signed_in else nl("Explore", F("S-01"))
    right = (iconbtn("inbox", "Inbox", F("S-30")) + iconbtn("settings", "Settings", F("S-32"))
             + f'<span aria-label="Signed in as Meera" style="width:36px;height:36px;border-radius:999px;background:{T["primary_soft"]};color:{T["primary"]};display:inline-flex;align-items:center;justify-content:center;font-weight:700">M</span>'
             ) if signed_in else link("Sign in", F("S-05"), 15)
    return (f'<header style="display:flex;align-items:center;gap:24px;min-height:64px;padding:0 32px;background:{T["surface"]};border-bottom:1px solid {T["border"]}">'
            f'<a href="{F("S-33") if signed_in else F("S-01")}" style="font-family:{HEAD_FONT};font-size:22px;font-weight:700;color:{T["primary"]};text-decoration:none">Isla</a>'
            f'<nav aria-label="Main" style="display:flex;gap:16px;flex:1">{nav}</nav><div style="display:flex;gap:8px;align-items:center">{right}</div></header>')


def ws_sidebar(active, title=PLAN_TITLE, sub=f"{PLAN_DATE} · 5 people", unread=3):
    """Workspace sections on desktop (CR-01 adds Chat, Ask Isla privately and What Isla remembers)."""
    items = [("plan", "Plan", "list", F("S-10")), ("map", "Map", "map", V("S-10-map")), ("chat", "Chat", "chat", F("S-48")), ("group", "Group", "users", F("S-18")),
             ("more", "History", "history", F("S-19")), ("private", "Ask Isla privately", "lock", F("S-49")), ("memory", "What Isla remembers", "brain", F("S-52")),
             ("share", "Share invite", "share", F("S-11")), ("c", "Outing constraints", "settings", F("S-12")),
             ("e", "Edit stops", "edit", F("S-20")), ("k", "Personal link", "lock", F("S-14")), ("x", "Close the plan", "x", F("S-21"))]

    def extra(k):
        if k == "chat" and active != "chat" and unread:
            return (f'<span class="tn" aria-label="{unread} unread" style="margin-left:auto;min-width:20px;padding:0 6px;border-radius:999px;background:{T["primary"]};color:#fff;'
                    f'font-size:12px;line-height:20px;font-weight:700;text-align:center">{unread}</span>')
        return ""
    lis = "".join(
        f'<li style="list-style:none"><a href="{h_}"{" aria-current=\"page\"" if k == active else ""} style="display:flex;gap:10px;align-items:center;min-height:40px;padding:0 12px;border-radius:10px;'
        f'text-decoration:none;font-size:15px;font-weight:600;color:{T["primary"] if k == active else T["ink"]};background:{T["primary_soft"] if k == active else "transparent"}">'
        f'{icon(ic, 18)}{lbl}{extra(k)}</a></li>' for k, lbl, ic, h_ in items)
    return (f'<aside style="flex:0 1 248px;min-width:200px;padding:24px 16px;border-right:1px solid {T["border"]};background:{T["surface"]};display:flex;flex-direction:column;gap:16px">'
            f'<div><p style="margin:0;font-family:{HEAD_FONT};font-size:18px;line-height:24px;font-weight:700">{title}</p>'
            f'<p style="margin:4px 0 0;font-size:14px;color:{T["muted"]}">{sub}</p></div>'
            f'<nav aria-label="Plan sections"><ul style="margin:0;padding:0;display:flex;flex-direction:column;gap:2px">{lis}</ul></nav>'
            f'<p style="margin:auto 0 0;font-size:12px;line-height:16px;color:{T["subtle"]}">Organizer-only items are hidden for members.</p></aside>')


def unfull(html):
    return html.replace("width:100%;min-height:48px", "min-height:48px").replace("width:100%;min-height:40px", "min-height:40px")


def shell(main, signed_in=True, sidebar=None, crumb=None):
    c = ""
    if crumb:
        back, label = crumb
        c = f'<a href="{back}" style="display:inline-flex;gap:6px;align-items:center;color:{T["primary"]};font-weight:600;font-size:14px;text-decoration:none">{icon("back", 16)}{label}</a>'
    side = sidebar or ""
    return (f'<div style="min-height:100vh;background:{T["sunken"]};font-family:{BODY_FONT};color:{T["ink"]};font-size:16px;line-height:24px">'
            f'{header(signed_in)}<div style="display:flex;flex-wrap:wrap;align-items:stretch">{side}'
            f'<main style="flex:999 1 560px;min-width:0;padding:32px 40px 48px;display:flex;flex-direction:column;gap:20px">{c}{main}</main></div></div>')


def two_col(left, right, left_w="1.6fr", right_w="1fr"):
    return (f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:24px;align-items:start;max-width:1120px">'
            f'<div style="display:flex;flex-direction:column;gap:16px;min-width:0">{left}</div>'
            f'<div style="display:flex;flex-direction:column;gap:16px;min-width:0">{right}</div></div>')


def generic(key):
    """One readable column built from the phone screen's parts."""
    CAP.clear()
    title, fn, _ = PHONE[key]
    fn()
    body = CAP.get("body", "")
    acts = CAP.get("actions", [])
    note = CAP.get("note", "")
    top = CAP.get("top", {})
    act_html = ""
    if acts:
        act_html = (f'<div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap;padding-top:8px;border-top:1px solid {T["border"]}">'
                    + "".join(unfull(a) for a in acts)
                    + (f'<span style="font-size:14px;color:{T["subtle"]}">{note}</span>' if note else "") + "</div>")
    tab = CAP.get("tab")
    centre = "" if tab else "margin:0 auto;"
    col_ = f'<div style="max-width:720px;width:100%;{centre}display:flex;flex-direction:column;gap:16px">{body}{act_html}</div>'
    side = ws_sidebar(tab) if tab else None
    crumb = (top.get("back"), "Back") if top.get("back") and not tab else None
    if crumb:
        col_ = col_.replace('gap:16px">', 'gap:16px">' + f'<a href="{crumb[0]}" style="display:inline-flex;gap:6px;align-items:center;color:{T["primary"]};font-weight:600;font-size:14px;text-decoration:none">{icon("back", 16)}Back</a>', 1)
        crumb = None
    return shell(col_, key[:4] not in PUBLIC, side, crumb)


# ---------- custom two-column layouts ----------
def d02():
    from screens_a import S as A
    left = (row(badge("Observed visit", "neutral"), badge("Editor-checked", "agreed", "check"), wrap=True) + h(GUIDE_TITLE, 1, 28)
            + small(f'By <strong style="color:{T["ink"]}">{CREATOR}</strong> · visited {VISITED} · about 4 hours · 4 stops')
            + card(tabs2("route") + guide_route() + cap(OSRM), gap=8)
            + card(cap("The firsthand tip", T["primary"], 600) + p("“Ask for the benne dosa before 9:30. It runs out, and the counter by the window is the quietest seat.”"),
                   bg=T["primary_soft"], border=T["primary_soft"]))
    right = (card(h("Before you ask your friends", 2, 18)
                  + row(icon("clock", 20, T["muted"]), small("About 4 h, 8:30 am to 12:30 pm"), align="flex-start")
                  + row(icon("route", 20, T["muted"]), small("What I spent on 23 Nov 2026: <strong style='color:#17211E'>₹1,050 per person</strong>. Prices may have changed."), align="flex-start")
                  + row(icon("accessible", 20, T["muted"]), small("Step-free: <strong style='color:#17211E'>unknown</strong> for the park path"), align="flex-start")
                  + btn("Try this", F("S-10")) + cap("Starts a private plan from this exact version. Nothing is posted."), gap=12, shadow=True)
             + card(row(badge("2 tried versions", "proposed")) + small("A group swapped the coffee stop on 7 Dec.") + link("Compare the routes", F("S-27"), 16, "chev"), gap=8)
             + link("Report this guide", F("S-04"), 14, "flag"))
    return shell(two_col(left, right), False, crumb=(F("S-01"), "Explore"))


def d07():
    es = lambda n, name, meta: (f'<li style="list-style:none;display:flex;gap:8px;align-items:center;padding:12px;border:1px solid {T["border"]};border-radius:10px;background:{T["surface"]}">'
                                f'{stepnum(n)}<div style="flex:1"><span style="display:block;font-weight:600">{name}</span><span style="font-size:14px;color:{T["muted"]}">{meta}</span></div>'
                                f'{iconbtn("up", f"Move stop {n} up")}{iconbtn("down", f"Move stop {n} down")}</li>')
    stop3 = (f'<li style="list-style:none;display:flex;flex-direction:column;gap:10px;padding:12px;border:1px solid {T["danger"]};border-radius:10px;background:{T["surface"]}">'
             + row(stepnum(3), col(p("<strong>Roastery Lane</strong>"), small("From the catalogue"), gap=0, extra="flex:1"), iconbtn("up", "Move stop 3 up") + iconbtn("down", "Move stop 3 down"))
             + field("What you spent here, per person", "", "e.g. 650", "Shown as “what I spent on 23 Nov”.", "spend", "text", "Enter what you spent, or 0 if it was free", "₹") + "</li>")
    left = (row(badge("Draft", "neutral"), cap("Saved 10 s ago"), gap=12)
            + notice('<a href="#spend" style="color:#A3201A;font-weight:600">Add what you spent at Roastery Lane</a>', "danger", "alert", "1 thing to fix before you publish")
            + card(h("Stops, in order", 2, 18) + '<ol style="margin:0;padding:0;display:flex;flex-direction:column;gap:8px">'
                   + es(1, "Hoysala Tiffin Room", "From the catalogue · ₹180") + es(2, "12th Main murals to Defence Colony Park", "Free text · free")
                   + stop3 + es(4, "Paper Kite Books", "From the catalogue · ₹220") + "</ol>" + btn("Add a stop", None, "secondary", False, "plus", False), gap=12))
    right = card(h("About the outing", 2, 18) + field("Title", GUIDE_TITLE, "", "", "title") + field("City", "Bengaluru · Indiranagar", "", "", "city")
                 + '<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">' + field("Visit date", "23/11/2026", "", "", "date") + field("Rough duration", "About 4 hours", "", "", "dur") + "</div>"
                 + textarea("One tip for the next group", "Ask for the benne dosa before 9:30. It runs out.", "", "", "tip", 2)
                 + radios("Who can see it", [("Anyone with the link", "Listed in Explore after an editor's check"), ("Only me", "")], "vis", 0)
                 + row(f'<div aria-hidden="true" style="width:72px;height:72px;border-radius:10px;background:{T["primary_soft"]}"></div>',
                       col(small("dosa-counter.jpg · 1.2 MB"), btn("Replace photo", None, "secondary", False, None, False), gap=6), align="flex-start")
                 + field("Describe the photo for people who can't see it", "Benne dosa on a steel plate by the window counter", "", "Required with a photo.", "alt")
                 + checkbox("I took this photo or have permission to share it", False)
                 + row(btn("Preview", F("S-08"), "primary", False, None, False), cap("Autosaves as you type")), gap=12)
    return shell(two_col(h("Edit guide", 1, 28) + left, right), True, crumb=(F("S-06"), "My guides"))


def chat_panel(active, inner, comp, banner="", unread=3):
    """Desktop: the plan's conversation as a panel beside the plan (S-48); the private Companion chat (S-49) behind the "Only you" tab."""
    def tb(k, lbl, ic, href, extra=""):
        on = k == active
        c = (T["private"] if k == "private" else T["primary"]) if on else T["muted"]
        return (f'<a href="{href}" role="tab" aria-selected="{"true" if on else "false"}" style="flex:1;display:flex;gap:6px;align-items:center;justify-content:center;min-height:48px;'
                f'border-bottom:2px solid {c if on else "transparent"};color:{c};font-size:14px;font-weight:600;text-decoration:none">{icon(ic, 18, c)}{lbl}{extra}</a>')
    ub = (f'<span class="tn" style="min-width:18px;padding:0 5px;border-radius:999px;background:{T["primary"]};color:#fff;font-size:11px;line-height:18px;font-weight:700;text-align:center">{unread}</span>'
          if unread and active != "group" else "")
    tabs = (f'<div role="tablist" aria-label="Conversations" style="display:flex;border-bottom:1px solid {T["border"]}">'
            + tb("group", "Group chat", "chat", D(F("S-48")), ub) + tb("private", "Only you · Isla", "lock", D(F("S-49"))) + "</div>")
    return (f'<aside aria-label="Conversation" style="flex:0 1 400px;min-width:320px;align-self:stretch;display:flex;flex-direction:column;background:{T["surface"]};'
            f'border:1px solid {T["border"]};border-radius:16px;overflow:hidden">{tabs}{banner}'
            f'<div style="flex:1;padding:16px;display:flex;flex-direction:column;gap:14px;background:{T["sunken"]}">{inner}</div>{comp}</aside>')


def with_panel(plan_col, panel, active="plan", side=None):
    main = (f'<div style="display:flex;flex-wrap:wrap;gap:24px;align-items:flex-start;max-width:1120px">'
            f'<div style="flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:16px">{plan_col}</div>{panel}</div>')
    return shell(main, True, side or ws_sidebar(active))


def plan_full():
    from screens_b import plan_stop
    return (card(row(badge("Revision 1 · not agreed yet", "neutral"), cap("Updated 4 min ago"), wrap=True) + h(PLAN_TITLE, 1, 28)
                 + small(f'{PLAN_DATE} · 8:30 am to about 12:30 pm · started from <a href="{F("S-02")}">{GUIDE_TITLE}</a>, version 2'), gap=6)
            + card(row(badge("Proposed", "proposed"), cap("3 of 5 answered"), justify="space-between") + p("<strong>A change to stop 3, Roastery Lane</strong>")
                   + small("Someone's limit doesn't fit this stop. The Companion found two smaller changes.") + btn("Compare the options", F("S-16"), "primary", False, None, False),
                   border=T["proposed_border"], dashed=True, gap=8)
            + card(tabs2("route") + route(
                plan_stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast · 100 Feet Road · 45 min", "₹160–220 per person"), leg("Walk 6 min"),
                plan_stop(2, "12th Main murals to Defence Colony Park", "9:30 am", "Walk · 50 min · step-free path: unknown", "Free"), leg("Walk 8 min"),
                plan_stop(3, "Roastery Lane", "10:30 am", "Coffee tasting flight · 60 min", "₹600–700 per person",
                          tag=badge("1 condition", "private", "lock") + badge("change proposed", "proposed")), leg("Auto 12 min · ₹70–90"),
                plan_stop(4, "Paper Kite Books", "11:45 am", "Browse · 40 min · Sunday hours: unknown", "₹0–250 per person",
                          tag=badge("hours unknown", "proposed", "tilde"))) + cap(OSRM), gap=8)
            + card(row(small("<strong style='color:#17211E'>Per person, whole outing</strong>"), p("<strong class='tn'>₹780–1,200</strong>"), justify="space-between")
                   + cap("Unknowns are not counted as zero."), pad=12, gap=4)
            + notice("Companion: 3 of 4 proposals left for this plan.", "info", "route")
            + card(row(btn("Share invite", F("S-11"), "secondary", False, "share", False),
                       small("<strong style='color:#17211E'>Publish</strong> opens after the outing, to share what your group changed."), wrap=True), pad=12, gap=8))


def plan_compact(agreed=False):
    sts = [("Hoysala Tiffin Room", "8:30 am"), ("Murals to Defence Colony Park", "9:30 am"),
           ("Kaapi Katte" if agreed else "Roastery Lane", "10:30 am"), ("Paper Kite Books", "11:20 am" if agreed else "11:45 am")]
    b = badge("Agreed: revision 2", "agreed", "check") if agreed else badge("Revision 1 · not agreed yet", "neutral")
    return (card(row(b, wrap=True) + h(PLAN_TITLE, 1, 28) + small(f"{PLAN_DATE} · 5 people"), gap=6)
            + card(route(*[stop(i + 1, n, tm, "", ext=False) for i, (n, tm) in enumerate(sts)]) + link("Open the full plan", F("S-10"), 14, "chev"), gap=8))


def d10():
    from chat import group_thread, log, composer
    panel = chat_panel("group", log(group_thread()[-6:]), composer())
    return with_panel(plan_full(), panel)


def _phone(key):
    CAP.clear()
    PHONE[key][1]()
    return CAP.get("body", ""), CAP.get("chatbottom", "")


def d48(key, active="group", agreed=False, banner="", unread=None, side=None, compact=None):
    body, comp = _phone(key)
    u = 0 if active == "group" else 3
    if unread is not None:
        u = unread
    panel = chat_panel(active, body, comp, banner, u)
    return with_panel(compact if compact is not None else plan_compact(agreed), panel, "chat" if active == "group" else "private", side)


def d48offline():
    ban = (f'<div role="status" style="display:flex;gap:8px;align-items:center;padding:10px 16px;background:{T["ink"]};color:#fff;font-size:14px;line-height:20px">'
           f'{icon("offline", 18, "#FFFFFF")}<span class="tn">Offline · last refreshed 10:05 am</span></div>')
    return d48("S-48-offline", agreed=True, banner=ban, unread=0)


def private_banner():
    return only_you_banner("Only you see this · Isla never posts this to the group").replace("position:sticky;top:56px;z-index:2;", "")


def solo_side(active):
    return ws_sidebar(active, screens_d.SOLO_TITLE, f"{screens_d.SOLO_DATE} · only you", 0)


def solo_plan():
    CAP.clear()
    PHONE["S-10-solo"][1]()
    return CAP.get("body", "")


def d10solo():
    body = solo_plan().replace(f'href="{V("S-49-solo")}"', f'href="{D(V("S-49-solo"))}"')
    panel = chat_panel("group", log([sysmsg("Only you so far. Your group chat starts when someone joins.", "users")], "Group chat messages"),
                       composer(disabled_reason="Share the invite to start chatting with your group."), "", 0)
    return with_panel(body, panel, side=solo_side("plan"))


def d49solo():
    body, comp = _phone("S-49-solo")
    panel = chat_panel("private", body, comp, private_banner(), 0)
    compact = (card(row(badge("Revision 1 · yours", "neutral")) + h(screens_d.SOLO_TITLE, 1, 28) + small(f"{screens_d.SOLO_DATE} · only you"), gap=6)
               + card(route(stop(1, "Filter House, 12th Main", "8:00 am", "", ext=False), stop(2, "Ulsoor Lake promenade", "9:00 am", "", ext=False),
                            stop(3, "Sri Sagar chaat stall", "10:30 am", "", ext=False)), gap=8))
    return with_panel(compact, panel, side=solo_side("private"))


def d50(key):
    """Plan an outing on desktop: the conversation on the left, the live draft on the right."""
    import screens_d as sd
    convo = {
        "S-50": [isla("4:02 pm", "Tell Isla where you'd like to go, and when."),
                 msg("Meera", "4:03 pm", "saturday morning near ulsoor. idli somewhere, a walk by the lake, then chaat. nothing too loud", own=True),
                 isla("4:03 pm", "Here's a first draft, on the right. One stop needs a choice and one I couldn't find.", "",
                      mem_chips("Quiet places (you)", "Vegetarian (you)", private=True))],
        "S-50-empty": [isla("", "Tell Isla where you'd like to go, and when.")],
        "S-50-unavailable": [msg("Meera", "4:03 pm", "saturday morning near ulsoor. idli, lake walk, then chaat", own=True),
                             isla("4:03 pm", "Isla can't reply right now. Enter your stops yourself; your message stays here beside them.")],
        "S-50-next": [isla("7:40 pm", "Tell Isla where you'd like to go, and when."),
                      msg("Meera", "7:41 pm", "a slow afternoon in indiranagar: books, then a quiet café, dosa for dinner", own=True),
                      isla("7:41 pm", "Here's a draft from places in the catalogue, on the right.", "", mem_chips("Quiet places (you)", private=True))],
    }[key]
    comp = {"S-50": composer("Tell Isla more, or ask to change a stop", "po", ""), "S-50-empty": composer("Where and when?", "po0", ""),
            "S-50-unavailable": "", "S-50-next": composer("Tell Isla more", "pn", "")}[key]
    left = (f'<section aria-label="Conversation with Isla" style="flex:1 1 420px;min-width:0;display:flex;flex-direction:column;background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;overflow:hidden">'
            f'<div style="flex:1;padding:16px;background:{T["sunken"]};min-height:360px">{log(convo, "Conversation with Isla")}</div>{comp}</section>')
    if key == "S-50":
        right = sd.draft_list()
    elif key == "S-50-empty":
        right = card(h("Your draft", 2, 18) + small("Stops appear here as you talk. You check them before anything is created.")
                     + link("Enter stops myself", F("S-29"), 14), gap=8)
    elif key == "S-50-unavailable":
        right = card(h("Your stops", 2, 18) + field("Stop 1", "Idli at Filter House", "", "", "m1") + field("Stop 2", "Ulsoor Lake walk", "", "", "m2")
                     + field("Stop 3", "", "Name or landmark", "", "m3") + btn("Add a stop", None, "secondary", False, "plus", False), gap=10)
    else:
        CAP.clear()
        PHONE["S-50-next"][1]()
        b = CAP["body"]
        right = b[b.index('<section aria-label="Draft stops"'):].split("</section>", 1)[0] + "</section>"
    chk = card(btn("Check these stops", F("S-29"), "primary", False, None, False) + cap("Nothing is created until you check the stops. The plan will be yours; nobody is invited until you share it."), pad=12, gap=6)
    intro = {"S-50-next": notice("A new plan you'll own. No one from “Sunday in Indiranagar” is added; you choose whom to invite.", "agreed", "check")}.get(key, "")
    main = (h("Plan an outing" if key != "S-50-next" else "New outing: talk it through", 1, 28) + intro
            + f'<div style="display:flex;flex-wrap:wrap;gap:24px;align-items:flex-start;max-width:1120px">{left}'
              f'<div style="flex:1 1 340px;min-width:0;display:flex;flex-direction:column;gap:16px">{right}{chk}</div></div>')
    back = (F("S-28"), "Plan the next one") if key == "S-50-next" else (F("S-33"), "My plans")
    return shell(main, True, crumb=back)


def d16():
    from screens_b import option, s16_source, S16_CHIPS_A, S16_CHIPS_B
    a = option("A", "Swap to Kaapi Katte", "Replace stop 3 with filter coffee at Kaapi Katte, 12th Main, 10:30 am",
               "₹120–160 at this stop · whole outing ₹300–660", "Walk 5 min instead of 8; auto 14 min instead of 12 · ends about 25 min earlier",
               "fits", ["Kaapi Katte fits your ₹400 limit.", "Hours checked 2 days ago from the venue's own page",
                        "A 30-minute stop instead of 60, so the bookshop is reached at 11:20 am"], "Sources checked 2 days ago", F("S-17"), S16_CHIPS_A)
    b = option("B", "Keep Roastery Lane, one pour-over", "Same stop, a single pour-over instead of the tasting flight",
               "₹350–450 at this stop · whole outing ₹530–950", "No change",
               "may", ["The range crosses your ₹400 limit, so it may go over.", "Provisional: price from the menu photo, 3 weeks old",
                       "Tasting flight not included"], "Menu 3 weeks old", F("S-17"), S16_CHIPS_B)
    main = (h("Two smaller changes for Roastery Lane", 1, 28) + s16_source()
            + row(badge("3 of 5 answered", "neutral"), badge("1 condition on this stop", "private", "lock"), small("At most two options. Everything else stays as agreed."), wrap=True)
            + f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:24px;align-items:start;max-width:1120px">{a}{b}</div>')
    return shell(main, True, ws_sidebar("plan"))


def d17():
    from screens_b import s17_diff, s17_fit, s17_buttons
    left = h("Option A: Swap to Kaapi Katte", 1, 28) + s17_diff()
    right = (s17_fit() + card(h("Your answer", 2, 18) + "".join(unfull(x) for x in s17_buttons()[:2]) + s17_buttons()[2]
                              + cap("Decline needs no reason. Your answer counts only for revision 2."), gap=10))
    return shell(two_col(left, right), True, ws_sidebar("plan"))


def d27():
    from screens_c import S as C
    def ver(lbl, kind, by, date, rows):
        return (f'<article style="background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;padding:20px;display:flex;flex-direction:column;gap:10px">'
                + row(badge(lbl, kind), cap(date), justify="space-between") + small(by) + route(*rows)
                + unfull(btn("Try this", F("S-10"), "primary", True, None, True, aria=f"Try this: {lbl}")) + "</article>")
    o = ver("Original · v2", "neutral", f"By {CREATOR}", "Visited 23 Nov 2026",
            [stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast", ext=False), stop(2, "Murals and park", "9:30 am", "Walk", ext=False),
             stop(3, "Roastery Lane", "10:30 am", "Tasting flight · ₹650", ext=False), stop(4, "Paper Kite Books", "11:45 am", "Browse", ext=False)])
    t = ver("Tried version", "proposed", f"Adapted by Meera S. from {CREATOR}'s v2", "Tried 7 Dec 2026",
            [stop(1, "Hoysala Tiffin Room", "8:30 am", "Breakfast", ext=False), stop(2, "Murals and park", "9:30 am", "Walk", ext=False),
             stop(3, "Kaapi Katte", "10:30 am", "Filter coffee · ₹120–160", ext=False, kind="proposed", tag=badge("Changed", "proposed")),
             stop(4, "Paper Kite Books", "11:20 am", "Browse", ext=False)])
    main = (h("Compare the routes", 1, 28) + small(f"{GUIDE_TITLE} · one stop differs (stop 3). Try this pins the exact version you pick.")
            + f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:24px;max-width:1120px">{o}{t}</div>')
    return shell(main, False, crumb=(F("S-02"), "Back to the guide"))


CUSTOM = {"S-02": d02, "S-07": d07, "S-10": d10, "S-16": d16, "S-17": d17, "S-27": d27,
          "S-48": lambda: d48("S-48"), "S-48-mention": lambda: d48("S-48-mention"), "S-48-limits": lambda: d48("S-48-limits"),
          "S-48-offline": d48offline, "S-48-actions": lambda: d48("S-48-actions"),
          "S-49": lambda: d48("S-49", "private", banner=private_banner()), "S-49-memory": lambda: d48("S-49-memory", "private", banner=private_banner()),
          "S-49-solo": d49solo, "S-10-solo": d10solo,
          "S-50": lambda: d50("S-50"), "S-50-empty": lambda: d50("S-50-empty"), "S-50-unavailable": lambda: d50("S-50-unavailable"),
          "S-50-next": lambda: d50("S-50-next")}


def desktop(key):
    html = CUSTOM[key]() if key in CUSTOM else generic(key)
    return relink(html)
