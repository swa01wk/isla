"""Shared helpers for the Isla screens canvas generator (Stage 2c).

Values come from docs/design/tokens.md. Screen facts (steps, stories, R-xx,
states) are parsed from docs/product/UI_DESIGN.md so notes never drift.
"""
import html
import json
import re
import os
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(os.environ.get("CANVAS_OUT", "/tmp/isla-canvas-v1"))

# ---- tokens (docs/design/tokens.md) ----
T = dict(
    ink="#17211E", muted="#3F4B47", subtle="#5C6964", surface="#FFFFFF", sunken="#F3F5F4",
    canvas="#EEF1EF", border="#D5DCD9", border_strong="#7D8A85", primary="#0E6B5A",
    primary_hover="#0A5547", primary_soft="#E2F1EC", agreed="#0B5A4B", agreed_bg="#E2F1EC",
    proposed="#7A4100", proposed_bg="#FFF1D6", proposed_border="#B86E00", private="#3B31B8",
    private_bg="#EEEFFF", danger="#B42318", danger_text="#A3201A", danger_bg="#FCEBE9",
    info="#1A56A8", info_bg="#E7F0FC", focus="#1A56A8",
)
HEAD_FONT = "'Plus Jakarta Sans', system-ui, sans-serif"
BODY_FONT = "Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
MONO_FONT = "'JetBrains Mono', ui-monospace, monospace"
E1 = "0 1px 2px rgba(23,33,30,.08), 0 1px 1px rgba(23,33,30,.04)"
E2 = "0 4px 12px rgba(23,33,30,.10)"
E3 = "0 -4px 24px rgba(23,33,30,.14)"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;'
         'family=Plus+Jakarta+Sans:wght@600;700&amp;family=JetBrains+Mono&amp;display=swap" rel="stylesheet">')

HELMET_CSS = f"""body{{margin:0}}
*{{box-sizing:border-box}}
a{{color:{T['primary']}}}a:hover{{color:{T['primary_hover']}}}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{{outline:2px solid {T['focus']};outline-offset:2px}}
.tn{{font-variant-numeric:tabular-nums}}
@media (prefers-reduced-motion: reduce){{*{{transition:none!important;animation:none!important}} }}"""


CAP = {}


def esc(s):
    return html.escape(s, quote=True)


# ---- icons (Lucide-style strokes, aria-hidden) ----
_P = {
    "back": '<path d="M15 18l-6-6 6-6"/>',
    "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "pin": '<path d="M12 21s-7-6.1-7-11a7 7 0 0 1 14 0c0 4.9-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.5 3.4-5.5 6.5-5.5s5.7 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14.8c1.8.7 3 2.5 3.5 5.2"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "tilde": '<path d="M4 13c2-3 4-3 6-1.5s4 1.5 6-1.5 3-1 4 0"/>',
    "share": '<circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 10.8l7.6-4.4M8.2 13.2l7.6 4.4"/>',
    "ext": '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "chev": '<path d="M9 6l6 6-6 6"/>',
    "more": '<circle cx="5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="19" cy="12" r="1.3"/>',
    "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="3.5" cy="6" r="1"/><circle cx="3.5" cy="12" r="1"/><circle cx="3.5" cy="18" r="1"/>',
    "alert": '<path d="M12 3l9.5 17h-19L12 3z"/><path d="M12 10v4M12 17.5v.01"/>',
    "offline": '<path d="M2 8.5a15 15 0 0 1 20 0M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0M12 19v.01"/><path d="M3 3l18 18"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "up": '<path d="M6 15l6-6 6 6"/>',
    "down": '<path d="M6 9l6 6 6-6"/>',
    "copy": '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4l2-2z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "home": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "flag": '<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>',
    "route": '<circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="5" r="2.5"/><path d="M8.5 19H16a3.5 3.5 0 0 0 0-7H8a3.5 3.5 0 0 1 0-7h7.5"/>',
    "history": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 7v5l3 2"/>',
    "edit": '<path d="M4 20h4L19 9l-4-4L4 16v4z"/>',
    "spinner": '<path d="M12 3a9 9 0 1 0 9 9"/>',
    "dot": '<circle cx="12" cy="12" r="4"/>',
    "accessible": '<circle cx="12" cy="4.5" r="1.8"/><path d="M6 8.5h12M12 8.5v5l-3 7M12 13.5l3 7"/>',
    "coffee": '<path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V9z"/><path d="M17 10h1.5a2.5 2.5 0 0 1 0 5H17M8 3v3M12 3v3"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6l8-3z"/>',
    "inbox": '<path d="M3 13h5l1.5 3h5L16 13h5"/><path d="M5 5h14l2 8v6H3v-6l2-8z"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4V5z"/>',
    "send": '<path d="M4 12l16-8-6 16-3-6-7-2z"/>',
    "sparkle": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3z"/>',
    "brain": '<path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 3 3h1V4H9zM15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-3 3h-1V4h1z"/>',
    "trash": '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
    "pause": '<path d="M9 5v14M15 5v14"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "at": '<circle cx="12" cy="12" r="4"/><path d="M16 12v1.5a2.5 2.5 0 0 0 5 0V12a9 9 0 1 0-3.5 7.1"/>',
    "settings": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
}


