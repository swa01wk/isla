# Canvas v1 source

The script that generates the [Isla screens v1 canvas](https://claude.ai/artifact/7Mu1Cf8BnbxL64kMMUdrYw) (Stage 2c), including the CR-01 screens added on 2026-12-02 (S-48–S-52, 12 revised screens, J-11). Values come from [tokens.md](../tokens.md). The notes under each screen, the journey map and the "what it solves" page are built from [UI_DESIGN.md](../../product/UI_DESIGN.md) and [REQUIREMENTS.md](../../product/REQUIREMENTS.md), so they match those docs.

**The canvas is the reviewed copy.** Once the client comments or edits there, the canvas wins; this folder is a record of what was published, and its components are a starting point for the HTML prototypes (Screens step 3). Before publishing a change, rebuild the previous commit and compare file hashes with the live canvas: if they match, nobody edited it there and only the changed files need publishing (patch).

```sh
cd docs/design/canvas-v1
python3 build.py     # writes $CANVAS_OUT/project (default /tmp/isla-canvas-v1): canvas.json + 158 artboards;
                     # with Playwright + Chrome it renders each artboard and fits frame heights to the content
python3 lint.py      # tag balance and stray template holes
python3 -I ../check_canvas_sync.py $CANVAS_OUT   # canvas ↔ UI_DESIGN.md journey steps (pages, links, parity, Play, order)
```

| File | Holds |
|---|---|
| `lib.py` | Tokens, icons, phone primitives (buttons, fields, route list, fit labels, private panel, run panel), UI_DESIGN.md parsing |
| `data.py` | Synthetic Indiranagar data: invented venues and people |
| `overview.py` | Reference pages: journey map and "what it solves" tables |
| `journeys.py` | Start here page and the brief that opens each Mobile and Desktop journey page |
| `screens_a.py` – `screens_c.py` | Participant screens S-01–S-33 and state variants, 360 px |
| `chat.py` | CR-01 chat primitives: messages, Companion replies, compact run row, system messages, plan and proposal cards, memory chips, composer, the synthetic group conversation |
| `screens_d.py` | CR-01 screens S-48–S-52 and their states, plus the J-11 solo variants of S-10 and S-49, 360 px |
| `screens_staff.py` | Ops and research consoles S-34–S-47, wireframes |
| `desktop.py` | Desktop-browser (1280 px) layouts of S-01–S-33 and S-48–S-52: site header, workspace sidebar, two-column layouts, the conversation panel beside the plan (group chat, and the private Companion chat behind “Only you”) |
| `build.py` | Page layout, notes under each screen, `canvas.json` |
