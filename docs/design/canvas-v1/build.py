"""Write project/canvas.json and every artboard under $CANVAS_OUT/project/.

Frame heights are measured by rendering each artboard in headless Chrome (Playwright) when it is
available, so frames fit their content; otherwise the declared heights are used.
"""
import json
import re
from lib import *
from data import F, V
import overview
import desktop

REG = {}
for mod in ("screens_a", "screens_b", "screens_c", "screens_staff"):
    REG.update(__import__(mod).S)

inv, purpose, states, steps, journeys = parse_ui()

# page id, page name, title, ordered entries: ("s", key) screen or state variant, ("ref", sid, page) reference card
PAGES = [
    ("j01", "J-01 Publish and try", "J-01 · Creator publishes; reader decides whether to try",
     [("s", "S-06"), ("s", "S-07"), ("s", "S-08"), ("s", "S-09"), ("s", "S-01"), ("s", "S-02"), ("s", "S-05"), ("s", "S-05-sent"),
      ("ref", "S-10", "J-02"), ("ref", "S-11", "J-02")]),
    ("j02", "J-02 Fix the blocking stop", "J-02 · Organizer and guest fix the stop that blocks agreement",
     [("s", "S-11"), ("s", "S-12"), ("s", "S-13"), ("s", "S-14"), ("s", "S-10"), ("s", "S-10-map"), ("s", "S-15"), ("s", "S-15-run"),
      ("s", "S-16-run"), ("s", "S-16"), ("s", "S-16-blocked"), ("s", "S-17"), ("s", "S-17-agreed"), ("s", "S-17-stale"), ("s", "S-18"),
      ("s", "S-19"), ("s", "S-20"), ("s", "S-21"), ("s", "S-30"), ("ref", "S-03", "J-09")]),
    ("j03", "J-03 On the day and after", "J-03 · Participant uses the plan on the day and reports what happened",
     [("ref", "S-13", "J-02"), ("s", "S-22"), ("s", "S-22-offline"), ("ref", "S-16", "J-02"), ("s", "S-23"), ("s", "S-31"), ("s", "S-24")]),
    ("j04", "J-04 A correction travels", "J-04 · A correction reaches another group",
     [("ref", "S-23", "J-03"), ("s", "S-25"), ("s", "S-26"), ("ref", "S-02", "J-01"), ("s", "S-27"), ("ref", "S-10", "J-02")]),
    ("j05", "J-05 Plan the next one", "J-05 · A former guest starts the next outing",
     [("s", "S-33"), ("s", "S-28"), ("s", "S-29-run"), ("s", "S-29"), ("ref", "S-05", "J-01"), ("ref", "S-11", "J-02"), ("s", "S-32")]),
    ("j09", "J-09 Report and moderation", "J-09 · Report and moderation (and the ops console)",
     [("s", "S-04"), ("s", "S-04-sent"), ("s", "S-03"), ("s", "S-03-invite"), ("ref", "S-09", "J-01"), ("s", "S-05-staff"),
      ("s", "S-34"), ("s", "S-35"), ("s", "S-36"), ("s", "S-37")]),
    ("j10", "J-10 Study setup", "J-10 · Study setup and enrolment", [("s", "S-38"), ("s", "S-39"), ("s", "S-40")]),
    ("j08", "J-08 Evidence to decision", "J-08 · Operator and product lead decide what the pilot supports",
     [("s", "S-41"), ("s", "S-42"), ("s", "S-43"), ("s", "S-44"), ("s", "S-45"), ("s", "S-46"), ("s", "S-47")]),
]

VARIANT_NOTE = {
    "S-03-invite": "S-03 state · Invite revoked or expired: the same neutral screen with the invite wording. Never shows the plan, roster or stops (R-20, R-81).",
    "S-04-sent": "S-04 state · Sent: case ID; personal-details reports hide the content at once (R-79, R-80). Never says whether it was hidden for anyone else.",
    "S-05-sent": "S-05 state · Check your email: the magic link returns to the action that started sign-in with the same idempotency key (R-19, R-77). Expired or used link → “Send a new link”.",
    "S-05-staff": "S-05 state · Staff second step: TOTP after the email link (ADR-006); wrong code shows the tries left. Staff then land on the ops or research console.",
    "S-10-map": "S-10 state · Map tab (ADR-026, ADR-035): loaded only when opened, self-hosted OSM basemap, numbered markers matching the text route, skip link, text summary, attribution. Never the only place a fact appears (R-43).",
    "S-15-run": "S-15 state · Agent run AS-01 (interpret a note): run panel, then the interpreted value waits for the guest's confirmation (R-28). Abstain → “Couldn't tell. Enter the value yourself”.",
    "S-16-run": "S-16 state · Agent run AS-01 (propose a change): run panel from typed AG-UI events — Starting… → step checklist → waiting / retrying / verifying. Other run states are listed in the panel and in UI_DESIGN.md, Agent-run states.",
    "S-16-blocked": "S-16 state · Proposal blocked (isla.proposal.blocked, R-36): the plan stays open; “Revise my limit” only for the member whose limit blocks every option. Also shows the rule-based label used when the model is unavailable (ADR-020).",
    "S-17-agreed": "S-17 state · Agreed after the second yes on the same option hash (R-48): “Agreed: revision N”, who accepted, who can still answer.",
    "S-17-stale": "S-17 state · Stale (409 or expired action grant, R-54, R-44): latest revision and a fresh comparison; input kept where it still applies.",
    "S-22-offline": "S-22 state · Offline (R-61): cached read-only plan, banner with last refresh and revision, sending controls disabled with the reason, map unavailable offline (ADR-026). Nothing queued.",
    "S-29-run": "S-29 state · Agent run AS-03 (extract stops): run panel; if the Companion is unavailable, manual entry (ADR-020).",
}