def icon(name, size=20, color="currentColor", sw=1.75):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" '
            f'style="flex:none">{_P[name]}</svg>')


# ---- phone primitives ----
def h(text, level=1, size=22, mt=0):
    lh = {28: 34, 22: 28, 18: 24, 16: 24}[size]
    w = 700 if size >= 22 else 600
    return (f'<h{level} style="margin:{mt}px 0 0;font-family:{HEAD_FONT};font-size:{size}px;'
            f'line-height:{lh}px;font-weight:{w};color:{T["ink"]}">{text}</h{level}>')


def p(text, size=16, color=None, weight=400, mt=0, extra=""):
    lh = {18: 24, 16: 24, 15: 22, 14: 20, 13: 18, 12: 16}[size]
    c = color or T["ink"]
    return f'<p style="margin:{mt}px 0 0;font-size:{size}px;line-height:{lh}px;color:{c};font-weight:{weight};{extra}">{text}</p>'


def small(text, color=None, weight=400):
    return p(text, 14, color or T["muted"], weight)


def cap(text, color=None, weight=500):
    return p(text, 12, color or T["subtle"], weight)


def badge(text, kind="neutral", ic=None):
    fg, bg, bd = {
        "agreed": (T["agreed"], T["agreed_bg"], T["agreed_bg"]),
        "proposed": (T["proposed"], T["proposed_bg"], T["proposed_border"]),
        "private": (T["private"], T["private_bg"], T["private_bg"]),
        "danger": (T["danger_text"], T["danger_bg"], T["danger_bg"]),
        "info": (T["info"], T["info_bg"], T["info_bg"]),
        "neutral": (T["muted"], T["sunken"], T["border"]),
        "dark": ("#FFFFFF", T["ink"], T["ink"]),
    }[kind]
    style_b = "dashed" if kind == "proposed" else "solid"
    ic_html = icon(ic, 14, fg, 2) if ic else ""
    return (f'<span style="display:inline-flex;align-items:center;gap:4px;padding:2px 8px;border-radius:999px;'
            f'border:1px {style_b} {bd};background:{bg};color:{fg};font-size:12px;line-height:16px;font-weight:600;white-space:nowrap">'
            f'{ic_html}{text}</span>')


