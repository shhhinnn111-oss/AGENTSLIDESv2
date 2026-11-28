"""Reusable deck components: maps, cards, KPI tiles, timelines, charts, banners."""
from __future__ import annotations

import math

import kpgeo
from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD, Scene, strip_markup

EMBLEM = str(kpgeo.ASSETS / "emblem_circle.png")

# label nudges (points) applied after projection, for crowded districts
LABEL_NUDGE = {
    "Peshawar": (6, 2), "Charsadda": (-9, -3), "Nowshera": (8, 4), "Mardan": (3, -6),
    "Swabi": (6, 3), "Malakand PA": (-8, 4), "Lower Dir": (-4, 6), "Upper Dir": (-2, -4),
    "Bajaur": (-8, -4), "Mohmand": (-6, 4), "Khyber": (2, 7), "Orakzai": (-2, -5),
    "Hangu": (-8, 3), "Karak": (6, 3), "Kohat": (4, -6), "Lakki Marwat": (-4, 4),
    "Bannu": (5, -5), "Tank": (-6, 4), "Dera Ismail Khan": (-2, 0),
    "Tor Ghar": (-8, 2), "Batagram": (6, 2), "Mansehra": (10, 2), "Abbottabad": (10, 4),
    "Haripur": (8, 0), "Shangla": (-2, 8), "Swat": (-2, 0), "Buner": (-4, -6),
    "Upper Chitral": (0, -2), "Lower Chitral": (2, 8), "Upper Kohistan": (-6, -6),
    "Lower Kohistan": (-10, 4), "Kolai Palas": (8, 6), "Kurram": (2, -4),
    "Upper SWD": (-6, 2), "Lower SWD": (-2, 8), "North Waziristan": (0, -2),
}

PROVINCE_PIN_OFFSET = {
    "chitral": (-2, -14), "malakand": (6, -2), "hazara": (8, 0),
    "central": (-6, 6), "bannu": (-10, -4), "dik": (0, 6),
}


# ------------------------------------------------------------------ map
def kp_map(sc, box, fill_fn, *, label_fn=None, labels=True, label_size=6.2,
           province_lines=True, district_lines=True, corridor=None, pins=None,
           anim=None, pin_anim=None, label_color=None, label_size_fn=None,
           frame=True, dim=(), label_filter=None, map_scale=1.0):
    """Draw the KP district map into `box` = (x, y, w, h).

    fill_fn(record) -> (fill, stroke, lw, dash)
    label_fn(record) -> str or None
    """
    x, y, w, h = box
    for rec in kpgeo.RECORDS:
        if rec["id"] in dim:
            continue
        fill, stroke, lw, dash = fill_fn(rec)
        polys, scale = kpgeo.project(rec["geom"], box)
        for rings in polys:
            outer = rings[0][0]
            if len(outer) < 3:
                continue
            if outer[0] != outer[-1]:
                outer = outer + [outer[0]]
            sc.poly(outer, fill=fill, line=stroke, lw=lw, anim=anim)
    if district_lines:
        for rec in kpgeo.RECORDS:
            polys, _ = kpgeo.project(rec["geom"], box)
            for rings in polys:
                outer = rings[0][0]
                if outer[0] != outer[-1]:
                    outer = outer + [outer[0]]
                hole = rings[1][0] if len(rings) > 1 else None
                if hole and hole[0] != hole[-1]:
                    hole = hole + [hole[0]]
                sc.poly(outer, fill=None, line="FFFFFF", lw=0.7,
                        hole=[hole] if hole else None)
    if province_lines:
        for pid, _n, _s in kpgeo.PROVINCES:
            polys, _ = kpgeo.project(kpgeo.province_geom(pid), box)
            for rings in polys:
                outer = rings[0][0]
                if outer[0] != outer[-1]:
                    outer = outer + [outer[0]]
                hole = rings[1][0] if len(rings) > 1 else None
                if hole and hole[0] != hole[-1]:
                    hole = hole + [hole[0]]
                sc.poly(outer, fill=None, line=C["green_deep"], lw=1.6,
                        hole=[hole] if hole else None)
    if labels:
        _labels(sc, box, label_fn, label_size, label_color, label_size_fn, label_filter, anim)
    if pins:
        for key, num, _colour in pins:
            geom = kpgeo.province_geom(key)
            cx, cy = kpgeo.centre(geom)
            px, py, _ = _to_pt(cx, cy, box)
            ox, oy = PROVINCE_PIN_OFFSET.get(key, (0, 0))
            r = 8.5
            sc.ellipse(px + ox - r, py + oy - r, 2 * r, 2 * r, fill=C["green_deep"],
                       line="FFFFFF", lw=1.4, anim=pin_anim)
            sc.text(px + ox - r, py + oy - r, 2 * r, 2 * r, str(num), size=8.5,
                    bold=True, color="FFFFFF", align="c", anchor="m", font=FONT_DATA)
    if corridor:
        for name, districts, colour, *_ in corridor:
            pts = []
            for d in districts:
                g = kpgeo.district_geom(d)
                if g.is_empty:
                    continue
                cx, cy = kpgeo.centre(g)
                px, py, _ = _to_pt(cx, cy, box)
                pts.append((px, py))
            for a, b in zip(pts, pts[1:]):
                sc.line(a[0], a[1], b[0], b[1], color=colour, lw=1.8, dash="dash",
                        arrow=True, anim=anim)
    return box


