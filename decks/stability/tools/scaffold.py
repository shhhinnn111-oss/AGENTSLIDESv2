"""Shared slide scaffolding for the Stability Plan deck."""
from __future__ import annotations

import kit
import kpgeo
from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD, Scene, chrome

FOOT = "NSP · NSWC 27 · STABILITY PLAN FOR KP"


def slide(title, section, page, *, dark=False, band=True, foot=FOOT, title_w=760,
          emblem=kit.EMBLEM, hub=True):
    sc = Scene(title=title, section=section, page=page, dark=dark, foot=foot)
    top = chrome(sc, title=title, section=section, page=page, foot=foot if band else None,
                 emblem=emblem, band=band, title_w=title_w)
    if hub and page is not None:
        back_pill(sc)
    return sc, top


def back_pill(sc, key="hub", y=74):
    """Return-to-campaign-plan control, as on every strand slide in Sir M's deck."""
    kit.chip(sc, 806, y, 132, 16, "← STABILITY PLAN", fill=C["cream"], color=C["green_deep"],
             size=6.4, line=C["green"], link=key)


def linked_cards(sc, items, *, x, y, w, h, gap=8, cols=3, anim=None, fill=None,
                 num_colour=None):
    """items: [(key, number, title, body)] — clickable cards."""
    rows = (len(items) + cols - 1) // cols
    cw = (w - gap * (cols - 1)) / cols
    ch = (h - gap * (rows - 1)) / rows
    for i, (key, num, title, body) in enumerate(items):
        r, c = divmod(i, cols)
        cx = x + c * (cw + gap)
        cy = y + r * (ch + gap)
        sc.rect(cx, cy, cw, ch, fill=fill or C["white"], line=C["grey_line"], lw=0.9,
                radius=4, shadow=True, link=key, anim=anim)
        sc.rect(cx, cy, cw, 3, fill=num_colour or C["green"], lw=0, link=key, anim=anim)
        sc.text(cx + 8, cy + 8, 34, 16, num, size=13, bold=True, color=num_colour or C["gold"],
                font=FONT_HEAD, link=key, anim=anim)
        sc.text(cx + 30, cy + 7, cw - 36, 18, title, size=10.2, bold=True, color=C["green_deep"],
                font=FONT_HEAD, link=key, anim=anim, lh=0.98)
        sc.text(cx + 8, cy + 30, cw - 16, ch - 36, body, size=8.4, font=FONT_BODY,
                link=key, anim=anim, lh=1.01)
        kit.chip(sc, cx + cw - 42, cy + ch - 15, 34, 10, "open ›", fill=C["green_pale"],
                 color=C["green"], size=5.8, link=key, anim=anim)


def section_divider(sc, part, title, blurb, items, *, accent=None, anim=None):
    """Full-bleed dark divider used as an optical break between parts."""
    accent = accent or C["gold"]
    sc.rect(0, 0, 960, 540, fill=C["green_deep"], lw=0)
    sc.image(kit.EMBLEM, 32, 26, 64, 64)
    sc.text(120, 30, 700, 20, part, size=12, bold=True, color=accent, font=FONT_HEAD)
    sc.text(120, 50, 760, 62, title, size=31, bold=True, color=C["white"], font=FONT_HEAD,
            anchor="t", lh=0.98, space_after=0)
    sc.rect(120, 118, 90, 3, fill=accent, lw=0)
    sc.text(120, 136, 470, 80, blurb, size=10.5, color="D8E4D5", italic=True, lh=1.10)
    for i, (label, sub) in enumerate(items):
        y = 250 + i * 46
        sc.rect(120, y, 6, 36, fill=accent if i == 0 else C["green_mid"], lw=0, anim=anim)
        sc.text(136, y - 2, 420, 18, label, size=11.5, bold=True, color=C["white"],
                font=FONT_HEAD, anim=anim)
        sc.text(136, y + 16, 430, 20, sub, size=8.4, color="BFD2BC", anim=anim)
    # return to the master campaign-plan slide
    kit.chip(sc, 792, 506, 146, 17, "← STABILITY PLAN", fill="FFFFFF", color=C["green_deep"],
             size=6.4, line=C["green_soft"], link="hub")
    # right-hand ghost map
    kit.kp_map(sc, (556, 96, 372, 400), kit.fill_dim(keep=()), labels=False,
               district_lines=False, province_lines=True, label_size=5.5)
    if anim is None:
        sc.group()