def btn(label, href=None, kind="primary", full=True, ic=None, big=True, aria=None):
    fg, bg, bd = {
        "primary": ("#FFFFFF", T["primary"], T["primary"]),
        "secondary": (T["primary"], T["surface"], T["border_strong"]),
        "ghost": (T["primary"], "transparent", "transparent"),
        "danger": (T["danger"], T["surface"], T["danger"]),
        "private": (T["private"], T["surface"], T["private"]),
    }[kind]
    hgt = 48 if big else 40
    width = "width:100%;" if full else ""
    ic_html = icon(ic, 18, fg) if ic else ""
    al = f' aria-label="{aria}"' if aria else ""
    style = (f'display:inline-flex;align-items:center;justify-content:center;gap:8px;{width}min-height:{hgt}px;'
             f'padding:0 16px;border-radius:10px;border:1px solid {bd};background:{bg};color:{fg};'
             f'font-family:{BODY_FONT};font-size:16px;font-weight:600;text-decoration:none;cursor:pointer')
    if href:
        return f'<a href="{href}"{al} style="{style}">{ic_html}{label}</a>'
    return f'<button type="button"{al} style="{style}">{ic_html}{label}</button>'


def link(label, href, size=16, ic=None):
    ic_html = icon(ic, 16, T["primary"]) if ic else ""
    return (f'<a href="{href}" style="display:inline-flex;align-items:center;gap:6px;color:{T["primary"]};'
            f'font-size:{size}px;line-height:24px;font-weight:600;text-decoration:underline;text-underline-offset:3px">{label}{ic_html}</a>')


def card(inner, pad=16, gap=12, bg=None, border=None, dashed=False, shadow=False, extra=""):
    b = border or T["border"]
    st = "dashed" if dashed else "solid"
    sh = f"box-shadow:{E1};" if shadow else ""
    return (f'<section style="background:{bg or T["surface"]};border:1px {st} {b};border-radius:16px;padding:{pad}px;'
            f'display:flex;flex-direction:column;gap:{gap}px;{sh}{extra}">{inner}</section>')


def row(*items, gap=8, align="center", justify="flex-start", wrap=False, extra=""):
    w = "flex-wrap:wrap;" if wrap else ""
    return (f'<div style="display:flex;align-items:{align};justify-content:{justify};gap:{gap}px;{w}{extra}">'
            + "".join(items) + "</div>")


def col(*items, gap=8, extra=""):
    return f'<div style="display:flex;flex-direction:column;gap:{gap}px;{extra}">' + "".join(items) + "</div>"


def divider():
    return f'<hr style="border:0;border-top:1px solid {T["border"]};margin:0;width:100%">'


def field(label, value="", placeholder="", helper="", fid="f", kind="text", error=None, prefix=None, readonly=False):
    bd = T["danger"] if error else T["border_strong"]
    pre = (f'<span style="font-size:16px;color:{T["muted"]};padding-left:12px">{prefix}</span>' if prefix else "")
    ro = " readonly" if readonly else ""
    bg = T["sunken"] if readonly else T["surface"]
    desc = f' aria-describedby="{fid}-h"' if (helper or error) else ""
    inp = (f'<input id="{fid}" type="{kind}" value="{esc(value)}" placeholder="{esc(placeholder)}"{ro}{desc} '
           f'style="flex:1;min-width:0;height:46px;border:0;background:transparent;padding:0 12px;font-family:{BODY_FONT};'
           f'font-size:16px;color:{T["ink"]}">')
    box = (f'<div style="display:flex;align-items:center;border:1px solid {bd};border-radius:10px;background:{bg}">{pre}{inp}</div>')
    help_html = ""
    if error:
        help_html = (f'<p id="{fid}-h" style="margin:0;display:flex;gap:6px;align-items:center;font-size:14px;line-height:20px;'
                     f'color:{T["danger"]};font-weight:500">{icon("alert", 16, T["danger"])}{error}</p>')
    elif helper:
        help_html = f'<p id="{fid}-h" style="margin:0;font-size:14px;line-height:20px;color:{T["subtle"]}">{helper}</p>'
    return (f'<div style="display:flex;flex-direction:column;gap:6px"><label for="{fid}" style="font-size:14px;line-height:20px;'
            f'font-weight:600;color:{T["ink"]}">{label}</label>{box}{help_html}</div>')