def _to_pt(lon, lat, box):
    tx, ty, scale = kpgeo.make_projection(box)
    return tx(lon), ty(lat), scale


# fill functions ----------------------------------------------------------
def fill_provinces(colours=None, stroke=C["green_deep"], lw=0.8):
    colours = colours or kpgeo.PROVINCE_COLOURS

    def fn(rec):
        return colours.get(rec["province"], C["grey_pale"]), stroke, lw, None
    return fn


def fill_tier(light=False):
    def fn(rec):
        tier = rec["data"][2] if rec["data"] else 3
        col = kpgeo.TIER_COLOURS[tier]
        return col, "FFFFFF", 0.6, None
    return fn


def fill_literacy():
    def fn(rec):
        lit = rec["data"][1] if rec["data"] else 40
        for lo, hi, col in kpgeo.LITERACY_BANDS:
            if lo <= lit < hi:
                return col, "FFFFFF", 0.6, None
        return C["grey_mid"], "FFFFFF", 0.6, None
    return fn


def fill_legacy():
    def fn(rec):
        leg = rec["data"][4] if rec["data"] else "Settled"
        return kpgeo.LEGACY_FILL[leg], "FFFFFF", 0.6, None
    return fn


def fill_one(colour, highlight=(), stroke="FFFFFF"):
    def fn(rec):
        base = colour if not highlight else C["grey_pale"]
        if rec["province"] in highlight or rec["parent"] in highlight or rec["id"] in highlight:
            base = colour
        return base, stroke, 0.6, None
    return fn


def fill_dim(keep=(), colour=C["green_soft"]):
    def fn(rec):
        if rec["province"] in keep or rec["parent"] in keep:
            return kpgeo.PROVINCE_COLOURS.get(rec["province"], colour), "FFFFFF", 0.6, None
        return "#DCDCDC", "FFFFFF", 0.6, None
    return fn


# ------------------------------------------------------------------ chrome bits
def brackets(sc, x, y, w, h, colour=None, size=10, lw=1.4, anim=None):
    colour = colour or C["green"]
    for (cx, cy, dx, dy) in [(x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)]:
        sc.line(cx, cy, cx + dx * size, cy, color=colour, lw=lw, arrow=False, anim=anim)
        sc.line(cx, cy, cx, cy + dy * size, color=colour, lw=lw, arrow=False, anim=anim)


