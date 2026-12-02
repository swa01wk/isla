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
for mod in ("screens_a", "screens_b", "screens_c", "screens_d", "screens_staff"):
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
    # CR-01
    "S-48-mention": "S-48 state · @mention (J-02.11, AS-10): keyboard combobox of @Isla and members; then the compact run row “Isla is looking at the plan…” until the accepted reply appears whole (ADR-008 as amended). Isla reads at most the last 30 messages, only when mentioned (R-143). A mention never commits anything.",
    "S-48-limits": "S-48 state · Companion can't reply (J-02.b7, R-149, NFR-32): “reached today's limit for this plan” and “Isla can't reply right now”, no retry button; human chat continues. Also: Not sent · Retry (same client message ID, never re-sent automatically), Sending…, Reconnecting…; other states listed in the frame.",
    "S-48-offline": "S-48 state · Offline on the day (J-03.6, R-61): cached group messages read-only with the refresh time; no composer; nothing queued. Private chats are never cached.",
    "S-48-actions": "S-48 state · Message actions (J-09.5): report another member's message (S-51), copy; edit or delete your own. Shows the “Hidden while we check a report” state, whose text is never shown again to anyone.",
    "S-49-memory": "S-49 state · Options and a memory suggestion (J-02.b8, AS-12, R-152): a proposal card with the private FitCheck; a “Remember this?” card saved only on Remember; memory off → Remember is the consent, with a link to what memory does (R-87). Cap and offline states in the frame.",
    "S-49-solo": "S-49 state · In a solo plan (J-11.6, AS-09): same private chat; memory chips name your entries used. Inviting people later keeps this chat private.",
    "S-50-empty": "S-50 state · Empty (J-11.1): “Tell Isla where you'd like to go, and when”; manual entry is always available; signed out → S-05 and back with the words kept.",
    "S-50-unavailable": "S-50 state · Companion unavailable (J-11.b3, NFR-32): manual stop entry beside the person's message, then S-29 to check.",
    "S-50-next": "S-50 state · From Plan the next one (J-05.b3, AS-11): a new plan the former guest owns; no one from the prior outing is added (R-78); a guest confirms an email (S-05).",
    "S-51-sent": "S-51 state · Sent: case ID; a personal-details report hides the message for everyone at once (R-146). Never says whether it was hidden because of this report.",
    "S-52-group": "S-52 state · This group tab (R-151, R-155): group entries with author, date and source; add with the “everyone in this group sees this” preview; refused entry (money amounts, sensitive categories, a member's name); leave the group removes your entries.",
    "S-52-off": "S-52 state · Memory off (R-87, R-150): what memory does and what it never keeps; Turn on is a separate consent.",
    "S-10-more": "S-10 state · More menu (mobile only; desktop shows these in the workspace sidebar): Ask Isla privately (S-49), What Isla remembers (S-52), history, share, constraints, personal link, privacy, close, leave (UI_DESIGN.md, Navigation model).",
    "S-10-solo": "S-10 state · Solo plan, only you so far (J-11.4–J-11.5, R-144): revision 1 you own; “Only you so far. Share when you're ready”; Share invite turns it into a group plan (J-02); Ask Isla privately.",
}


MOBILE_ONLY = {"S-10-more"}


def is_staff(key):
    return key[:4] in {f"S-{i}" for i in range(34, 48)}


def fname(key):
    return F(key) if key in inv else V(key)


def _short(v, n=70):
    v = md_plain(v)
    return v if len(v) <= n else v[:n - 1].rstrip() + "…"