def textarea(label, value="", placeholder="", helper="", fid="t", rows=3):
    return (f'<div style="display:flex;flex-direction:column;gap:6px"><label for="{fid}" style="font-size:14px;font-weight:600;line-height:20px">{label}</label>'
            f'<textarea id="{fid}" rows="{rows}" placeholder="{esc(placeholder)}" style="border:1px solid {T["border_strong"]};border-radius:10px;'
            f'padding:10px 12px;font-family:{BODY_FONT};font-size:16px;line-height:24px;color:{T["ink"]};resize:vertical">{esc(value)}</textarea>'
            + (f'<p style="margin:0;font-size:14px;line-height:20px;color:{T["subtle"]}">{helper}</p>' if helper else "") + "</div>")


def radios(legend, options, name, checked=0, helper="", vertical=True):
    """options: list of (label, sublabel or '')"""
    items = []
    for i, (lab, sub) in enumerate(options):
        on = i == checked
        bd = T["primary"] if on else T["border_strong"]
        bg = T["primary_soft"] if on else T["surface"]
        ck = " checked" if on else ""
        subh = f'<span style="display:block;font-size:14px;line-height:20px;color:{T["muted"]};font-weight:400">{sub}</span>' if sub else ""
        items.append(
            f'<label style="display:flex;gap:12px;align-items:flex-start;min-height:48px;padding:12px;border:1px solid {bd};'
            f'border-radius:10px;background:{bg};cursor:pointer">'
            f'<input type="radio" name="{name}"{ck} style="width:20px;height:20px;margin:2px 0 0;accent-color:{T["primary"]};flex:none">'
            f'<span style="font-size:16px;line-height:24px;font-weight:600">{lab}{subh}</span></label>')
    d = "column" if vertical else "row"
    hp = f'<p style="margin:0;font-size:14px;line-height:20px;color:{T["subtle"]}">{helper}</p>' if helper else ""
    return (f'<fieldset style="border:0;padding:0;margin:0;display:flex;flex-direction:column;gap:8px">'
            f'<legend style="font-size:14px;font-weight:600;line-height:20px;padding:0;margin-bottom:8px">{legend}</legend>{hp}'
            f'<div style="display:flex;flex-direction:{d};gap:8px">{"".join(items)}</div></fieldset>')


def checkbox(label, checked=False, sub=""):
    ck = " checked" if checked else ""
    subh = f'<span style="display:block;font-size:14px;line-height:20px;color:{T["muted"]};font-weight:400">{sub}</span>' if sub else ""
    return (f'<label style="display:flex;gap:12px;align-items:flex-start;min-height:44px;padding:4px 0;cursor:pointer">'
            f'<input type="checkbox"{ck} style="width:20px;height:20px;margin:2px 0 0;accent-color:{T["primary"]};flex:none">'
            f'<span style="font-size:16px;line-height:24px">{label}{subh}</span></label>')


def notice(text, kind="info", ic=None, title=None, action=""):
    fg, bg = {"info": (T["info"], T["info_bg"]), "danger": (T["danger_text"], T["danger_bg"]),
              "proposed": (T["proposed"], T["proposed_bg"]), "private": (T["private"], T["private_bg"]),
              "agreed": (T["agreed"], T["agreed_bg"]), "neutral": (T["muted"], T["sunken"]),
              "dark": ("#FFFFFF", T["ink"])}[kind]
    ic_html = icon(ic, 20, fg) if ic else ""
    t = f'<strong style="display:block;font-size:16px;line-height:24px">{title}</strong>' if title else ""
    return (f'<div role="status" style="display:flex;gap:10px;align-items:flex-start;padding:12px;border-radius:10px;background:{bg};color:{fg}">'
            f'{ic_html}<div style="font-size:14px;line-height:20px;flex:1">{t}{text}{action}</div></div>')


