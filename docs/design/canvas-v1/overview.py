"""Map page and 'What it solves' page (fluid PAGE artboards, 1440 wide)."""
import re
from lib import *

inv, purpose, states, steps, journeys = parse_ui()
FILE = {}
for line in (REPO / "docs/product/UI_DESIGN.md").read_text().split("### Screen inventory", 1)[1].split("### What each", 1)[0].splitlines():
    m = re.match(r"^\| (S-\d\d) \| .+? \| `(S-\d\d-[a-z0-9-]+)\.html`", line)
    if m:
        FILE[m.group(1)] = m.group(2) + ".dc.html"

REQ = (REPO / "docs/product/REQUIREMENTS.md").read_text()
STORY = {}
for line in REQ.splitlines():
    m = re.match(r"^\| (US-\d\d) \| (P-\d\d) \| (.+?) \|", line)
    if m:
        STORY[m.group(1)] = md_plain(m.group(3))
VROWS = [[c.strip() for c in l.strip().strip("|").split(" | ")] for l in REQ.splitlines() if re.match(r"^\| V-0\d \|", l)]
DROWS = [[c.strip() for c in l.strip().strip("|").split(" | ")] for l in REQ.splitlines() if re.match(r"^\| D-0\d \|", l)]

JNAME = {j["id"].split(" ")[0]: j["id"] for j in journeys}


def chip(sid):
    return (f'<a href="{FILE[sid]}" style="display:inline-flex;align-items:center;padding:2px 8px;border-radius:6px;border:1px solid {T["border_strong"]};'
            f'background:{T["surface"]};color:{T["primary"]};font-size:13px;line-height:20px;font-weight:600;text-decoration:none;white-space:nowrap">{sid}</a>')


def chips(text):
    return " ".join(chip(s) for s in expand_ids(text))


def expand_ids(text):
    ids = []
    for a, b in re.findall(r"S-(\d\d)(?:–S-(\d\d))?", text):
        if b:
            ids += [f"S-{i:02d}" for i in range(int(a), int(b) + 1)]
        else:
            ids.append(f"S-{a}")
    return ids


def page_shell(title, sub, body):
    return (f'<div style="min-height:100vh;background:{T["canvas"]};font-family:{BODY_FONT};color:{T["ink"]};padding:40px 24px">'
            f'<div style="max-width:1360px;margin:0 auto;display:flex;flex-direction:column;gap:32px">'
            f'<header style="display:flex;flex-direction:column;gap:8px">'
            f'<p style="margin:0;font-size:13px;letter-spacing:.06em;text-transform:uppercase;font-weight:600;color:{T["subtle"]}">Isla · screens v1 · Stage 2c · Client review</p>'
            f'<h1 style="margin:0;font-family:{HEAD_FONT};font-size:40px;line-height:48px;font-weight:700">{title}</h1>'
            f'<p style="margin:0;font-size:17px;line-height:26px;color:{T["muted"]};max-width:900px">{sub}</p></header>{body}</div></div>')


TH = f'style="text-align:left;font-size:12px;line-height:16px;letter-spacing:.04em;text-transform:uppercase;color:{T["subtle"]};font-weight:600;padding:8px 10px;border-bottom:1px solid {T["border_strong"]}"'
TD = f'style="vertical-align:top;padding:8px 10px;border-bottom:1px solid {T["border"]};font-size:14px;line-height:20px"'


def journey_card(j):
    jid = j["id"].split(" ")[0]
    rows = [s for s in steps if s["id"].startswith(jid + ".")]
    stories = re.findall(r"US-\d\d", j["stories"])
    if "–" in j["stories"]:
        a, b = re.findall(r"US-(\d\d)", j["stories"])[:2]
        stories = [f"US-{i:02d}" for i in range(int(a), int(b) + 1)]
    st_html = "".join(f'<li style="margin:0 0 4px"><strong>{s}</strong> {esc(STORY.get(s, ""))}</li>' for s in stories)
    trs = "".join(
        f'<tr><td {TD}><span class="tn" style="font-weight:600;white-space:nowrap">{s["id"]}</span></td>'
        f'<td {TD}>{esc(md_plain(s["text"]))}</td><td {TD}>{" ".join(chip(x) for x in s["screens"])}</td>'
        f'<td {TD}>{"" if s["agent"] == "—" else badge(s["agent"], "info")}</td></tr>' for s in rows)
    oos = esc(md_plain(j["out"]))
    return (f'<section style="background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;padding:24px;display:flex;flex-direction:column;gap:16px">'
            f'<div style="display:flex;justify-content:space-between;gap:16px;align-items:baseline;flex-wrap:wrap">'
            f'<h2 style="margin:0;font-family:{HEAD_FONT};font-size:22px;line-height:28px">{esc(j["id"])}</h2>'
            f'<span style="font-size:13px;color:{T["muted"]}">{esc(j["release"])} · personas {esc(j["personas"])}</span></div>'
            f'<div><p style="margin:0 0 6px;font-size:12px;letter-spacing:.04em;text-transform:uppercase;font-weight:600;color:{T["subtle"]}">Stories</p>'
            f'<ul style="margin:0;padding-left:18px;font-size:14px;line-height:20px">{st_html}</ul></div>'
            f'<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%"><thead><tr><th {TH}>Step</th><th {TH}>Journey step</th><th {TH}>Screens</th><th {TH}>Agent</th></tr></thead><tbody>{trs}</tbody></table></div>'
            f'<p style="margin:0;font-size:13px;line-height:20px;color:{T["muted"]}"><strong>All screens:</strong> {chips(j["screens"])}</p>'
            f'<p style="margin:0;font-size:13px;line-height:20px;color:{T["proposed"]};background:{T["proposed_bg"]};border:1px dashed {T["proposed_border"]};border-radius:8px;padding:8px 10px">'
            f'<strong>Out of scope here:</strong> {oos}</p></section>')


