# Canvas v1 source

The script that generated the first version of the [Isla screens v1 canvas](https://claude.ai/artifact/7Mu1Cf8BnbxL64kMMUdrYw) (Stage 2c). Values come from [tokens.md](../tokens.md). The notes under each screen, the journey map and the "what it solves" page are built from [UI_DESIGN.md](../../product/UI_DESIGN.md) and [REQUIREMENTS.md](../../product/REQUIREMENTS.md), so they match those docs.

**The canvas is the reviewed copy.** Once the client comments or edits there, the canvas wins; this folder is a record of v1, and its components are a starting point for the HTML prototypes (Screens step 3).

```sh
cd docs/design/canvas-v1
python3 build.py     # writes $CANVAS_OUT/project (default /tmp/isla-canvas-v1): canvas.json + 120 artboards;
                     # with Playwright + Chrome it renders each artboard and fits frame heights to the content
python3 lint.py      # tag balance and stray template holes
```

| File | Holds |
|---|---|
| `lib.py` | Tokens, icons, phone primitives (buttons, fields, route list, fit labels, private panel, run panel), UI_DESIGN.md parsing |
| `data.py` | Synthetic Indiranagar data: invented venues and people |
| `overview.py` | Reference pages: journey map and "what it solves" tables |
| `journeys.py` | Start here page and the brief that opens each Mobile and Desktop journey page |
| `screens_a.py` – `screens_c.py` | Participant screens S-01–S-33 and state variants, 360 px |
| `screens_staff.py` | Ops and research consoles S-34–S-47, wireframes |
| `desktop.py` | Desktop-browser (1280 px) layouts of S-01–S-33: site header, workspace sidebar, two-column layouts |
| `build.py` | Page layout, notes under each screen, `canvas.json` |