def note_text(sid):
    """Compact note under a screen: steps, stories, gate, R-xx, problem, moat, states to come."""
    i, pr, st = inv[sid], purpose[sid], states[sid]
    ids = [s["id"] + (f' ({s["agent"]})' if s["agent"] != "—" else "") for s in steps if sid in s["screens"]]
    kpi, _, moat = md_plain(pr["kpi"]).partition("·")
    sts = [f"{k}: {_short(v)}" for k, v in (("Empty", st["empty"]), ("Loading", st["loading"]), ("Error", st["error"]),
                                            ("Offline", st["offline"]), ("Agent run", st["agent"])) if v not in ("—", "Shared")]
    return "\n".join([
        f"{sid} · {md_plain(i['name'])}",
        f"Steps: {', '.join(ids) or 'none (supports the journey)'} · Stories: {i['stories']}",
        f"Solves: {md_plain(pr['problem'])}",
        f"Gate: {md_plain(pr['gate'])}",
        f"R-xx: {pr['r']}",
        f"Moat: {moat.strip() or 'none'} · KPI: {kpi.strip() or '—'}",
        "States to come: " + ("; ".join(sts) or "shared patterns only"),
    ])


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
    import journeys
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

    def file_for(device):
        return lambda sid: fname(sid) if device == "mobile" else (fname(sid) if is_staff(sid) else desktop.D(fname(sid)))

    pages = [{"id": "start", "name": "Start here"}]
    brief_file = lambda jid, device: f"Brief-{device}-{jid}.dc.html"
    put("Main.dc.html", artboard("Start here", journeys.start_page(brief_file), 1280, 1400),
        {"x": 0, "y": 0, "w": 1280, "h": 1400, "page": "start", "expand": "fill", "is_interactive": True, "title": "Start here"}, 1280)

    layout = {}
    for device in ("mobile", "desktop"):
        for j in journeys.J:
            jid, name = j[0], j[1]
            # desktop: the journey's own desktop order if given (staff screens interleaved by step), else mobile + desktop-only;
            # mobile-only frames (the phone's More menu) have no desktop frame: the desktop sidebar holds those items
            keys = list(j[7]) if device == "mobile" else [k for k in (j[9] if len(j) > 9 else list(j[7]) + list(j[8])) if k not in MOBILE_ONLY]
            if not keys:
                continue
            pid = f"{device[0]}-{jid.lower().replace('-', '')}"
            pages.append({"id": pid, "name": f"{'Mobile' if device == 'mobile' else 'Desktop'} · {jid} {name}"})
            bw = 720 if device == "mobile" else 1280
            bf = brief_file(jid, device)
            put(bf, artboard(f"{jid} brief ({device})", journeys.brief(j, device, steps, inv, file_for(device), bw), bw, 1100),
                {"x": 0, "y": 0, "w": bw, "h": 1100, "page": pid, "is_interactive": True, "title": f"{jid} · what it solves"}, bw)
            items = [(bf, None)]
            for k in keys:
                title, fn, hgt = REG[k]
                CAP.clear()
                if device == "mobile":
                    put(fname(k), artboard(f"{k[:4]} {title}", fn(), 360, hgt),
                        {"x": 0, "y": 0, "w": 360, "h": hgt, "page": pid, "is_interactive": True, "title": f"{k[:4]} {title}"}, 360)
                    items.append((fname(k), k))
                elif is_staff(k):
                    put(fname(k), artboard(f"{k[:4]} {title}", fn(), 1280, hgt),
                        {"x": 0, "y": 0, "w": 1280, "h": hgt, "page": pid, "expand": "fill", "is_interactive": True, "title": f"{k[:4]} {title}"}, 1280)
                    items.append((fname(k), k))
                else:
                    dk = desktop.D(fname(k))
                    put(dk, artboard(f"{k[:4]} {title} · desktop", desktop.desktop(k), 1280, 900),
                        {"x": 0, "y": 0, "w": 1280, "h": 900, "page": pid, "expand": "fill", "is_interactive": True, "title": f"{k[:4]} {title} · desktop"}, 1280)
                    items.append((dk, k))
            layout[pid] = (device, jid, name, items)

    put("Journey-map.dc.html", artboard("Journey map", overview.map_page(), 1440, 5000),
        {"x": 0, "y": 0, "w": 1440, "h": 5000, "page": "ref-map", "expand": "fill", "is_interactive": True, "title": "Journeys → steps → stories → screens"}, 1440)
    put("What-it-solves.dc.html", artboard("What it solves", overview.solves_page(), 1440, 5200),
        {"x": 0, "y": 0, "w": 1440, "h": 5200, "page": "ref-solves", "expand": "fill", "is_interactive": True, "title": "What it solves"}, 1440)
    pages += [{"id": "ref-map", "name": "Reference · journey map"}, {"id": "ref-solves", "name": "Reference · what it solves"}]

    heights = measure(proj, frames)
    for key, w in frames:
        if key in heights:
            boards[key]["h"] = fit(heights[key])
            f = proj / key
            f.write_text(re.sub(r'"\$preview": \{"width": (\d+), "height": \d+\}', lambda m: f'"$preview": {{"width": {m.group(1)}, "height": {boards[key]["h"]}}}',
                                f.read_text(encoding="utf-8")), encoding="utf-8")

    def note_for(k, x, y, w, pid):
        if k is None:
            return
        text = note_text(k) if k in inv else VARIANT_NOTE[k]
        notes[f"n-{pid}-{k}".replace(".", "-")] = {"x": x, "y": y, "text": text, "page": pid, "w": w, "size": "s", "fill": "gray" if k in inv else "blue"}

    for pid, (device, jid, name, items) in layout.items():
        label = f"{'Mobile' if device == 'mobile' else 'Desktop'} · {jid} {name}"
        if device == "mobile":
            x = 0
            for key, k in items:
                b = boards[key]
                b["x"], b["y"] = x, 0
                note_for(k, x, b["h"] + 48, 360, pid)
                x += b["w"] + (120 if k is None else 80)
            notes[f"t-{pid}"] = {"x": 0, "y": -300, "text": label, "kind": "title1", "page": pid, "maxW": max(1400, x - 80)}
        else:
            bb = boards[items[0][0]]
            bb["x"], bb["y"] = 0, 0
            y = bb["h"] + 200
            rest = items[1:]
            for i in range(0, len(rest), 3):
                rowh = 0
                for c, (key, k) in enumerate(rest[i:i + 3]):
                    b = boards[key]
                    b["x"], b["y"] = c * 1360, y
                    note_for(k, c * 1360, y + b["h"] + 48, 640, pid)
                    rowh = max(rowh, b["h"])
                y += rowh + 48 + 520 + 160
            notes[f"t-{pid}"] = {"x": 0, "y": -300, "text": label, "kind": "title1", "page": pid, "maxW": 4000}
    notes["t-ref-map"] = {"x": 0, "y": -300, "text": "Reference · journey map (full table)", "kind": "title1", "page": "ref-map", "maxW": 1440}
    notes["t-ref-solves"] = {"x": 0, "y": -300, "text": "Reference · what it solves (full table)", "kind": "title1", "page": "ref-solves", "maxW": 1440}
    canvas = {
        "v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-01T17:45:00Z"}, "title": "Isla screens v1",
        "launch": {"view": "canvas", "page": "start"},
        "pages": pages, "boards": boards, "order": order, "notes": notes, "designSystems": [],
    }
    (proj / "canvas.json").write_text(json.dumps(canvas, ensure_ascii=False, indent=1), encoding="utf-8")
    return order, heights


if __name__ == "__main__":
    order, heights = build()
    print(len(order), "artboards;", len(heights), "measured")