def card(sc, x, y, w, h, title=None, body=None, *, fill=None, line=None, lw=1.0,
         title_color=None, title_size=10.5, body_size=8.8, radius=3, anim=None,
         link=None, bands=None, accent=None, shadow=True, title_font=FONT_HEAD,
         body_color=None, pad=8, caps=True):
    fill = fill or C["white"]
    sc.rect(x, y, w, h, fill=fill, line=line or C["grey_line"], lw=lw, radius=radius,
            shadow=shadow, anim=anim, link=link)
    if accent:
        sc.rect(x, y, 3.5, h, fill=accent, lw=0, anim=anim)
    ty = y + pad
    if title:
        th = 13 if title_size >= 10 else 12
        sc.text(x + (12 if accent else pad), ty - 1, w - pad * 2 - 4, th, title, size=title_size,
                bold=True, color=title_color or C["green_deep"], font=title_font,
                caps=caps, anim=anim)
        ty += th + 1
    if body:
        sc.text(x + (12 if accent else pad), ty, w - pad * 2 - 4, h - (ty - y) - pad, body,
                size=body_size, color=body_color or C["ink"], anim=anim, lh=1.02)
    if bands:
        for i, b in enumerate(bands):
            bar_h = (h - pad * 2) / len(bands) - 4
            sc.rect(x + pad + i * ((w - pad * 2) / len(bands)), y + pad, 3, bar_h, fill=b[0], lw=0)


def chip(sc, x, y, w, h, text, fill=None, color=None, size=8.5, bold=True, anim=None,
         link=None, radius=None, line=None, font=FONT_DATA, align="c"):
    sc.rect(x, y, w, h, fill=fill or C["green"], line=line, lw=0.8,
            radius=radius if radius is not None else h / 2, anim=anim, link=link)
    sc.text(x, y, w, h, text, size=size, bold=bold, color=color or C["white"], align=align,
            anchor="m", font=font, anim=anim)


def stat(sc, x, y, w, h, value, label, *, fill=None, value_color=None, label_color=None,
         line=None, value_size=21, label_size=7.6, anim=None, link=None, accent=None):
    sc.rect(x, y, w, h, fill=fill or C["white"], line=line or C["grey_line"], lw=0.8,
            shadow=True, anim=anim, link=link)
    if accent:
        sc.rect(x, y, w, 3, fill=accent, lw=0, anim=anim)
    sc.text(x + 4, y + (6 if accent else 4), w - 8, h * 0.52, value, size=value_size, bold=True,
            color=value_color or C["green"], align="c", anchor="b", font=FONT_HEAD, anim=anim)
    sc.text(x + 6, y + h * 0.55, w - 12, h * 0.42, label, size=label_size, color=label_color or C["grey"],
            align="c", anchor="t", font=FONT_DATA, anim=anim)


def banner(sc, x, y, w, h, text, *, fill=None, color=None, size=11, bold=True, align="c",
           anim=None, line=None, lw=0, italic=False, font=FONT_HEAD, radius=0, caps=False):
    sc.rect(x, y, w, h, fill=fill or C["green"], line=line, lw=lw, radius=radius, anim=anim)
    sc.text(x + 8, y, w - 16, h, text, size=size, bold=bold, italic=italic, color=color or C["white"],
            align=align, anchor="m", font=font, anim=anim, caps=caps)


def callout(sc, x, y, w, h, text, *, fill=None, size=9.2, color=None, anim=None, label=None,
            line=None, italic=True):
    fill = fill or C["maroon"]
    sc.rect(x, y, w, h, fill=fill, line=line, lw=0, radius=3, anim=anim)
    sc.text(x + 10, y + 5, w - 20, h - 10, text, size=size, color=color or C["white"],
            italic=italic, anim=anim, anchor="m", lh=1.0)
    if label:
        pass


