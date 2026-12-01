"""Chat primitives for CR-01 screens (S-48 group chat, S-49 private Companion chat, S-50 plan an outing).

Rules from UI_DESIGN.md: the message list is a `log` region; Companion replies are marked "Isla", appear whole
(never streamed), and carry no actions of their own: anything actionable is a typed card with its own action (R-44).
Memory chips are text ("Used: Sunday mornings"), never icons alone.
"""
from data import *

AV = {"Rohan": "#E2F1EC", "Meera": "#EEEFFF", "Kabir": "#FFF1D6", "Divya": "#E7F0FC", "Arjun": "#D5DCD9"}


def avatar(name, size=32):
    if name == "Isla":
        return (f'<span aria-hidden="true" style="flex:none;width:{size}px;height:{size}px;border-radius:999px;background:{T["info"]};color:#fff;'
                f'display:inline-flex;align-items:center;justify-content:center">{icon("sparkle", size // 2, "#FFFFFF")}</span>')
    return (f'<span aria-hidden="true" style="flex:none;width:{size}px;height:{size}px;border-radius:999px;background:{AV.get(name, T["sunken"])};color:{T["ink"]};'
            f'display:inline-flex;align-items:center;justify-content:center;font-size:14px;font-weight:700">{name[0]}</span>')


def mem_chips(*names, private=False):
    """Memory chips naming the entries a reply or option relied on (R-154). Group entries only in group contexts."""
    fg, bg = (T["private"], T["private_bg"]) if private else (T["muted"], T["sunken"])
    return ('<span style="display:flex;gap:6px;flex-wrap:wrap">' + "".join(
        f'<span style="display:inline-flex;align-items:center;gap:4px;padding:2px 8px;border-radius:999px;border:1px solid {T["border"]};background:{bg};'
        f'color:{fg};font-size:12px;line-height:16px;font-weight:600">{icon("brain", 12, fg, 2)}Used: {n}</span>' for n in names) + "</span>")


def msg(author, time, text, own=False, edited=False, state=None, mention_me=False, extra=""):
    """One message. state: deleted | removed | hidden | sending | failed."""
    if state == "deleted":
        body = f'<em style="color:{T["subtle"]}">Message deleted</em>'
    elif state == "removed":
        body = f'<em style="color:{T["subtle"]}">Message removed</em>'
    elif state == "hidden":
        body = f'<span style="display:inline-flex;gap:6px;align-items:center;color:{T["subtle"]};font-style:italic">{icon("shield", 14, T["subtle"])}Hidden while we check a report</span>'
    else:
        body = text
    ed = f' · <span style="color:{T["subtle"]}">edited</span>' if edited else ""
    st = ""
    if state == "sending":
        st = f'<span style="font-size:12px;line-height:16px;color:{T["subtle"]}">Sending…</span>'
    elif state == "failed":
        st = (f'<span style="display:inline-flex;gap:6px;align-items:center;font-size:12px;line-height:16px;color:{T["danger"]};font-weight:600">'
              f'{icon("alert", 14, T["danger"])}Not sent · <button type="button" style="all:unset;cursor:pointer;text-decoration:underline;color:{T["danger"]}">Retry</button></span>')
    bg = T["primary_soft"] if own else T["surface"]
    bd = T["private"] if mention_me else (T["primary_soft"] if own else T["border"])
    who = "" if own else f'<span style="font-size:13px;line-height:18px;font-weight:700">{author}</span> '
    head = f'<p style="margin:0;font-size:12px;line-height:16px;color:{T["subtle"]}">{who}<span class="tn">{time}</span>{ed}</p>'
    bubble = (f'<div style="max-width:264px;padding:8px 12px;border-radius:14px;border:1px solid {bd};background:{bg};font-size:15px;line-height:22px;'
              f'overflow-wrap:anywhere">{body}</div>')
    acts = (f'<button type="button" aria-label="Message actions" style="flex:none;align-self:center;width:32px;height:32px;border:0;background:transparent;'
            f'color:{T["subtle"]};border-radius:8px;display:inline-flex;align-items:center;justify-content:center">{icon("more", 18, T["subtle"])}</button>')
    if state in ("deleted", "removed", "hidden"):
        acts = ""
    if own:
        return (f'<li style="list-style:none;display:flex;flex-direction:column;align-items:flex-end;gap:2px">{head}'
                f'<div style="display:flex;gap:4px;align-items:flex-start;flex-direction:row-reverse">{bubble}{acts}</div>{st}{extra}</li>')
    return (f'<li style="list-style:none;display:flex;gap:8px;align-items:flex-start">{avatar(author)}'
            f'<div style="display:flex;flex-direction:column;gap:2px;min-width:0">{head}<div style="display:flex;gap:4px;align-items:flex-start">{bubble}{acts}</div>{st}{extra}</div></li>')


