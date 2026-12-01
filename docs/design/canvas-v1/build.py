"""Write project/canvas.json and every artboard under /home/claude/work/canvas/project/."""
import json
import sys
import datetime
from lib import *
from data import F, V
import overview

REG = {}
for mod in ("screens_a", "screens_b", "screens_c", "screens_staff"):
    try:
        m = __import__(mod)
        REG.update(m.S)
    except ModuleNotFoundError:
        pass

inv, purpose, states, steps, journeys = parse_ui()

# page id, page name, title note, ordered entries: ("s", key) screen/variant, ("ref", sid, page name)
PAGES = [
    ("j01", "J-01 Publish and try", "J-01 · Creator publishes; reader decides whether to try",
     [("s", "S-06"), ("s", "S-07"), ("s", "S-08"), ("s", "S-09"), ("s", "S-01"), ("s", "S-02"), ("s", "S-05"),
      ("ref", "S-10", "J-02"), ("ref", "S-11", "J-02")]),
    ("j02", "J-02 Fix the blocking stop", "J-02 · Organizer and guest fix the stop that blocks agreement",
     [("s", "S-11"), ("s", "S-12"), ("s", "S-13"), ("s", "S-14"), ("s", "S-10"), ("s", "S-15"), ("s", "S-15-run"),
      ("s", "S-16-run"), ("s", "S-16"), ("s", "S-16-blocked"), ("s", "S-17"), ("s", "S-18"), ("s", "S-19"),
      ("s", "S-20"), ("s", "S-21"), ("s", "S-30"), ("ref", "S-03", "J-09")]),
    ("j03", "J-03 On the day and after", "J-03 · Participant uses the plan on the day and reports what happened",
     [("ref", "S-13", "J-02"), ("s", "S-22"), ("s", "S-22-offline"), ("ref", "S-16", "J-02"), ("s", "S-23"), ("s", "S-31"), ("s", "S-24")]),
    ("j04", "J-04 A correction travels", "J-04 · A correction reaches another group",
     [("ref", "S-23", "J-03"), ("s", "S-25"), ("s", "S-26"), ("ref", "S-02", "J-01"), ("s", "S-27"), ("ref", "S-10", "J-02")]),
    ("j05", "J-05 Plan the next one", "J-05 · A former guest starts the next outing",
     [("s", "S-33"), ("s", "S-28"), ("s", "S-29-run"), ("s", "S-29"), ("ref", "S-05", "J-01"), ("ref", "S-11", "J-02"), ("s", "S-32")]),
    ("j09", "J-09 Report and moderation", "J-09 · Report and moderation (and the ops console)",
     [("ref", "S-04", "J-01"), ("s", "S-04"), ("s", "S-03"), ("s", "S-34"), ("s", "S-35"), ("ref", "S-09", "J-01"), ("s", "S-36"), ("s", "S-37")]),
    ("j10", "J-10 Study setup", "J-10 · Study setup and enrolment",
     [("s", "S-38"), ("s", "S-39"), ("s", "S-40")]),
    ("j08", "J-08 Evidence to decision", "J-08 · Operator and product lead decide what the pilot supports",
     [("s", "S-41"), ("s", "S-42"), ("s", "S-43"), ("s", "S-44"), ("s", "S-45"), ("s", "S-46"), ("s", "S-47")]),
]
# S-04 is reached from J-01 (Report link) but its home is J-09: drop the stray ref above.
PAGES[5] = (PAGES[5][0], PAGES[5][1], PAGES[5][2], [e for e in PAGES[5][3] if e != ("ref", "S-04", "J-01")])

VARIANT_OF = {"S-15-run": "S-15", "S-16-run": "S-16", "S-16-blocked": "S-16", "S-22-offline": "S-22", "S-29-run": "S-29"}
VARIANT_NOTE = {
    "S-15-run": "S-15 state · Agent run AS-01 (interpret a note): run panel, then the interpreted value waits for the guest's confirmation (R-28). Abstain → “Couldn't tell. Enter the value yourself”.",
    "S-16-run": "S-16 state · Agent run AS-01 (propose a change): run panel from the typed AG-UI events — Starting… → steps checklist → waiting / retrying / verifying. Other run states (budget used up, stale input, provider unavailable, switched off) are in UI_DESIGN.md, Agent-run states.",
    "S-16-blocked": "S-16 state · Proposal blocked (isla.proposal.blocked, R-36): plan stays open; “Revise my limit” only for the member whose limit blocks every option; owner may close the plan (S-21). Also shows the degraded label when rules picked the options (ADR-020).",
    "S-22-offline": "S-22 state · Offline (R-61): cached read-only plan, banner with last refresh and revision, every sending control disabled with its reason, map tab unavailable offline (ADR-026). Nothing queued.",
    "S-29-run": "S-29 state · Agent run AS-03 (extract stops): run panel; on provider failure, manual entry (ADR-020).",
}


def is_staff(key):
    return key[:4] in {f"S-{i}" for i in range(34, 48)}


def fname(key):
    return F(key) if key in inv else V(key)


def jname(page):
    return {"J-01": "j01", "J-02": "j02", "J-03": "j03", "J-04": "j04", "J-05": "j05", "J-09": "j09", "J-10": "j10", "J-08": "j08"}[page]


def note_text(sid):
    i, pr, st = inv[sid], purpose[sid], states[sid]
    stp = [s for s in steps if sid in s["screens"]]
    steps_txt = "; ".join(f'{s["id"]} {md_plain(s["text"])}' + (f' ({s["agent"]})' if s["agent"] != "—" else "") for s in stp) or "No journey step: supports the journey (see map)"
    kpi, _, moat = md_plain(pr["kpi"]).partition("·")
    lines = [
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
    ]
    return "\n".join(lines)