def footnote(sc, text, y=513, x=26, w=760, size=7.0, color=None, anim=None):
    sc.text(x, y, w, 16, text, size=size, color=color or C["grey"], italic=True, anim=anim,
            font=FONT_BODY)


def legend(sc, x, y, items, *, sw=9, sh=7, gap=6, size=7.2, anim=None, vertical=False,
           rows=1, text_color=None, item_w=None):
    """items: [(colour, label)] laid out horizontally, wrapping every `rows`."""
    items = list(items)
    per_col = math.ceil(len(items) / rows) if rows > 1 else len(items)
    col_w = item_w or 999
    for i, item in enumerate(items):
        colour, label = item[0], item[1]
        r, c = (i % per_col, i // per_col) if rows > 1 else (0, i)
        ix = x + c * (col_w + gap)
        iy = y + r * (sh + gap)
        sc.rect(ix, iy, sw, sh, fill=colour, line="FFFFFF", lw=0.5, anim=anim)
        sc.text(ix + sw + 3, iy - 1.5, col_w - sw, sh + 2, label, size=size,
                color=text_color or C["ink"], anchor="m", anim=anim, font=FONT_DATA)


def corner_tag(sc, text, x=898, y=90, colour=None, size=7.5):
    sc.text(x, y, 56, 10, text, size=size, color=colour or C["grey"], align="r", anchor="m")


# ------------------------------------------------------------------ flows
def flow_row(sc, x, y, w, h, steps, *, colour=None, text_colour=None, gap=8, size=8.4,
             anim=None, numbered=True, fills=None):
    n = len(steps)
    bw = (w - gap * (n - 1)) / n
    for i, step in enumerate(steps):
        bx = x + i * (bw + gap)
        fill = (fills[i] if fills else (colour or C["green"]))
        sc.rect(bx, y, bw, h, fill=fill, line=None, radius=2, anim=anim)
        sc.text(bx + 6, y + 3, bw - 12, h - 6, step, size=size, color=text_colour or C["white"],
                align="c", anchor="m", anim=anim, lh=0.98)
        if i < n - 1:
            sc.line(bx + bw + 1, y + h / 2, bx + bw + gap - 2, y + h / 2,
                    color=colour or C["green"], lw=1.2, arrow=False, anim=anim)


def arrow_stack(sc, x, y, w, h, rows, *, anim=None):
    """rows: [(label, colour, text)] — downward chevrons."""
    for i, (label, colour, text) in enumerate(rows):
        yy = y + i * (h + 3)
        sc.chevron(x, yy, w, h, fill=colour, text=label, tsize=9.5, anim=anim)
        if text:
            sc.text(x + w + 8, yy, 260, h, text, size=8.6, anchor="m", anim=anim)


def timeline(sc, x, y, w, nodes, *, colour=None, size=7.4, anim=None, label_above=True,
             height=52, year_size=8.2, dot=3.2, line_y=None, alt=False):
    """nodes: [(year, label)] evenly spaced with dots and a spine."""
    colour = colour or C["green"]
    ly = line_y if line_y is not None else y + height * 0.55
    sc.line(x, ly, x + w, ly, color=colour, lw=1.4, arrow=False, anim=anim)
    step = w / max(1, len(nodes) - 1)
    for i, (year, label) in enumerate(nodes):
        cx = x + i * step
        sc.ellipse(cx - dot, ly - dot, dot * 2, dot * 2, fill=colour, line="FFFFFF", lw=1, anim=anim)
        if alt and i % 2:
            sc.text(cx - 28, ly + 5, 56, 20, label, size=size, align="c", anchor="t", anim=anim)
            sc.text(cx - 30, ly - 24, 60, 12, year, size=year_size, bold=True, color=colour,
                    align="c", anchor="b", anim=anim)
        else:
            sc.text(cx - 30, ly - 26, 60, 12, year, size=year_size, bold=True, color=colour,
                    align="c", anchor="b", anim=anim)
            sc.text(cx - 34, ly + 5, 68, 26, label, size=size, align="c", anchor="t", anim=anim)


# ------------------------------------------------------------------ charts
def bar_chart(sc, x, y, w, h, data, *, colour=None, label_color=None, size=7.0,
              value_size=7.4, gap=0.35, max_val=None, anim=None, axis=True, colours=None,
              horizontal=False, value_fmt="{:.0f}", label_w=None, show_values=True,
              baseline_color=None):
    """data: [(label, value)] simple vertical bars, or horizontal if asked."""
    max_val = max_val or max(v for _l, v in data) * 1.18
    colour = colour or C["green"]
    if horizontal:
        bh = h / len(data) - 4
        lw = label_w or 62
        for i, (label, val) in enumerate(data):
            by = y + i * (h / len(data))
            sc.text(x, by, lw - 4, bh, label, size=size, align="r", anchor="m", anim=anim,
                    font=FONT_DATA)
            bw = (w - lw) * val / max_val
            c = colours[i] if colours and i < len(colours) else colour
            sc.rect(x + lw, by + bh * 0.1, max(1, bw), bh * 0.8, fill=c, lw=0, anim=anim)
            if show_values:
                sc.text(x + lw + bw + 2, by, 40, bh, value_fmt.format(val), size=value_size,
                        bold=True, color=C["ink"], anchor="m", anim=anim, font=FONT_DATA)
    else:
        bw = (w / len(data)) * (1 - gap)
        if axis:
            sc.line(x, y + h, x + w, y + h, color=baseline_color or C["grey_line"], lw=0.8,
                    arrow=False, anim=anim)
        for i, (label, val) in enumerate(data):
            bx = x + (i + gap / 2) * (w / len(data))
            bh = h * val / max_val
            c = colours[i] if colours and i < len(colours) else colour
            sc.rect(bx, y + h - bh, bw, bh, fill=c, lw=0, anim=anim)
            if show_values:
                sc.text(bx - 12, y + h - bh - 11, bw + 24, 10, value_fmt.format(val),
                        size=value_size, bold=True, color=C["ink"], align="c", anchor="m",
                        anim=anim, font=FONT_DATA)
            sc.text(bx - 14, y + h + 3, bw + 28, 20, label, size=size, align="c", anchor="t",
                    anim=anim, font=FONT_DATA, color=label_color)


def line_chart(sc, x, y, w, h, series, *, colours=None, anim=None, axis=True, size=6.6,
               ymax=None, labels=None, fill_area=None, dots=2.2, lw=1.6):
    """series: [(name, [values])] with optional x labels."""
    colours = colours or [C["green"], C["maroon_mid"], C["navy"], C["amber"]]
    all_v = [v for _n, vals in series for v in vals]
    ymax = ymax or max(all_v) * 1.15
    n = max(len(v) for _n, v in series)
    if axis:
        sc.line(x, y + h, x + w, y + h, color=C["grey_line"], lw=0.8, arrow=False, anim=anim)
        sc.line(x, y, x, y + h, color=C["grey_line"], lw=0.8, arrow=False, anim=anim)
    for si, (name, vals) in enumerate(series):
        pts = []
        for i, v in enumerate(vals):
            px = x + (w * i / (n - 1) if n > 1 else w / 2)
            py = y + h - h * v / ymax
            pts.append((px, py))
        if fill_area and si == 0:
            sc.poly(pts + [(pts[-1][0], y + h), (pts[0][0], y + h)], fill=fill_area, lw=0, anim=anim)
        for a, b in zip(pts, pts[1:]):
            sc.line(a[0], a[1], b[0], b[1], color=colours[si % len(colours)], lw=lw,
                    arrow=False, anim=anim)
        for px, py in pts:
            sc.ellipse(px - dots, py - dots, dots * 2, dots * 2, fill=colours[si % len(colours)],
                       lw=0, anim=anim)
    if labels:
        for i, lab in enumerate(labels):
            px = x + (w * i / (len(labels) - 1) if len(labels) > 1 else w / 2)
            sc.text(px - 18, y + h + 3, 36, 10, lab, size=size, align="c", anchor="t", anim=anim,
                    font=FONT_DATA)


def donut(sc, x, y, size, pct, label, *, colour=None, ring=None, anim=None, sub=None,
          thickness=0.26, label_size=16):
    """Approximate donut with a wedge polygon ring."""
    import math as _m
    cx, cy, r = x + size / 2, y + size / 2, size / 2
    ring = ring or C["grey_pale"]
    sc.ellipse(x, y, size, size, fill=ring, lw=0, anim=anim)
    steps = max(6, int(72 * pct))
    pts = []
    for i in range(steps + 1):
        a = -_m.pi / 2 + 2 * _m.pi * pct * i / steps
        pts.append((cx + r * _m.cos(a), cy + r * _m.sin(a)))
    inner = []
    rr = r * (1 - thickness)
    for i in range(steps, -1, -1):
        a = -_m.pi / 2 + 2 * _m.pi * pct * i / steps
        inner.append((cx + rr * _m.cos(a), cy + rr * _m.sin(a)))
    if pct >= 0.999:
        sc.ellipse(x, y, size, size, fill=colour or C["green"], lw=0)
        sc.ellipse(x + size * thickness / 2, y + size * thickness / 2,
                   size * (1 - thickness), size * (1 - thickness), fill=ring, lw=0)
    else:
        sc.poly(pts + inner, fill=colour or C["green"], lw=0, anim=anim)
    sc.text(x, y + size / 2 - label_size * 0.75, size, label_size * 1.5, label, size=label_size,
            bold=True, color=colour or C["green"], align="c", anchor="m", font=FONT_HEAD, anim=anim)
    if sub:
        sc.text(x, y + size / 2 + label_size * 0.7, size, 12, sub, size=7, color=C["grey"],
                align="c", anchor="m", anim=anim)


def hud(sc, text, y=522, x=None, w=960, colour=None, size=8.2, align="c", bold=False, anim=None):
    sc.text(x if x is not None else 0, y, w, 16, text, size=size, bold=bold,
            color=colour or C["green_deep"], align=align, anchor="m", anim=anim, font=FONT_HEAD)


def corner_pill(sc, text, colour=None, x=770, y=506, w=170, h=15):
    chip(sc, x, y, w, h, text, fill=colour or C["green"], size=6.6)


def rule(sc, x, y, w, colour=None, lw=0.8, dash=None, anim=None):
    sc.line(x, y, x + w, y, color=colour or C["grey_line"], lw=lw, arrow=False, dash=dash, anim=anim)


def _overlap_area(a, b, pad=3):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    dx = min(ax + aw, bx + bw) - max(ax, bx)
    dy = min(ay + ah, by + bh) - max(ay, by)
    return dx * dy if dx > 0 and dy > 0 else 0


def _labels(sc, box, label_fn, label_size, label_color, label_size_fn, label_filter, anim):
    placed = []
    for rec in sorted(kpgeo.RECORDS, key=lambda r: -r["geom"].area):
        if label_filter and not label_filter(rec):
            continue
        lbl = (label_fn(rec) if label_fn else rec["label"])
        if not lbl:
            continue
        cx, cy = kpgeo.centre(rec["geom"])
        px, py, _s = _to_pt(cx, cy, box)
        size = label_size_fn(rec) if label_size_fn else label_size
        wpx = max(30, len(lbl) * size * 0.52 + 4)
        hpx = size * 1.25
        dx, dy = LABEL_NUDGE.get(rec["parent"], (0, 0)) if rec["parent"] in LABEL_NUDGE else (0, 0)
        best = None
        for ox, oy in [(0, 0), (0, -hpx * 0.9), (0, hpx * 0.9), (-wpx * 0.45, 0), (wpx * 0.45, 0),
                       (-wpx * 0.45, -hpx * 0.9), (wpx * 0.45, hpx * 0.9), (-wpx * 0.45, hpx * 0.9),
                       (wpx * 0.45, -hpx * 0.9), (0, -hpx * 1.8), (0, hpx * 1.8),
                       (0, -hpx * 2.7), (0, hpx * 2.7)]:
            rect = (px - wpx / 2 + dx + ox, py - hpx / 2 + dy + oy, wpx, hpx)
            score = sum(_overlap_area(rect, r) for r in placed)
            if best is None or score < best[0]:
                best = (score, rect)
            if score == 0:
                break
        rect = best[1]
        placed.append(rect)
        sc.text(rect[0], rect[1], rect[2], rect[3], lbl, size=size,
                color=label_color or "232323", align="c", anchor="m", font=FONT_DATA, anim=anim)


def image_map(sc, x, y, w, h, levels, top=None, bottom=None, animate_region=None):
    """Two-level group map: base polygons, then the selected level on top.

    levels[(n, districts)] draws region polygons split by rounded borders; falls
    back to the six-province map when no district list is supplied.
    """
    for n, districts in levels:
        geoms = [kpgeo.district_geom(d) for d in districts]
        from shapely.ops import unary_union
        g = unary_union([gg for gg in geoms if not gg.is_empty])
        polys, _ = kpgeo.project(g, (x, y, w, h))
        for rings in polys:
            outer = rings[0][0]
            if outer[0] != outer[-1]:
                outer = outer + [outer[0]]
            hole = rings[1][0] if len(rings) > 1 else None
            if hole and hole[0] != hole[-1]:
                hole = hole + [hole[0]]
            sc.poly(outer, fill=C["green_soft"], line=C["green_deep"], lw=1.2,
                    hole=[hole] if hole else None, anim=animate_region)


def table(sc, x, y, w, h, cols, rows, *, col_w=None, row_h=13, size=7.0, head_size=7.0,
          anim=None, cell_colors=None, align=None, head_fill=None, head_color="FFFFFF",
          first_col_bold=False, zebra=True, line=None):
    """Dense data table. `align` is a list or single string of 'l'/'c'/'r'."""
    if not rows:
        return
    col_w = col_w or [w / len(cols)] * len(cols)
    total = sum(col_w)
    col_w = [c * w / total for c in col_w]
    align = align or ["l"] * len(cols)
    if isinstance(align, str):
        align = [align] * len(cols)
    cell_colors = cell_colors or {}
    hh = row_h * 1.5
    sc.rect(x, y, w, hh, fill=head_fill or C["green"], lw=0, radius=2, anim=anim)
    cx = x
    for i, c in enumerate(cols):
        sc.text(cx + 4, y, col_w[i] - 7, hh, c, size=head_size, bold=True, color=head_color,
                align=align[i], anchor="m", font=FONT_DATA, anim=anim)
        cx += col_w[i]
    for r, row in enumerate(rows):
        ry = y + hh + r * row_h
        if zebra and r % 2:
            sc.rect(x, ry, w, row_h, fill=C["grey_pale"], lw=0, anim=anim)
        sc.line(x, ry + row_h, x + w, ry + row_h, color=line or C["grey_line"], lw=0.4, anim=anim)
        cx = x
        for i, cell in enumerate(row):
            colour = cell_colors.get((r, i))
            sc.text(cx + 4, ry, col_w[i] - 7, row_h, str(cell), size=size,
                    bold=(first_col_bold and i == 0) or colour is not None,
                    color=colour or (C["green_deep"] if first_col_bold and i == 0 else C["ink"]),
                    align=align[i], anchor="m", font=FONT_DATA, anim=anim)
            cx += col_w[i]
    return y + hh + len(rows) * row_h