def isla(time, text, cards="", chips="", private=False):
    """A Companion reply. Text is information only; cards carry the actions."""
    head = (f'<p style="margin:0;display:flex;gap:6px;align-items:center;font-size:12px;line-height:16px;color:{T["subtle"]}">'
            f'<span style="font-size:13px;line-height:18px;font-weight:700;color:{T["info"]}">Isla</span>{badge("Companion", "info")}<span class="tn">{time}</span></p>')
    bubble = (f'<div style="max-width:280px;padding:8px 12px;border-radius:14px;border:1px solid {T["info_bg"]};background:{T["info_bg"]};font-size:15px;line-height:22px">{text}</div>')
    return (f'<li style="list-style:none;display:flex;gap:8px;align-items:flex-start">{avatar("Isla")}'
            f'<div style="display:flex;flex-direction:column;gap:6px;min-width:0;flex:1">{head}{bubble}{cards}{chips}</div></li>')


def isla_working(text="Isla is looking at the plan…"):
    """Compact inline run panel: one line with the current step, then the accepted reply (UI_DESIGN.md, Agent-run states)."""
    return (f'<li style="list-style:none;display:flex;gap:8px;align-items:center" aria-live="polite">{avatar("Isla")}'
            f'<span style="display:inline-flex;gap:8px;align-items:center;padding:8px 12px;border-radius:14px;border:1px dashed {T["info"]};background:{T["surface"]};'
            f'font-size:14px;line-height:20px;color:{T["info"]};font-weight:600">{icon("spinner", 16, T["info"], 2.25)}{text}</span></li>')


def sysmsg(text, ic="route", href=None):
    t = f'<a href="{href}" style="color:{T["primary"]};font-weight:600">{text}</a>' if href else text
    return (f'<li style="list-style:none;display:flex;justify-content:center"><span style="display:inline-flex;gap:6px;align-items:center;max-width:300px;'
            f'padding:4px 10px;border-radius:999px;background:{T["sunken"]};border:1px solid {T["border"]};font-size:12px;line-height:16px;color:{T["muted"]};text-align:center">'
            f'{icon(ic, 14, T["muted"])}<span>{t}</span></span></li>')


def divider_label(text, kind="neutral"):
    c = T["primary"] if kind == "unread" else T["subtle"]
    ln = f'<span aria-hidden="true" style="flex:1;height:1px;background:{c if kind == "unread" else T["border"]}"></span>'
    return (f'<li style="list-style:none;display:flex;gap:8px;align-items:center;font-size:12px;line-height:16px;font-weight:700;color:{c}">'
            f'{ln}<span>{text}</span>{ln}</li>')


def plan_card(kind_badge, title, meta, href, action="Open"):
    return (f'<article style="max-width:280px;border:1px solid {T["border"]};border-radius:12px;background:{T["surface"]};padding:10px 12px;display:flex;flex-direction:column;gap:6px">'
            + row(kind_badge, cap(meta), wrap=True) + f'<p style="margin:0;font-size:15px;line-height:22px;font-weight:600">{title}</p>'
            + link(action, href, 14, "chev") + "</article>")


def proposal_card(href, sub="2 options for stop 3 · 2 of 5 answered"):
    return (f'<article aria-label="Proposal card" style="max-width:280px;border:1px dashed {T["proposed_border"]};border-radius:12px;background:{T["surface"]};padding:10px 12px;display:flex;flex-direction:column;gap:6px">'
            + row(badge("Proposed", "proposed"), cap(sub), wrap=True)
            + f'<p style="margin:0;font-size:15px;line-height:22px;font-weight:600">A change to Roastery Lane</p>'
            + small("A: swap to Kaapi Katte · B: one pour-over instead of the flight")
            + btn("Compare the options", href, "primary", True, None, False)
            + cap("Agreeing still needs the organizer and one other yes.") + "</article>")