def is_staff(key):
    return key[:4] in {f"S-{i}" for i in range(34, 48)}


def fname(key):
    return F(key) if key in inv else V(key)


def note_text(sid):
    i, pr, st = inv[sid], purpose[sid], states[sid]
    stp = [s for s in steps if sid in s["screens"]]
    steps_txt = "; ".join(f'{s["id"]} {md_plain(s["text"])}' + (f' ({s["agent"]})' if s["agent"] != "—" else "") for s in stp) or "No journey step: supports the journey (see map)"
    kpi, _, moat = md_plain(pr["kpi"]).partition("·")
    return "\n".join([
        f"{sid} · {md_plain(i['name'])}",
        f"Steps: {steps_txt}",
        f"Stories: {i['stories']}",
        f"Approval or gate: {md_plain(pr['gate'])}",
        f"R-xx: {pr['r']}",
        f"Solves: {md_plain(pr['problem'])}",
        f"Moat: {moat.strip() or 'none'} · KPI: {kpi.strip() or '—'}",
        "States to come: " + " | ".join(f"{k.capitalize()}: {md_plain(v)}" for k, v in
                                       (("empty", st["empty"]), ("loading", st["loading"]), ("error", st["error"]),
                                        ("offline", st["offline"]), ("agent run", st["agent"])) if v != "—"),
    ])


def ref_board(sid, page):
    title = md_plain(inv[sid]["name"])
    root = (f'<div style="width:360px;height:200px;background:{T["surface"]};border:2px dashed {T["border_strong"]};border-radius:16px;'
            f'font-family:{BODY_FONT};color:{T["ink"]};padding:20px;display:flex;flex-direction:column;gap:8px;justify-content:center">'
            f'<p style="margin:0;font-size:12px;font-weight:600;color:{T["subtle"]};letter-spacing:.04em;text-transform:uppercase">Same screen, drawn on the {page} page</p>'
            f'<p style="margin:0;font-family:{HEAD_FONT};font-size:20px;line-height:26px;font-weight:700">{sid} {esc(title)}</p>'
            f'<a href="{F(sid)}" style="display:inline-flex;align-items:center;gap:6px;color:{T["primary"]};font-weight:600;font-size:16px">Open {sid}{icon("chev", 16, T["primary"])}</a></div>')
    return artboard(f"{sid} (reference)", root, 360, 200)