def map_page():
    part = [j for j in journeys if j["id"][:4] in ("J-01", "J-02", "J-03", "J-04", "J-05", "J-11")]
    staff = [j for j in journeys if j["id"][:4] in ("J-09", "J-10", "J-08")]
    staff.sort(key=lambda j: ["J-09", "J-10", "J-08"].index(j["id"][:4]))
    grid = lambda js: (f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,600px),1fr));gap:24px">'
                       + "".join(journey_card(j) for j in js) + "</div>")
    on_step = {x for s in steps for x in s["screens"]}
    off = [s for s in sorted(inv) if s not in on_step]
    off_html = "".join(f'<li>{chip(s)} {esc(inv[s]["name"])} — {esc(md_plain(purpose[s]["problem"]))}</li>' for s in off)
    legend = row(badge("Agreed", "agreed", "check"), badge("Proposed", "proposed"), badge("Only you see this", "private", "lock"),
                 badge("Companion run (AS-xx)", "info"), badge("Over your limit", "danger", "x"), gap=8, wrap=True)
    how = (f'<section style="background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;padding:20px 24px;display:grid;'
           f'grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px;font-size:14px;line-height:20px">'
           f'<div><strong style="display:block;margin-bottom:4px">How to review</strong>One page per journey (page menu, top left), screens in step order. Press Play on any screen to click through. Comment on a screen or a note.</div>'
           f'<div><strong style="display:block;margin-bottom:4px">Under every screen</strong>A note with its journey steps, stories, approval or gate, R-xx, the problem it solves, the moat it builds and the states still to come.</div>'
           f'<div><strong style="display:block;margin-bottom:4px">Fidelity</strong>Participant screens S-01–S-33 and S-48–S-52 (CR-01): full fidelity, 360 px phone and 1280 px desktop. Staff consoles S-34–S-47: wireframes, desktop. Data is synthetic (Indiranagar).</div>'
           f'<div><strong style="display:block;margin-bottom:6px">Labels</strong>{legend}</div></section>')
    oos = (f'<section style="background:{T["surface"]};border:1px dashed {T["proposed_border"]};border-radius:16px;padding:24px;display:flex;flex-direction:column;gap:12px">'
           f'<h2 style="margin:0;font-family:{HEAD_FONT};font-size:22px;line-height:28px">Out of scope: no screens</h2>'
           f'<ul style="margin:0;padding-left:18px;font-size:14px;line-height:22px">'
           f'<li><strong>X-01 Travel.</strong> J-06 (solo traveller) and J-07 (group trip), stories US-11–US-14, personas P-05, P-06, requirements R-123–R-136, KPI-13, KPI-14 and the Bali proof of concept. Deferred to a separate travel baseline (Q-01).</li>'
           f'<li><strong>X-02</strong> Follows, saved collections, feeds, personalised discovery. Narrowed by CR-01: a group\'s memory and its list of plans are in scope.</li>'
           f'<li><strong>X-03</strong> Booking, availability guarantees, payments, refunds. Screens never claim availability or take payment.</li>'
           f'<li><strong>X-09</strong> WhatsApp, calendar or contacts integrations. WhatsApp still carries the invite link; since CR-01 the plan\'s conversation happens in Isla (Chat tab).</li>'
           f'<li><strong>X-13</strong> Scoring, covert tracking, GPS proof, fingerprinting, contact upload, reading external chats, streaks, automatic posting. In-app messages are read only as NFR-12 allows.</li>'
           f'<li><strong>CR-01 limits</strong> No 1:1 messages between members, no photos or files, no link previews (Q-38, Q-39).</li>'
           f'<li><strong>Phase G</strong> Live ETAs and Google Maps (ADR-026): maps here are the self-hosted OSM basemap (ADR-035).</li></ul>'
           f'<p style="margin:0;font-size:14px;line-height:20px"><strong>Screens on no journey step</strong> (they support one):</p>'
           f'<ul style="margin:0;padding-left:18px;font-size:14px;line-height:24px">{off_html}</ul></section>')
    body = (how + f'<h2 style="margin:0;font-family:{HEAD_FONT};font-size:28px">Participant journeys</h2>' + grid(part)
            + f'<h2 style="margin:0;font-family:{HEAD_FONT};font-size:28px">Staff journeys</h2>' + grid(staff) + oos)
    return page_shell("Journeys → steps → stories → screens",
                      "Every in-scope journey step and the screen that serves it, from UI_DESIGN.md. Tap a screen ID to open it.", body)


