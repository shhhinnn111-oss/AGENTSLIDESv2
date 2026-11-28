# STABILITY PLAN FOR KP — deck source

A 72-slide 16:9 deck built for NSWC 27, `960 × 540` pt canvas, rendered twice from one
scene graph: PNG previews (`preview/`) and a native `.pptx` with internal hyperlinks and
sequential entrance animations.

## Build

```bash
cd decks/stability
python3 tools/build.py            # PNG previews only  -> preview/sNN.png + index.json
python3 tools/build.py --pptx     # also writes "Stability Plan for KP.pptx"
python3 tools/build.py --only 34  # single slide while iterating
```

Requires `pillow`, `shapely`, `python-pptx`.

## Layout of the source

| Path | Purpose |
| --- | --- |
| `tools/scene.py` | Scene primitives (rect, poly, text, line, chevron, image), inline markup, `chrome()` branding, `PngRenderer` |
| `tools/pptx_backend.py` | `PptxRenderer` (1 pt = 12 700 EMU), `apply_links()`, `apply_animations()` |
| `tools/kpgeo.py` | 34 district records, district→six-province plan, legacy regimes, threat tiers, six corridors, projection helpers |
| `tools/kit.py` | Reusable components: `kp_map`, `bar_chart`, `line_chart`, `timeline`, `stat`, `card`, `table`, `legend`, `callout`, `footnote` |
| `tools/scaffold.py` | `slide()` chrome + return pill, `linked_cards()`, `section_divider()` |
| `tools/part1.py` … `part7.py` | The seven parts, each exporting `build(add)` |
| `tools/build.py` | Assembles the parts, resolves the hub link keys, renders PNGs and the PPTX |
| `assets/` | Emblem crop, OCHA boundary GeoJSON |

## Structure

| Slides | Part |
| --- | --- |
| 1–12 | Part I — the premise: KP is not one problem, 2021–26, the six regions |
| 13–22 | Part II — why it persists: the void, 2014 vs 2026, the emergency, the threat, the money, the trend to 2035 |
| 23–32 | Part III — three lenses, 34 districts, 14 options, convergence, **the recommendation** (Option 14 sequencing → Option 10 six provinces, gated) |
| 33–40 | Part IV — **the master campaign-plan slide (34)**, the frame, WoG, NIFTAC, Article 146 cell / NMD, the options strand |
| 41–49 | Part V — six regional campaigns and their sequencing |
| 50–64 | Part VI — delivery: 94-point index, twelve exit benchmarks, Rs 1 049 Bn, justice, police, land, illicit finance, CVE, narrative, force design, Afghanistan, risk, first 100 days, 2032 |
| 65–72 | Appendices — CI compliance matrix (every instruction → slide number), fiscal, district, milestone and source annexes, close |

## Conventions

- Every content slide carries the `← STABILITY PLAN` pill top-right; the master slide (34)
  links out to each strand with the same keys (`hub`, `frame`, `loe1`…`loe6`, `prov`,
  `region`, `delivery`) resolved in `tools/build.py`.
- `[[h]]…[[/h]]` marks a sentence fragment for the yellow highlighter; `[[m]]…[[/m]]` for
  maroon emphasis; `[[g]]`, `[[w]]` for green/white inline emphasis.
- Every slide sets `anim=` on its items, grouping them into click-by-click builds.
- Estimates are labelled in the footnote of the slide where they appear.