def log(items, label="Group chat messages"):
    return (f'<section role="log" aria-label="{label}" style="display:flex;flex-direction:column">'
            f'<ol style="margin:0;padding:0;display:flex;flex-direction:column;gap:14px">' + "".join(items) + "</ol></section>")


def composer(placeholder="Message the group", fid="msg", hint="Type @Isla to ask the Companion", disabled_reason=None, value=""):
    if disabled_reason:
        return (f'<div style="padding:10px 16px 12px;background:{T["surface"]};border-top:1px solid {T["border"]}">'
                f'<p role="status" style="margin:0;display:flex;gap:8px;align-items:center;font-size:14px;line-height:20px;color:{T["muted"]}">{icon("lock", 16, T["muted"])}{disabled_reason}</p></div>')
    desc = f' aria-describedby="{fid}-h"' if hint else ""
    h_ = f'<p id="{fid}-h" style="margin:0;font-size:12px;line-height:16px;color:{T["subtle"]}">{hint} · Enter sends, Shift+Enter for a new line</p>' if hint else ""
    return (f'<div style="padding:8px 12px 10px;background:{T["surface"]};border-top:1px solid {T["border"]};display:flex;flex-direction:column;gap:4px">'
            f'<div style="display:flex;gap:8px;align-items:flex-end"><label for="{fid}" style="position:absolute;left:-9999px">{placeholder}</label>'
            f'<textarea id="{fid}" rows="1" placeholder="{esc(placeholder)}"{desc} style="flex:1;min-height:44px;border:1px solid {T["border_strong"]};border-radius:10px;'
            f'padding:10px 12px;font-family:{BODY_FONT};font-size:16px;line-height:22px;color:{T["ink"]};resize:none">{esc(value)}</textarea>'
            f'<button type="button" aria-label="Send" style="flex:none;width:44px;height:44px;border-radius:10px;border:0;background:{T["primary"]};color:#fff;'
            f'display:inline-flex;align-items:center;justify-content:center">{icon("send", 20, "#FFFFFF")}</button></div>{h_}</div>')


def only_you_banner(text="Only you see this"):
    return (f'<div role="note" style="position:sticky;top:56px;z-index:2;display:flex;gap:8px;align-items:center;padding:8px 16px;background:{T["private_bg"]};border-bottom:1px solid {T["private"]};'
            f'color:{T["private"]};font-size:14px;line-height:20px;font-weight:600">{icon("lock", 16, T["private"])}{text}</div>')


def chat_top(sub=None):
    return topbar(PLAN_TITLE, back=None, sub=sub or "Group chat · 5 people", right=iconbtn("users", "People in this plan", F("S-18")))


# ---------- the group conversation (viewer: Meera) ----------
def group_thread(unread=True, tail=None):
    items = [
        divider_label("Yesterday"),
        sysmsg(f"Rohan started this plan from {GUIDE_TITLE}", "route", F("S-10")),
        msg("Rohan", "9:42 pm", "Sunday 7th, 8:30 at Hoysala? The plan's above, tap I'd go if… on anything that doesn't work."),
        sysmsg("Meera, Kabir and Divya joined", "users"),
        msg("Meera", "9:51 pm", "In! Love that bookshop", own=True),
        msg("Divya", "9:55 pm", "", state="deleted"),
        divider_label("Today"),
        sysmsg("New options for stop 3, Roastery Lane", "sparkle", F("S-16")),
    ]
    if unread:
        items.append(divider_label("4 new messages", "unread"))
    items += [
        msg("Kabir", "10:01 am", '<a href="#" style="color:{0};font-weight:600;text-decoration:none">@Isla</a> can we do something cheaper than Roastery Lane?'.format(T["info"])),
        isla("10:01 am", "There's a proposal for stop 3 with two smaller changes. Both keep the rest of the plan as it is. I never share anyone's private limits.",
             proposal_card(F("S-16")), mem_chips("Sunday mornings", "Walking between stops")),
        msg("Rohan", "10:04 am", '<a href="#" style="color:{0};font-weight:600;text-decoration:none">@Meera</a> can you check if Paper Kite is open on Sundays?'.format(T["private"]), mention_me=True),
        msg("Arjun", "10:06 am", "Option A works for me", edited=True),
    ]
    if tail:
        items += tail
    return items