def private_panel(inner, title="Only you see this"):
    return (f'<section aria-label="{title}" style="border:1px solid {T["private"]};border-radius:16px;background:{T["private_bg"]};padding:16px;'
            f'display:flex;flex-direction:column;gap:12px;color:{T["ink"]}">'
            f'<p style="margin:0;display:flex;gap:6px;align-items:center;font-size:14px;line-height:20px;font-weight:600;color:{T["private"]}">'
            f'{icon("lock", 16, T["private"])}{title}</p>{inner}</section>')


def fit(kind):
    return {"fits": badge("fits your limit", "agreed", "check"),
            "may": badge("may exceed your limit", "proposed", "tilde"),
            "over": badge("over your limit", "danger", "x")}[kind]


def stepnum(n, kind="neutral"):
    fg, bg = {"neutral": ("#FFFFFF", T["ink"]), "proposed": (T["proposed"], T["proposed_bg"]),
              "muted": (T["muted"], T["sunken"])}[kind]
    bd = f"border:1px dashed {T['proposed_border']};" if kind == "proposed" else ""
    return (f'<span aria-hidden="true" class="tn" style="flex:none;width:28px;height:28px;border-radius:999px;background:{bg};{bd}color:{fg};'
            f'display:inline-flex;align-items:center;justify-content:center;font-size:14px;font-weight:700">{n}</span>')


def stop(n, name, time, meta, cost=None, ext=True, extra="", kind="neutral", tag=""):
    """One stop in an ordered text route."""
    c = f'<span class="tn" style="font-size:14px;line-height:20px;color:{T["muted"]}">{cost}</span>' if cost else ""
    e = (f'<a href="https://www.openstreetmap.org/" aria-label="Open {esc(strip_tags(name))} in maps" '
         f'style="display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:10px;color:{T["primary"]}">'
         f'{icon("ext", 18, T["primary"])}</a>') if ext else ""
    bd = f"border:1px dashed {T['proposed_border']};background:{T['proposed_bg']};" if kind == "proposed" else ""
    return (f'<li style="list-style:none;display:flex;gap:12px;align-items:flex-start;padding:12px;border-radius:10px;{bd}">'
            f'{stepnum(n, kind)}<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:2px">'
            f'<div style="display:flex;gap:8px;align-items:baseline;flex-wrap:wrap"><span class="tn" style="font-size:14px;font-weight:600;color:{T["muted"]}">{time}</span>{tag}</div>'
            f'<span style="font-size:16px;line-height:24px;font-weight:600">{name}</span>'
            f'<span style="font-size:14px;line-height:20px;color:{T["muted"]}">{meta}</span>{c}{extra}</div>{e}</li>')


def leg(text):
    return (f'<li aria-label="Travel: {esc(strip_tags(text))}" style="list-style:none;display:flex;gap:12px;align-items:center;padding:0 12px 0 25px;'
            f'font-size:14px;line-height:20px;color:{T["muted"]}"><span aria-hidden="true" style="width:2px;height:24px;background:{T["border_strong"]}"></span>'
            f'<span class="tn">{text}</span></li>')


def route(*items, label="Route, in order"):
    return (f'<ol aria-label="{label}" style="margin:0;padding:0;display:flex;flex-direction:column;gap:4px">' + "".join(items) + "</ol>")


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def tabs2(active="route"):
    """Text route first, map as a tab (ADR-026, ADR-035)."""
    def t(lbl, ic, on):
        bd = T["primary"] if on else "transparent"
        c = T["primary"] if on else T["muted"]
        sel = "true" if on else "false"
        return (f'<button type="button" role="tab" aria-selected="{sel}" style="flex:1;display:flex;gap:6px;align-items:center;justify-content:center;'
                f'min-height:44px;border:0;border-bottom:2px solid {bd};background:transparent;color:{c};font-size:14px;font-weight:600;font-family:{BODY_FONT}">'
                f'{icon(ic, 18, c)}{lbl}</button>')
    return (f'<div role="tablist" aria-label="Route view" style="display:flex;border-bottom:1px solid {T["border"]}">'
            + t("Text route", "list", active == "route") + t("Map", "map", active == "map") + "</div>")


