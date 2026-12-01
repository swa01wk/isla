#!/usr/bin/env python3
"""Fail while the privacy notice still has unfilled placeholders (RUNBOOK A8, the participant-data gate).

Usage: python3 -I docs/product/check_notice.py
Checks the notice and consent wording in PRIVACY_NOTICE.md, from the "Isla privacy notice" heading
to "Questions for counsel". `{author}` is a run-time variable filled by the app and is allowed.
Standard library only.
"""
import pathlib
import re
import sys

NOTICE = pathlib.Path(__file__).resolve().parent / "PRIVACY_NOTICE.md"
RUNTIME_VARIABLES = {"author"}


def main():
    text = NOTICE.read_text()
    start = text.index("## Isla privacy notice")
    end = text.index("## Questions for counsel")
    body = text[start:end]
    found = sorted({m for m in re.findall(r"\{([A-Za-z][A-Za-z ]*)\}", body) if m not in RUNTIME_VARIABLES})
    if found:
        print("Notice not ready: fill " + ", ".join("{" + f + "}" for f in found))
        sys.exit(1)
    print("OK: no placeholders left in the notice")


if __name__ == "__main__":
    main()
