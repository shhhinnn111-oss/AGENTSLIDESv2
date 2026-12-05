# brief/ — Ex Tadbeer-e-Nau: Foreign Secretary's brief (working folder)

| File | Purpose |
|---|---|
| `00_PLAN.md` | Architecture, narrative spine, master-deck map, backup map, navigation scheme, **data-currency register**, build sequence, open decisions |
| `probe_perception.png` | **Format probe** — master slide 2 (Perception) in the locked **original dark-green skin**. Structure preserved from dump p. 70; tab strip doubles as navigation |
| `probe_perception.pdf` | Same, vector |
| `probe_perception.py` | Generator for the probe |
| `kit.py` | Composition kit: design tokens + primitives (rect, chevron, para, panel, takeaway) on a 960×540 pt canvas — the same coordinate space as the 16:9 PPTX output |
| `assets/pak_locator.png` | Locator crop carried over from the source deck (placeholder; to be replaced with a clean map) |

Build order: kit → sections A–B → C–D → E → F–G → hub + link wiring + QA.
Outputs: `.pptx` (navigable primary) + `.pdf` twin + source register.
