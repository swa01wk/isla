#!/usr/bin/env python3
"""Check UI traceability for Gate G2 (Stage 2b) and keep the R-xx -> screen table in UI_DESIGN.md in sync.

Usage:
  python3 -I docs/product/check_ui_trace.py          # check only; exit 1 on any problem
  python3 -I docs/product/check_ui_trace.py --write  # regenerate the R-xx -> screen table, then check

Checks:
  1. Every pilot R-xx in REQUIREMENTS.md maps to at least one screen, or is listed as having no screen with a reason.
  2. Every screen in the inventory has a purpose row with at least one R-xx, a valid prototype file name and a
     designed-state row; no unknown screen IDs are referenced anywhere.
  3. Every in-scope journey (J-01..J-05, J-08..J-11) has steps, and every step maps to known screens.
  4. The generated R-xx -> screen table matches the screen purpose tables.
Standard library only.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
REQ = ROOT / "docs/product/REQUIREMENTS.md"
UI = ROOT / "docs/product/UI_DESIGN.md"
IN_SCOPE_JOURNEYS = ["J-01", "J-02", "J-03", "J-04", "J-05", "J-08", "J-09", "J-10", "J-11"]  # J-11: CR-01
START, END = "<!-- trace:start -->", "<!-- trace:end -->"


def expand(text):
    """Expand 'R-31–R-40, R-44' into a sorted list of R numbers."""
    out = set()
    for a, b in re.findall(r"R-(\d+)(?:\s*[–-]\s*R-(\d+))?", text):
        lo = int(a)
        hi = int(b) if b else lo
        out.update(range(lo, hi + 1))
    return sorted(out)


def rows(section_text):
    for line in section_text.splitlines():
        if line.startswith("|") and not re.match(r"^\|[-\s|]+\|$", line):
            yield [c.strip() for c in line.strip().strip("|").split("|")]


def section(text, heading):
    m = re.search(rf"^#+ {re.escape(heading)}\s*$", text, re.M)
    if not m:
        raise SystemExit(f"heading not found: {heading}")
    level = len(text[m.start():].split(" ", 1)[0])
    rest = text[m.end():]
    n = re.search(rf"^#{{1,{level}}} ", rest, re.M)
    return rest[: n.start()] if n else rest


def requirements():
    text = REQ.read_text()
    reqs = {}
    for block in re.split(r"\n#### ", text)[1:]:
        head, _, body = block.partition("\n")
        m = re.match(r"R-(\d+) (.*)", head)
        if not m:
            continue
        meta = next((l for l in body.splitlines()[:6] if "Priority:" in l), "")
        pr = re.search(r"Priority: (\w+)", meta)
        rel = re.search(r"Release: ([^·]+)", meta)
        reqs[int(m.group(1))] = {
            "title": m.group(2).strip(),
            "priority": pr.group(1).replace("Won", "Won't") if pr else "",
            "release": rel.group(1).strip() if rel else "",
        }
    return reqs


def main():
    write = "--write" in sys.argv
    reqs = requirements()
    pilot = {n for n, r in reqs.items() if r["release"].startswith("Pilot")}
    text = UI.read_text()
    problems = []

    inventory = {}
    for r in rows(section(text, "Screen inventory")):
        if re.fullmatch(r"S-\d\d", r[0]):
            inventory[r[0]] = r
            fname = r[2].strip("`")
            if not re.fullmatch(rf"{r[0]}-[a-z0-9]+(?:-[a-z0-9]+)*\.html", fname):
                problems.append(f"{r[0]}: prototype file name '{fname}' does not follow S-xx-<name>.html")
    if not inventory:
        problems.append("no screens found in the inventory")

    purpose_text = section(text, "What each screen is for")
    screen_reqs = {}
    no_screen = {}
    for r in rows(purpose_text):
        if re.fullmatch(r"S-\d\d", r[0]) and len(r) >= 4:
            screen_reqs[r[0]] = expand(r[3])
        elif re.fullmatch(r"R-\d+", r[0]):
            no_screen[int(r[0][2:])] = r[2] if len(r) > 2 else ""
    for s in inventory:
        if s not in screen_reqs:
            problems.append(f"{s}: no row in 'What each screen is for'")
        elif not screen_reqs[s]:
            problems.append(f"{s}: lists no R-xx (nothing may be designed that no requirement asks for)")
    for s in screen_reqs:
        if s not in inventory:
            problems.append(f"{s}: purpose row for a screen not in the inventory")

    r_to_s = {}
    for s, rs in screen_reqs.items():
        for n in rs:
            r_to_s.setdefault(n, []).append(s)
            if n not in pilot:
                problems.append(f"{s}: maps R-{n:02d}, which is not a pilot requirement")
    for n in sorted(pilot):
        if n not in r_to_s and n not in no_screen:
            problems.append(f"R-{n:02d} ({reqs[n]['title']}) maps to no screen and is not listed as having none")
        if n in r_to_s and n in no_screen:
            problems.append(f"R-{n:02d} is listed both on a screen and as having no screen")

    steps = {}
    for r in rows(section(text, "Journey steps → screens")):
        if re.fullmatch(r"J-\d\d\.(?:b?\d+)", r[0]):
            steps[r[0]] = re.findall(r"S-\d\d", r[2])
            if not steps[r[0]]:
                problems.append(f"{r[0]}: step maps to no screen")
    for j in IN_SCOPE_JOURNEYS:
        if not any(k.startswith(j + ".") for k in steps):
            problems.append(f"{j}: in-scope journey has no steps mapped")
    used_in_steps = {s for v in steps.values() for s in v}

    states = {r[0] for r in rows(section(text, "State matrix by screen")) if re.fullmatch(r"S-\d\d", r[0])}
    for s in inventory:
        if s not in states:
            problems.append(f"{s}: no row in the state matrix")

    for s in sorted(set(re.findall(r"S-\d\d", text))):
        if s not in inventory:
            problems.append(f"{s}: referenced but not in the inventory")

    lines = ["| R-xx | Requirement | Priority | Screens |", "|---|---|---|---|"]
    for n in sorted(pilot):
        target = ", ".join(sorted(r_to_s.get(n, []))) or f"No screen: {no_screen.get(n, '?')}"
        lines.append(f"| R-{n:02d} | {reqs[n]['title']} | {reqs[n]['priority']} | {target} |")
    table = "\n".join(lines)
    current = text[text.index(START) + len(START): text.index(END)].strip()
    if write and current != table:
        text = text[: text.index(START) + len(START)] + "\n" + table + "\n" + text[text.index(END):]
        UI.write_text(text)
        current = table
    if current != table:
        problems.append("R-xx -> screen table is out of date (run with --write)")

    orphans = sorted(set(inventory) - used_in_steps)
    print(f"{len(inventory)} screens, {len(steps)} journey steps, {len(pilot)} pilot R-xx "
          f"({len(r_to_s)} on screens, {len(no_screen)} with no screen)")
    if orphans:
        print("screens reached outside the journey steps (settings, consoles): " + ", ".join(orphans))
    for p in problems:
        print("FAIL " + p)
    if problems:
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