def ref_board(sid, page):
    title = md_plain(inv[sid]["name"])
    root = (f'<div style="width:360px;height:200px;background:{T["surface"]};border:2px dashed {T["border_strong"]};border-radius:16px;'
            f'font-family:{BODY_FONT};color:{T["ink"]};padding:20px;display:flex;flex-direction:column;gap:8px;justify-content:center">'
            f'<p style="margin:0;font-size:12px;font-weight:600;color:{T["subtle"]};letter-spacing:.04em;text-transform:uppercase">Same screen, drawn on the {page} page</p>'
            f'<p style="margin:0;font-family:{HEAD_FONT};font-size:20px;line-height:26px;font-weight:700">{sid} {esc(title)}</p>'
            f'<a href="{F(sid)}" style="display:inline-flex;align-items:center;gap:6px;color:{T["primary"]};font-weight:600;font-size:16px">Open {sid}{icon("chev", 16, T["primary"])}</a></div>')
    return artboard(f"{sid} (reference)", root, 360, 200)


def build(only_pages=None):
    proj = OUT / "project"
    proj.mkdir(parents=True, exist_ok=True)
    boards, order, notes, written = {}, [], {}, []
    # overview pages
    for key, fn, page, hgt in (("Main.dc.html", overview.map_page, "map", 5000), ("What-it-solves.dc.html", overview.solves_page, "solves", 5200)):
        (proj / key).write_text(artboard("Journey map" if page == "map" else "What it solves", fn(), 1440, hgt), encoding="utf-8")
        boards[key] = {"x": 0, "y": 0, "w": 1440, "h": hgt, "page": page, "expand": "fill", "is_interactive": True,
                       "title": "Journeys → steps → stories → screens" if page == "map" else "What it solves"}
        order.append(key)
        written.append(key)
    for pid, pname, ptitle, entries in PAGES:
        x = 0
        maxh = 0
        seq = []
        for e in entries:
            if e[0] == "ref":
                sid, pg = e[1], e[2]
                key = f"ref-{pid}-{sid}.dc.html"
                (proj / key).write_text(ref_board(sid, pg), encoding="utf-8")
                boards[key] = {"x": x, "y": 0, "w": 360, "h": 200, "page": pid, "is_interactive": True, "title": f"{sid} → {pg} page"}
                order.append(key)
                written.append(key)
                seq.append(f"{sid} (on {pg})")
                x += 360 + 80
                continue
            k = e[1]
            if k not in REG:
                continue
            title, fn, hgt = REG[k]
            staff = is_staff(k)
            hgt = int(round(hgt * (1.2 if staff else 1.15) / 20.0)) * 20  # fit pass: over-tall beats clipped
            w = 1280 if staff else 360
            key = fname(k)
            (proj / key).write_text(artboard(f"{k[:4]} {title}", fn(), w, hgt), encoding="utf-8")
            entry = {"x": x, "y": 0, "w": w, "h": hgt, "page": pid, "is_interactive": True, "title": f"{k[:4]} {title}"}
            if staff:
                entry["expand"] = "fill"
            boards[key] = entry
            order.append(key)
            written.append(key)
            seq.append(k[:4] if k in inv else f"{k[:4]} ({title.split('·')[-1].strip()})")
            ntext = note_text(k) if k in inv else VARIANT_NOTE[k]
            nid = f"n-{pid}-{k}".replace(".", "-")
            notes[nid] = {"x": x, "y": hgt + 48, "text": ntext, "page": pid, "w": max(360, min(w, 640)), "size": "s",
                          "fill": "gray" if k in inv else "blue"}
            maxh = max(maxh, hgt)
            x += w + 80
        notes[f"t-{pid}"] = {"x": 0, "y": -300, "text": ptitle, "kind": "title1", "page": pid, "maxW": max(1200, x - 80)}
        jid = ptitle[:4]
        jsteps = [s for s in steps if s["id"].startswith(jid + ".")]
        notes[f"s-{pid}"] = {"x": -520, "y": 0, "page": pid, "w": 440, "size": "s", "fill": "yellow" if False else "orange",
                             "text": "Step order on this page\n" + "\n".join(
                                 f'{s["id"]} → {", ".join(s["screens"])}  {md_plain(s["text"])}' for s in jsteps)
                             + "\n\nPlay: open the first screen and click through. Reference cards link to screens drawn on another page."}
    notes["t-map"] = {"x": 0, "y": -300, "text": "Isla screens v1 · journey map", "kind": "title1", "page": "map", "maxW": 1440}
    notes["t-solves"] = {"x": 0, "y": -300, "text": "What it solves: problems → screens → KPIs, and the moat", "kind": "title1", "page": "solves", "maxW": 1440}
    canvas = {
        "v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-01T17:45:00Z"},
        "title": "Isla screens v1",
        "launch": {"view": "canvas", "page": "map"},
        "pages": [{"id": "map", "name": "Journey map"}, {"id": "solves", "name": "What it solves"}]
                 + [{"id": pid, "name": pname} for pid, pname, _, _ in PAGES],
        "boards": boards, "order": order, "notes": notes, "designSystems": [],
    }
    (proj / "canvas.json").write_text(json.dumps(canvas, ensure_ascii=False, indent=1), encoding="utf-8")
    return written


if __name__ == "__main__":
    w = build()
    print(len(w), "artboards")