def measure(proj, files):
    """Rendered content height per file at its frame width; {} if Playwright or Chrome is missing."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return {}
    out = {}
    with sync_playwright() as p:
        try:
            b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        except Exception:
            try:
                b = p.chromium.launch()
            except Exception:
                return {}
        pg = b.new_page()
        pg.route("**/*", lambda r: r.abort() if r.request.url.startswith("http") else r.continue_())
        for name, w in files:
            t = (proj / name).read_text(encoding="utf-8")
            inner = t.split("<x-dc>", 1)[1].split("</x-dc>", 1)[0].replace("<helmet>", "").replace("</helmet>", "")
            pg.set_viewport_size({"width": w, "height": 400})
            pg.set_content('<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0">' + inner + "</body></html>")
            out[name] = pg.evaluate("document.documentElement.scrollHeight")
        b.close()
    return out


def fit(hgt):
    # fallback fonts render a little larger than Inter; keep a small margin so nothing clips
    return max(400, int((hgt * 1.04 + 24) / 20 + 0.999) * 20)


def build():
    proj = OUT / "project"
    proj.mkdir(parents=True, exist_ok=True)
    for old in proj.glob("*.dc.html"):
        old.unlink()
    boards, order, notes, frames = {}, [], {}, []

    def put(key, html, entry, w):
        (proj / key).write_text(html, encoding="utf-8")
        boards[key] = entry
        order.append(key)
        frames.append((key, w))

    put("Main.dc.html", artboard("Journey map", overview.map_page(), 1440, 5000),
        {"x": 0, "y": 0, "w": 1440, "h": 5000, "page": "map", "expand": "fill", "is_interactive": True, "title": "Journeys → steps → stories → screens"}, 1440)
    put("What-it-solves.dc.html", artboard("What it solves", overview.solves_page(), 1440, 5200),
        {"x": 0, "y": 0, "w": 1440, "h": 5200, "page": "solves", "expand": "fill", "is_interactive": True, "title": "What it solves"}, 1440)

    layout = []  # (page, key, kind) kinds: phone, staff, ref, desk
    for pid, pname, ptitle, entries in PAGES:
        for e in entries:
            if e[0] == "ref":
                key = f"ref-{pid}-{e[1]}.dc.html"
                put(key, ref_board(e[1], e[2]), {"x": 0, "y": 0, "w": 360, "h": 200, "page": pid, "is_interactive": True, "title": f"{e[1]} → {e[2]} page"}, 360)
                layout.append((pid, key, "ref", e[1]))
                continue
            k = e[1]
            title, fn, hgt = REG[k]
            staff = is_staff(k)
            w = 1280 if staff else 360
            CAP.clear()
            put(fname(k), artboard(f"{k[:4]} {title}", fn(), w, hgt),
                {"x": 0, "y": 0, "w": w, "h": hgt, "page": pid, "is_interactive": True, "title": f"{k[:4]} {title}", **({"expand": "fill"} if staff else {})}, w)
            layout.append((pid, fname(k), "staff" if staff else "phone", k))
            if not staff:
                dk = desktop.D(fname(k))
                put(dk, artboard(f"{k[:4]} {title} · desktop", desktop.desktop(k), 1280, 900),
                    {"x": 0, "y": 0, "w": 1280, "h": 900, "page": pid, "expand": "fill", "is_interactive": True, "title": f"{k[:4]} {title} · desktop"}, 1280)
                layout.append((pid, dk, "desk", k))

    heights = measure(proj, frames)
    for key, w in frames:
        if key in heights and not key.startswith("ref-"):
            boards[key]["h"] = fit(heights[key])
            f = proj / key
            f.write_text(re.sub(r'"\$preview": \{"width": (\d+), "height": \d+\}', lambda m: f'"$preview": {{"width": {m.group(1)}, "height": {boards[key]["h"]}}}',
                                f.read_text(encoding="utf-8")), encoding="utf-8")

    # place frames: row 1 phones/staff/refs in step order with notes under them; then desktop frames, 3 per row
    for pid, pname, ptitle, entries in PAGES:
        items = [l for l in layout if l[0] == pid]
        x, top_h = 0, 0
        for _, key, kind, k in items:
            if kind == "desk":
                continue
            b = boards[key]
            b["x"], b["y"] = x, 0
            if kind != "ref":
                ntext = note_text(k) if k in inv else VARIANT_NOTE[k]
                notes[f"n-{pid}-{k}".replace(".", "-")] = {"x": x, "y": b["h"] + 48, "text": ntext, "page": pid,
                                                           "w": max(360, min(b["w"], 640)), "size": "s", "fill": "gray" if k in inv else "blue"}
            top_h = max(top_h, b["h"])
            x += b["w"] + 80
        row1_w = x - 80
        notes[f"t-{pid}"] = {"x": 0, "y": -300, "text": ptitle, "kind": "title1", "page": pid, "maxW": max(1200, row1_w)}
        jsteps = [s for s in steps if s["id"].startswith(ptitle[:4] + ".")]
        notes[f"s-{pid}"] = {"x": -520, "y": 0, "page": pid, "w": 440, "size": "s", "fill": "orange",
                             "text": "Step order on this page\n" + "\n".join(f'{s["id"]} → {", ".join(s["screens"])}  {md_plain(s["text"])}' for s in jsteps)
                             + "\n\nTop row: phone (360 px). Below: the same screens in a desktop browser (1280 px). Play: open the first screen and click through; desktop screens link to desktop screens."}
        desks = [l for l in items if l[2] == "desk"]
        if desks:
            y = top_h + 48 + 720 + 300
            notes[f"d-{pid}"] = {"x": 0, "y": y - 300, "text": f"{ptitle[:4]} · desktop browser (1280 px)", "kind": "title1", "page": pid, "maxW": 4000}
            for i in range(0, len(desks), 3):
                rowh = 0
                for j, (_, key, _, _) in enumerate(desks[i:i + 3]):
                    b = boards[key]
                    b["x"], b["y"] = j * 1360, y
                    rowh = max(rowh, b["h"])
                y += rowh + 160
    notes["t-map"] = {"x": 0, "y": -300, "text": "Isla screens v1 · journey map", "kind": "title1", "page": "map", "maxW": 1440}
    notes["t-solves"] = {"x": 0, "y": -300, "text": "What it solves: problems → screens → KPIs, and the moat", "kind": "title1", "page": "solves", "maxW": 1440}
    canvas = {
        "v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-01T17:45:00Z"}, "title": "Isla screens v1",
        "launch": {"view": "canvas", "page": "map"},
        "pages": [{"id": "map", "name": "Journey map"}, {"id": "solves", "name": "What it solves"}] + [{"id": pid, "name": pname} for pid, pname, _, _ in PAGES],
        "boards": boards, "order": order, "notes": notes, "designSystems": [],
    }
    (proj / "canvas.json").write_text(json.dumps(canvas, ensure_ascii=False, indent=1), encoding="utf-8")
    return order, heights


if __name__ == "__main__":
    order, heights = build()
    print(len(order), "artboards;", len(heights), "measured")