def topbar(title, back=None, right="", sub=None):
    CAP["top"] = dict(title=title, back=back, sub=sub)
    b = (f'<a href="{back}" aria-label="Back" style="display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;'
         f'border-radius:10px;color:{T["ink"]}">{icon("back", 22)}</a>') if back else '<span style="width:8px"></span>'
    s = f'<span style="display:block;font-size:12px;line-height:16px;color:{T["subtle"]};font-weight:500">{sub}</span>' if sub else ""
    return (f'<header style="position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:4px;min-height:56px;padding:4px 8px;'
            f'background:{T["surface"]};border-bottom:1px solid {T["border"]}">{b}'
            f'<div style="flex:1;min-width:0"><span style="display:block;font-family:{HEAD_FONT};font-size:17px;line-height:22px;font-weight:700;'
            f'white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{title}</span>{s}</div>{right}</header>')


def iconbtn(ic, label, href=None):
    st = (f'display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:10px;'
          f'border:0;background:transparent;color:{T["ink"]}')
    if href:
        return f'<a href="{href}" aria-label="{label}" style="{st}">{icon(ic, 22)}</a>'
    return f'<button type="button" aria-label="{label}" style="{st}">{icon(ic, 22)}</button>'


WS = "S-10-plan.dc.html"


def tabbar(active="plan", unread=3, mention=True):
    """Workspace tabs as the PRD lists them (CR-01): Plan, Map, Chat, Group, More."""
    CAP["tab"] = active
    items = [("plan", "Plan", "list", WS), ("map", "Map", "map", "S-10-map.dc.html"), ("chat", "Chat", "chat", "S-48-group-chat.dc.html"),
             ("group", "Group", "users", "S-18-group.dc.html"), ("more", "More", "more", "S-19-history.dc.html")]
    out = []
    for k, lbl, ic, href in items:
        on = k == active
        c = T["primary"] if on else T["muted"]
        cur = ' aria-current="page"' if on else ""
        bdg, al = "", ""
        if k == "chat" and not on and (unread or mention):
            n = f'<span class="tn" style="min-width:18px;height:18px;padding:0 5px;border-radius:999px;background:{T["primary"]};color:#fff;font-size:11px;line-height:18px;font-weight:700;text-align:center">{unread}</span>' if unread else ""
            d = f'<span style="width:18px;height:18px;border-radius:999px;background:{T["private"]};color:#fff;font-size:11px;line-height:18px;font-weight:700;text-align:center">@</span>' if mention else ""
            bdg = f'<span aria-hidden="true" style="position:absolute;top:4px;left:calc(50% + 6px);display:flex;gap:2px">{n}{d}</span>'
            al = f' aria-label="Chat, {unread} unread' + (', you were mentioned' if mention else '') + '"'
        out.append(f'<a href="{href}"{cur}{al} style="position:relative;flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;'
                   f'min-height:56px;color:{c};text-decoration:none;font-size:12px;font-weight:600">{icon(ic, 24, c)}{lbl}{bdg}</a>')
    return (f'<nav aria-label="Plan sections" style="margin-top:auto;position:sticky;bottom:0;display:flex;background:{T["surface"]};'
            f'border-top:1px solid {T["border"]}">' + "".join(out) + "</nav>")


