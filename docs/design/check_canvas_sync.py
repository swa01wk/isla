"""Check that the screens canvas is in sync with the journeys in UI_DESIGN.md.

Reads a canvas build (the folder `docs/design/canvas-v1/build.py` writes, holding `project/canvas.json` and the
`.dc.html` artboards) and UI_DESIGN.md, and checks, for every in-scope journey and both devices:

1. Steps → frames: every screen a journey step names is drawn on that journey's page, or drawn on another page
   and linked from this page's brief (reported as "linked"); never missing.
2. Links: every link between artboards resolves to an artboard of the canvas, and mobile frames link to mobile
   frames, desktop frames to desktop frames (staff consoles are desktop only).
3. Parity: every participant screen on a mobile page also has a desktop frame on the matching desktop page.
4. Click-through: for each pair of consecutive main-flow steps, some frame of the first step links to a frame of
   the next (directly, or through one state frame of the same screen), so Play follows the journey.
5. Order: frames on a page follow the order of the first step that uses them (state frames follow their screen).

Usage: python3 -I docs/design/check_canvas_sync.py [canvas build folder]   (default: $CANVAS_OUT or /tmp/isla-canvas-v1)
Exit code 1 if any check in 1–3 fails; 4 and 5 are reported as warnings.
"""
import json
import os
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("CANVAS_OUT", "/tmp/isla-canvas-v1"))
PROJ = OUT / "project"
STAFF = {f"S-{i}" for i in range(34, 48)}
# Main-flow steps where the person or the time changes, so no in-app link joins them (reached by a link, prompt or inbox)
HANDOFF = {
    "J-01.5": "creator → reader: the reader opens the creator's link",
    "J-02.2": "organizer → guest: the guest opens the invite from the group chat",
    "J-03.5": "after the outing: the outcome prompt (inbox or email) opens S-23",
    "J-04.5": "author → second organizer: they find the guide (S-02) and its tried version",
    "J-04.7": "after the second group's outing: the outcome prompt opens S-23",
    "J-09.3": "reporter → operator: the case appears in the moderation queue",
    "J-09.5": "a new report by a member (CR-01)",
    "J-09.6": "member → operator: the message case appears in the moderation queue",
}


def steps_from_ui():
    t = (REPO / "docs/product/UI_DESIGN.md").read_text(encoding="utf-8")
    sec = t.split("### Journey steps → screens", 1)[1].split("## Screens", 1)[0]
    out = []
    for line in sec.splitlines():
        m = re.match(r"^\| (J-\d\d)\.([b\d]+) \| (.+?) \| (.+?) \| (.+?) \|$", line)
        if m:
            out.append(dict(j=m.group(1), id=f"{m.group(1)}.{m.group(2)}", branch=m.group(2).startswith("b"),
                            text=m.group(3), screens=re.findall(r"S-\d\d", m.group(4))))
    return out


def main():
    canvas = json.loads((PROJ / "canvas.json").read_text(encoding="utf-8"))
    boards = canvas["boards"]
    files = {p.name for p in PROJ.glob("*.dc.html")}
    sid = lambda f: (re.match(r"S-\d\d", f) or [None])[0]
    links = {f: re.findall(r'href="([^"#]+\.dc\.html)"', (PROJ / f).read_text(encoding="utf-8")) for f in files}
    pages = {}
    for f, b in boards.items():
        pages.setdefault(b.get("page"), []).append(f)
    for pg in pages.values():
        pg.sort(key=lambda f: (boards[f]["y"], boards[f]["x"]))
    steps = steps_from_ui()
    fails, warns = [], []

    # 2. links resolve and stay on their device
    for f, hs in sorted(links.items()):
        desk = f.endswith("-desktop.dc.html") or (sid(f) in STAFF) or f.startswith("Brief-desktop")
        for h in hs:
            if h not in files:
                fails.append(f"link: {f} → {h} (no such artboard)")
            elif sid(f) and sid(h) and not (sid(h) in STAFF or sid(f) in STAFF):
                if desk != h.endswith("-desktop.dc.html"):
                    fails.append(f"link: {f} → {h} (crosses devices)")

    report = []
    for pid, pg in sorted(pages.items()):
        m = re.match(r"([md])-j(\d\d)$", pid or "")
        if not m:
            continue
        device, jid = ("mobile" if m.group(1) == "m" else "desktop"), f"J-{m.group(2)}"
        frames = [f for f in pg if not f.startswith("Brief-")]
        brief = next(f for f in pg if f.startswith("Brief-"))
        on_page = {sid(f) for f in frames}
        linked = {sid(h) for h in links[brief]}
        js = [s for s in steps if s["j"] == jid]
        here = linked_only = 0
        for s in js:
            for x in s["screens"]:
                if device == "mobile" and x in STAFF:
                    continue
                if x in on_page:
                    here += 1
                elif x in linked:
                    linked_only += 1
                else:
                    fails.append(f"step: {s['id']} {x} not drawn on {pid} and not linked from its brief")
        # 3. parity
        if device == "mobile":
            dpg = pages.get(f"d-j{m.group(2)}", [])
            for f in frames:
                d = f.replace(".dc.html", "-desktop.dc.html")
                if d not in dpg and "mobile only" not in boards[f].get("title", ""):
                    fails.append(f"parity: {f} on {pid} has no desktop frame on d-j{m.group(2)}")
        # 4. click-through along the main flow
        main_ = [s for s in js if not s["branch"]]
        by_sid = {}
        for f in frames:
            by_sid.setdefault(sid(f), []).append(f)

        def reach(a_frames, b_sid, hops=2):
            """Within `hops` clicks from any frame of the step, through any artboard (Play crosses pages too)."""
            front, seen = set(a_frames), set(a_frames)
            for _ in range(hops):
                nxt = set()
                for f in front:
                    for h in links.get(f, []):
                        if sid(h) == b_sid:
                            return True
                        if h not in seen:
                            nxt.add(h)
                seen |= nxt
                front = nxt
            return False

        for a, b in zip(main_, main_[1:]):
            a_fr = [f for x in a["screens"] for f in by_sid.get(x, [])]
            if not a_fr or set(a["screens"]) & set(b["screens"]):
                continue
            if b["id"] in HANDOFF:
                continue
            if not any(reach(a_fr, x) for x in b["screens"]):
                warns.append(f"play: {pid} {a['id']} ({', '.join(a['screens'])}) → {b['id']} ({', '.join(b['screens'])}): no link within 2 clicks")
        # 5. order
        first = {}
        for i, s in enumerate(js):
            for x in s["screens"]:
                first.setdefault(x, i)
        seq, last = [], -1
        for f in frames:  # a frame on no step of this journey keeps its neighbour's place
            last = first.get(sid(f), last)
            seq.append(last)
        for i in range(1, len(seq)):
            if seq[i] < seq[i - 1]:
                warns.append(f"order: {pid} {frames[i]} (first used at step {js[seq[i]]['id']}) comes after a later step's frame")
        report.append(f"{pid:7} {len(frames):3} frames · step screens drawn here {here}, linked {linked_only}")

    print("\n".join(report))
    print("Handoffs (no in-app link expected): " + "; ".join(f"{k} {v}" for k, v in HANDOFF.items()))
    for w in warns:
        print("WARN", w)
    for f in fails:
        print("FAIL", f)
    print(f"{len(fails)} failures, {len(warns)} warnings")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
