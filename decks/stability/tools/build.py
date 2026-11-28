"""Build the deck: renders preview PNGs and the .pptx from the same scene list."""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import part1  # noqa: E402
from scene import PngRenderer, Scene  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", type=int, nargs="*", help="render only these slide numbers")
    ap.add_argument("--pptx", action="store_true", help="also write the pptx")
    ap.add_argument("--scale", type=float, default=1.6)
    args = ap.parse_args()

    scenes = []

    def add(fn):
        sc = Scene()
        out = fn(sc)
        scenes.append(out if out is not None else sc)

    part1.build(add)

    mods = []
    for name in ("part2", "part3", "part4", "part5", "part6", "part7"):
        try:
            mods.append(__import__(name))
        except ModuleNotFoundError:
            pass
    for m in mods:
        m.build(add)

    png_dir = OUT / "preview"
    png_dir.mkdir(exist_ok=True)
    renderer = PngRenderer(scale=args.scale)
    wanted = set(args.only) if args.only else None
    for i, sc in enumerate(scenes, start=1):
        if wanted and i not in wanted:
            continue
        if not sc.items:
            raise SystemExit(f"slide {i} has no items - scene was not captured")
        renderer.save(sc, png_dir / f"s{i:02d}.png")

    # link registry: page -> index, plus the nav keys used by slides
    links = {}
    for i, sc in enumerate(scenes, start=1):
        if sc.page:
            links[str(sc.page)] = i - 1

    # named strand keys used by the master slide and the return pills
    STRANDS = {
        "hub": "STABILITY PLAN FOR KP",
        "frame": "THE FRAME — FIVE RULES THAT BIND EVERY STRAND",
        "loe1": "FORCE REDESIGN — SUB-PROVINCIAL FORMATIONS AND THE TWELVE MoPS",
        "loe2": "THE EXIT — TWELVE DISTRICTS, ONE BENCHMARK EACH",
        "loe3": "JUSTICE FIRST — BECAUSE EVERY OTHER REFORM DEPENDS ON IT",
        "loe4": "LAND, PROPERTY AND CREDIT — THE QUIETEST INSTRUMENT IN THE PLAN",
        "loe5": "EDUCATION AND CVE — THE ONLY INSTRUMENT THAT WORKS IN TWENTY YEARS",
        "loe6": "THE MONEY — Rs 1,049 Bn OVER FIVE YEARS, AND WHERE IT COMES FROM",
        "prov": "PROVINCIAL OPTIONS STRAND — CONVERGE, THEN CONSTITUTE",
        "region": "THE ANATOMY OF A REGIONAL CAMPAIGN",
        "delivery": "THE KP STABILITY INDEX — 94 POINTS, FEDERAL TO DISTRICT",
    }
    for key, title in STRANDS.items():
        for i, sc in enumerate(scenes, start=1):
            if (sc.title or "").strip().upper() == title.upper():
                links[key] = i - 1
                break
        else:
            print(f"warning: no slide titled {title!r} for key {key}")
    (OUT / "preview" / "index.json").write_text(json.dumps(
        {"count": len(scenes), "pages": links}, indent=1))
    print(f"rendered {len(scenes)} slides -> {png_dir}")

    if args.pptx:
        from pptx_backend import PptxRenderer
        prs = PptxRenderer()
        for sc in scenes:
            prs.add(sc)
        # resolve links against either page numbers or named keys supplied by slides
        prs.save(OUT / "Stability Plan for KP.pptx", targets=links)
        print("wrote pptx")


if __name__ == "__main__":
    main()