def actionbar(*buttons, note=""):
    CAP["actions"], CAP["note"] = list(buttons), note
    n = f'<p style="margin:0;font-size:12px;line-height:16px;color:{T["subtle"]};text-align:center">{note}</p>' if note else ""
    return (f'<div style="position:sticky;bottom:0;margin-top:auto;padding:12px 16px 16px;background:{T["surface"]};'
            f'box-shadow:{E2};display:flex;flex-direction:column;gap:8px">{n}' + "".join(buttons) + "</div>")


def phone(title, body, top="", bottom="", h=760, bg=None):
    """A 360 px phone screen of the web app. No fake status bar. Fills its frame (100vh)."""
    CAP["body"] = body
    return (f'<div style="width:360px;min-height:100vh;background:{bg or T["sunken"]};font-family:{BODY_FONT};color:{T["ink"]};'
            f'display:flex;flex-direction:column;font-size:16px;line-height:24px">{top}'
            f'<main style="padding:16px;display:flex;flex-direction:column;gap:16px">{body}</main>{bottom}</div>')


# ---- run panel (AG-UI states, UI_DESIGN.md) ----
def run_panel(title, steps, status="running", footer="", cancel=True):
    """steps: list of (label, state) with state in done|now|todo, optional result."""
    lis = []
    for st in steps:
        label, state = st[0], st[1]
        res = st[2] if len(st) > 2 else ""
        if state == "done":
            mark = icon("check", 18, T["agreed"], 2.25)
            sr = "done"
        elif state == "now":
            mark = icon("spinner", 18, T["info"], 2.25)
            sr = "in progress"
        else:
            mark = f'<span aria-hidden="true" style="width:18px;height:18px;border-radius:999px;border:2px solid {T["border_strong"]};flex:none"></span>'
            sr = "not started"
        r = f'<span class="tn" style="display:block;font-size:12px;line-height:16px;color:{T["muted"]}">{res}</span>' if res else ""
        w = 600 if state == "now" else 400
        lis.append(f'<li style="list-style:none;display:flex;gap:10px;align-items:flex-start">{mark}'
                   f'<span style="font-size:14px;line-height:20px;font-weight:{w}">{label}<span style="position:absolute;left:-9999px"> ({sr})</span>{r}</span></li>')
    c = btn("Cancel", None, "ghost", False, big=False) if cancel else ""
    return (f'<section aria-label="Companion run" aria-live="polite" style="border:1px solid {T["info"]};border-radius:16px;background:{T["info_bg"]};'
            f'padding:16px;display:flex;flex-direction:column;gap:12px">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;gap:8px">'
            f'<p style="margin:0;font-size:14px;line-height:20px;font-weight:600;color:{T["info"]}">{title}</p>{badge(status, "info")}</div>'
            f'<ol style="margin:0;padding:0;display:flex;flex-direction:column;gap:10px">{"".join(lis)}</ol>{footer}'
            f'<div style="display:flex;justify-content:flex-end">{c}</div></section>')


def skeleton(hgt=16, w="100%"):
    return f'<div aria-hidden="true" style="height:{hgt}px;width:{w};border-radius:6px;background:{T["border"]}"></div>'


