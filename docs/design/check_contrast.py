#!/usr/bin/env python3
"""Check that every pair in tokens.md 'Contrast pairs' meets its WCAG minimum.

Usage: python3 -I docs/design/check_contrast.py
"""
import pathlib
import re
import sys

TOKENS = pathlib.Path(__file__).with_name("tokens.md")


def luminance(hex_colour):
    h = hex_colour.lstrip("#")
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    channels = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def ratio(a, b):
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def main():
    text = TOKENS.read_text(encoding="utf-8")
    colours = dict(re.findall(r"^\| `([a-z-]+)` \| `(#[0-9A-Fa-f]{6})` \|", text, re.M))
    pairs_section = text.split("### Contrast pairs", 1)[1].split("\n## ", 1)[0]
    pairs = re.findall(r"^\| `([a-z-]+)` \| `([a-z-]+)` \| ([0-9.]+) \|", pairs_section, re.M)
    if not colours or not pairs:
        print("FAIL: could not read the colour or contrast tables")
        return 1
    failures = 0
    for fg, bg, minimum in pairs:
        if fg not in colours or bg not in colours:
            print(f"FAIL: unknown token in pair {fg} / {bg}")
            failures += 1
            continue
        r = ratio(colours[fg], colours[bg])
        ok = r >= float(minimum)
        failures += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {fg:16} on {bg:15} {r:5.2f}:1 (min {minimum})")
    print(f"{len(pairs)} pairs, {len(colours)} colours, {failures} failing")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