def solves_page():
    vcards = "".join(
        f'<section style="background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;padding:20px;display:flex;flex-direction:column;gap:8px">'
        f'{badge(v[0], "neutral")}<h3 style="margin:0;font-family:{HEAD_FONT};font-size:18px;line-height:24px">{esc(md_plain(v[1]))}</h3>'
        f'<p style="margin:0;font-size:14px;line-height:20px"><strong>Isla:</strong> {esc(md_plain(v[2]))}</p>'
        f'<p style="margin:0;font-size:14px;line-height:20px;color:{T["muted"]}"><strong>Proof:</strong> {esc(md_plain(v[3]))}</p>'
        f'<p style="margin:0;font-size:13px;line-height:20px;color:{T["muted"]}">Checkpoint: {esc(md_plain(v[4]))}</p></section>' for v in VROWS)
    groups = [("Public and creator", "S-01", "S-09"), ("Workspace and decision", "S-10", "S-21"),
              ("Day of, outcome and corrections", "S-22", "S-29"), ("Personal settings and home", "S-30", "S-33"),
              ("Ops console", "S-34", "S-37"), ("Research console", "S-38", "S-47"), ("Chat, Companion and memory (CR-01)", "S-48", "S-52")]
    trs = ""
    for name, a, b in groups:
        trs += f'<tr><th colspan="3" scope="colgroup" style="text-align:left;padding:16px 10px 6px;font-family:{HEAD_FONT};font-size:16px">{name}</th></tr>'
        for sid in sorted(inv):
            if a <= sid <= b:
                pr = purpose[sid]
                kpi, _, moat = md_plain(pr["kpi"]).partition("·")
                mo = " ".join(badge(m, "agreed") for m in re.findall(r"D-0\d(?:–D-0\d)?", moat))
                trs += (f'<tr><td {TD}>{esc(md_plain(pr["problem"]))}</td><td {TD}>{chip(sid)} {esc(inv[sid]["name"])}</td>'
                        f'<td {TD}><span class="tn">{esc(kpi.strip())}</span> {mo}</td></tr>')
    table = (f'<section style="background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;padding:24px;overflow-x:auto">'
             f'<h2 style="margin:0 0 8px;font-family:{HEAD_FONT};font-size:22px">Problems → screens → KPI-xx</h2>'
             f'<table style="border-collapse:collapse;width:100%;min-width:760px"><thead><tr><th {TH}>Problem it solves</th><th {TH}>Screen</th><th {TH}>KPI · moat</th></tr></thead><tbody>{trs}</tbody></table></section>')
    builds = {}
    for sid, pr in purpose.items():
        for a, b in re.findall(r"D-0(\d)(?:–D-0(\d))?", pr["kpi"]):
            for i in range(int(a), int(b or a) + 1):
                builds.setdefault(f"D-0{i}", []).append(sid)
    dcards = "".join(
        f'<section style="background:{T["surface"]};border:1px solid {T["border"]};border-radius:16px;padding:20px;display:flex;flex-direction:column;gap:10px">'
        f'<div style="display:flex;gap:8px;align-items:center">{badge(d[0], "agreed")}<span style="font-size:12px;color:{T["subtle"]};font-weight:600">MOAT HYPOTHESIS {i + 1} OF {len(DROWS)}</span></div>'
        f'<h3 style="margin:0;font-family:{HEAD_FONT};font-size:18px;line-height:24px">{esc(md_plain(d[1]))}</h3>'
        f'<p style="margin:0;font-size:14px;line-height:20px"><strong>Proof checkpoint:</strong> {esc(md_plain(d[2]))}</p>'
        f'<p style="margin:0;font-size:13px;line-height:20px;color:{T["muted"]}">PRD: {esc(md_plain(d[3]))}</p>'
        f'<p style="margin:0;font-size:14px;line-height:24px"><strong>Screens that build it:</strong> '
        + (" ".join(chip(s) for s in sorted(set(builds.get(d[0], [])))) or "<em>None in the pilot — tested after repeat use (X-08)</em>") + "</p></section>"
        for i, d in enumerate(DROWS))
    g = lambda x, m: f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,{m}px),1fr));gap:16px">{x}</div>'
    body = (f'<h2 style="margin:0;font-family:{HEAD_FONT};font-size:28px">The problems Isla bets on</h2>' + g(vcards, 380) + table
            + f'<h2 style="margin:0;font-family:{HEAD_FONT};font-size:28px">Moat hypotheses D-01–D-0{len(DROWS)}, in the order they would be earned</h2>' + g(dcards, 400))
    return page_shell("What it solves",
                      "Each screen exists because someone has a problem it solves. Each problem moves a KPI, and some screens build a moat. These are hypotheses until their proof checkpoint is met (REQUIREMENTS.md, Value and defensibility).", body)