# ---- artboard file ----
def artboard(title, root_html, w, hgt, lang="en"):
    props = json.dumps({"$preview": {"width": w, "height": hgt}})
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{esc(title)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
{HELMET_CSS}
</style>
</helmet>
{root_html}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
"""


# ---- UI_DESIGN.md parsing ----
def _rows(section_text, first=r"S-\d\d"):
    out = []
    for line in section_text.splitlines():
        if re.match(r"^\| " + first + r" \|", line):
            cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
            out.append(cells)
    return out


def parse_ui():
    t = (REPO / "docs/product/UI_DESIGN.md").read_text(encoding="utf-8")
    sec = lambda a, b: t.split(a, 1)[1].split(b, 1)[0]
    inv = {r[0]: dict(name=r[1], route=r[3], who=r[5], stories=r[6]) for r in _rows(sec("### Screen inventory", "### What each"))}
    purpose = {r[0]: dict(problem=r[1], contents=r[2], r=r[3], gate=r[4], kpi=r[5])
               for r in _rows(sec("### What each screen is for", "**Requirements that have no screen**"))}
    states = {r[0]: dict(empty=r[1], loading=r[2], error=r[3], offline=r[4], agent=r[5])
              for r in _rows(sec("### State matrix by screen", "## Accessibility"))}
    steps = []
    for line in sec("### Journey steps → screens", "## Screens").splitlines():
        m = re.match(r"^\| (J-\d\d\.[b\d]+) \| (.+?) \| (.+?) \| (.+?) \|$", line)
        if m:
            steps.append(dict(id=m.group(1), text=m.group(2), screens=re.findall(r"S-\d\d", m.group(3)), agent=m.group(4)))
    journeys = []
    for line in sec("## Journeys and stories in scope", "### Journey steps").splitlines():
        if line.startswith("| J-"):
            c = [x.strip() for x in line.strip().strip("|").split(" | ")]
            journeys.append(dict(id=c[0], release=c[1], stories=c[2], personas=c[3], screens=c[4], out=c[5]))
    return inv, purpose, states, steps, journeys


def md_plain(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return s.replace("**", "").replace("`", "")


def md_html(s):
    s = esc(md_plain(s))
    return s


# ---- map tab (ADR-026 Leaflet, ADR-035 self-hosted OSM basemap) ----
def map_panel(w=328, h=300, stops=(("1", 60, 70), ("2", 150, 120), ("3", 205, 175), ("4", 270, 235)), label=""):
    """Illustrative basemap with the route line and numbered markers matching the text route."""
    sx, sy = w / 328.0, h / 300.0
    pts = [(n, x * sx, y * sy) for n, x, y in stops]
    line = " ".join(f"{x:.0f},{y:.0f}" for _, x, y in pts)
    roads = "".join(f'<path d="{d}" stroke="#FFFFFF" stroke-width="{sw}" fill="none"/>' for d, sw in [
        (f"M0 {95*sy:.0f} L{w} {60*sy:.0f}", 10), (f"M{40*sx:.0f} 0 L{120*sx:.0f} {h}", 8), (f"M0 {210*sy:.0f} L{w} {190*sy:.0f}", 8),
        (f"M{230*sx:.0f} 0 L{300*sx:.0f} {h}", 6), (f"M0 {150*sy:.0f} L{w} {140*sy:.0f}", 4)])
    park = f'<rect x="{130*sx:.0f}" y="{100*sy:.0f}" width="{60*sx:.0f}" height="{40*sy:.0f}" rx="6" fill="#CFE6D6"/>'
    marks = "".join(
        f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{T["ink"]}" stroke="#FFFFFF" stroke-width="2"/>'
        f'<text x="{x:.0f}" y="{y + 4.5:.0f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" font-weight="700" fill="#FFFFFF">{n}</text>'
        for n, x, y in pts)
    summary = label or "Map of the 4 stops in route order: 1 Hoysala Tiffin Room, 2 Defence Colony Park, 3 the coffee stop, 4 Paper Kite Books."
    return (f'<figure style="margin:0;display:flex;flex-direction:column;gap:6px">'
            f'<a href="#after-map" style="font-size:14px;color:{T["primary"]}">Skip the map</a>'
            f'<svg role="img" aria-label="{esc(summary)}" width="100%" viewBox="0 0 {w} {h}" style="display:block;border-radius:12px;background:#E9ECE6;border:1px solid {T["border"]}">'
            f'{roads}{park}<polyline points="{line}" fill="none" stroke="{T["primary"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>{marks}</svg>'
            f'<figcaption style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:12px;line-height:16px;color:{T["muted"]}">'
            f'<span>{esc(summary)}</span><span>© OpenStreetMap contributors · Protomaps</span></figcaption><span id="after-map"></span></figure>')
