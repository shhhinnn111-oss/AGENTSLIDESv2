"""Scene model for the Stability Plan deck.

One description, two backends:
  * render_pptx  -> native PowerPoint shapes, text, hyperlinks, entrance animation
  * render_png   -> pixel preview used for visual QA (no LibreOffice in this box)

Coordinates are points on a 960 x 540 canvas (13.333 x 7.5 in).
"""
from __future__ import annotations

import math
import pathlib
import re

from PIL import Image, ImageDraw, ImageFont

# ------------------------------------------------------------------ palette
C = {
    "green":      "2D5B3A",
    "green_mid":  "3E6B4A",
    "green_deep": "1E3F28",
    "green_pale": "E9F0E9",
    "green_soft": "CDDDCB",
    "maroon":     "6B1F1F",
    "maroon_mid": "8C2F39",
    "maroon_pale": "F5E7E7",
    "navy":       "1F3864",
    "slate":      "2F4A5A",
    "slate_pale": "E6EAEE",
    "gold":       "C9A227",
    "gold_pale":  "F7EFD6",
    "amber":      "D68910",
    "cream":      "F7F4EC",
    "paper":      "FBFAF6",
    "grey":       "6E7377",
    "grey_mid":   "9AA0A6",
    "grey_line":  "C9CCCE",
    "grey_pale":  "EFEFEC",
    "ink":        "1F2328",
    "white":      "FFFFFF",
    "black":      "000000",
    "yellow":     "FFF200",
}

FONT_HEAD = "Candara"
FONT_BODY = "Calibri"
FONT_DATA = "Arial"

# Preview fonts (DejaVu is wider than Candara/Calibri, so the preview is the
# conservative case: text that fits in preview fits in PowerPoint).
_DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
_DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_DEJAVU_I = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"


import os

_FONT_CACHE = {}


def _font(size, bold=False, italic=False):
    """Preview font. DejaVu lacks an oblique file here, so italic falls back to regular."""
    size = max(4, int(round(size)))
    key = (size, bold)
    f = _FONT_CACHE.get(key)
    if f is None:
        path = _DEJAVU_B if bold else _DEJAVU
        if italic and os.path.exists(_DEJAVU_I):
            path = _DEJAVU_I
        try:
            f = ImageFont.truetype(path, size)
        except OSError:
            f = ImageFont.load_default()
        _FONT_CACHE[key] = f
    return f


# ------------------------------------------------------------------ markup
TAG_RE = re.compile(r"\[\[(/?)(b|h|g|m|w|y|k|i|u|n|z)\]\]")
STYLE_MAP = {
    "b": ("bold", True), "i": ("italic", True), "u": ("underline", True), "z": ("split", True),
    "h": ("hl", True), "g": ("color", C["green"]), "m": ("color", C["maroon_mid"]),
    "w": ("color", C["white"]), "y": ("color", C["gold"]), "k": ("color", C["ink"]),
    "n": ("color", None),
}


SPACING_CHARS = set("—–→≥")


def _spacing_offsets(line, size_px):
    """Per-character extra advance so em dashes and arrows do not collide with words."""
    out = []
    for word, _style in line:
        extra = [size_px * 0.16 if ch in SPACING_CHARS else 0.0 for ch in word]
        out.append(extra)
    return out


def parse_runs(text):
    """Turn markup into [(text, style-dict)] honouring simple open/close tags.

    A zero-width space starts a new run at the same position, so a highlight can
    start mid-word (the yellow marker effect used in the source deck).
    """
    text = text.replace("\u200b", "[[z]]")
    runs = []
    stack = {}
    pos = 0
    for m in TAG_RE.finditer(text):
        if m.start() > pos:
            runs.append((text[pos:m.start()], dict(stack)))
        closing, tag = m.group(1) == "/", m.group(2)
        key, val = STYLE_MAP[tag]
        if closing:
            stack.pop(key, None)
        else:
            stack[key] = val if val is not None else C["ink"]
        pos = m.end()
    if pos < len(text):
        runs.append((text[pos:], dict(stack)))
    return [(t, s) for t, s in runs if t]


def strip_markup(text):
    return TAG_RE.sub("", text)


# ------------------------------------------------------------------ scene
class Scene:
    def __init__(self, title="", dark=False, page=None, section="", foot=""):
        self.items = []
        self.title = title
        self.section = section
        self.dark = dark
        self.page = page
        self.foot = foot
        self.notes = ""
        self.anim = 0
        self.chrome_bottom = True

    # -- primitives ------------------------------------------------------
    def add(self, **kw):
        self.items.append(kw)
        return kw

    def rect(self, x, y, w, h, fill=None, line=None, lw=1.0, dash=None,
             radius=0, shadow=False, link=None, anim=None, alpha=None, name=None):
        return self.add(kind="rect", x=x, y=y, w=w, h=h, fill=fill, line=line, lw=lw,
                        dash=dash, radius=radius, shadow=shadow, link=link, anim=anim,
                        alpha=alpha, name=name)

    def chevron(self, x, y, w, h, fill=None, line=None, lw=1.0, text=None, tsize=11,
                tcolor="FFFFFF", bold=True, link=None, anim=None, point=0.22,
                name=None, align="c", font=FONT_HEAD, caps=False):
        return self.add(kind="chevron", x=x, y=y, w=w, h=h, fill=fill, line=line, lw=lw,
                        text=text, tsize=tsize, tcolor=tcolor, bold=bold, link=link,
                        anim=anim, point=point, name=name, align=align, font=font, caps=caps)

    def pentagon(self, x, y, w, h, fill=None, line=None, lw=1.0, text=None, tsize=12,
                 tcolor="FFFFFF", bold=True, anim=None, link=None, name=None):
        return self.add(kind="pentagon", x=x, y=y, w=w, h=h, fill=fill, line=line, lw=lw,
                        text=text, tsize=tsize, tcolor=tcolor, bold=bold, anim=anim,
                        link=link, name=name)

    def ellipse(self, x, y, w, h, fill=None, line=None, lw=1.0, anim=None, link=None,
                shadow=False, name=None, dash=None):
        return self.add(kind="ellipse", x=x, y=y, w=w, h=h, fill=fill, line=line, lw=lw,
                        anim=anim, link=link, shadow=shadow, name=name, dash=dash)

    def line(self, x1, y1, x2, y2, color=None, lw=1.0, dash=None, arrow=True,
             anim=None, name=None, head=False):
        return self.add(kind="line", x1=x1, y1=y1, x2=x2, y2=y2, fill=color or C["grey"],
                        lw=lw, dash=dash, arrow=arrow, anim=anim, name=name, head=head)

    def poly(self, pts, fill=None, line=None, lw=1.0, anim=None, link=None, name=None,
             close=True, arrow=False, hole=None):
        return self.add(kind="poly", pts=pts, fill=fill, line=line, lw=lw, anim=anim,
                        link=link, name=name, close=close, arrow=arrow, hole=hole)

    def text(self, x, y, w, h, t, size=12, color=None, bold=False, italic=False,
             font=FONT_BODY, align="l", anchor="t", lh=1.05, caps=False, anim=None,
             link=None, name=None, space_after=3, bullet=False, margin=0):
        return self.add(kind="text", x=x, y=y, w=w, h=h, t=t, size=size,
                        color=color or C["ink"], bold=bold, italic=italic, font=font,
                        align=align, anchor=anchor, lh=lh, caps=caps, anim=anim,
                        link=link, name=name, space_after=space_after, bullet=bullet,
                        margin=margin)

    def image(self, path, x, y, w=None, h=None, anim=None, name=None, link=None):
        return self.add(kind="image", path=str(path), x=x, y=y, w=w, h=h, anim=anim,
                        name=name, link=link)

    def table(self, x, y, w, h, cols, rows, col_w=None, head_fill=None, head_color="FFFFFF",
              size=8.5, head_size=8.5, row_h=None, zebra=True, align=None, anim=None,
              head_bold=True, line=None, first_col_bold=False, cell_fills=None,
              cell_colors=None):
        return self.add(kind="table", x=x, y=y, w=w, h=h, cols=cols, rows=rows,
                        col_w=col_w, head_fill=head_fill or C["green"], head_color=head_color,
                        size=size, head_size=head_size, row_h=row_h, zebra=zebra,
                        align=align or (["l"] + ["c"] * (len(cols) - 1)), anim=anim,
                        head_bold=head_bold, line=line or C["grey_line"],
                        first_col_bold=first_col_bold, cell_fills=cell_fills,
                        cell_colors=cell_colors)

    # -- helpers ---------------------------------------------------------
    def group(self):
        self.anim += 1
        return self.anim

    def note(self, text):
        self.notes = text

    def bounds_of(self, item):
        if item["kind"] == "line":
            return (min(item["x1"], item["x2"]), min(item["y1"], item["y2"]),
                    abs(item["x2"] - item["x1"]), abs(item["y2"] - item["y1"]))
        return (item.get("x", 0), item.get("y", 0), item.get("w", 0), item.get("h", 0))


# ------------------------------------------------------------------ chrome
def chrome(sc, title=None, section=None, page=None, foot=None, emblem=None,
           title_w=760, title_x=78, band=True, top=12):
    """Standard slide furniture: emblem, band, title plate, page badge, footer."""
    title = title if title is not None else sc.title
    section = section if section is not None else sc.section
    page = page if page is not None else sc.page
    foot = foot if foot is not None else sc.foot

    # band first, so the title plate always sits on top of it
    if band and section:
        sc.rect(0, 72, 960, 20, fill=C["green"], lw=0)
        sc.text(24, 72, 480, 20, section, size=9.4, bold=True, color=C["white"],
                align="l", anchor="m")
        if foot:
            sc.text(508, 72, 292, 20, foot, size=6.6, color="CFE0CF", align="r", anchor="m")

    if emblem and pathlib.Path(emblem).exists():
        sc.image(emblem, 16, 10, 46, 46)

    if title:
        size = 17 if len(title) <= 56 else (15.2 if len(title) <= 70 else 13.6)
        sc.rect(title_x, top, title_w, 46, fill=C["white"], line=C["grey_line"],
                lw=0.75, radius=8, shadow=True)
        sc.rect(title_x + 10, top + 6, 3.5, 34, fill=C["green"], lw=0)
        sc.text(title_x + 20, top, title_w - 30, 46, title, size=size, bold=True,
                color="2B2B2B", font=FONT_HEAD, align="c", anchor="m", caps=True,
                space_after=0)

    if page is not None:
        poly_badge(sc, 892, 8, 52, 50, str(page))
    return 72 + (20 if band and section else 0)


def poly_badge(sc, x, y, w, h, label, fill=None):
    sc.poly([(x, y), (x + w - 8, y), (x + w, y + h / 2), (x + w - 8, y + h), (x, y + h)],
            fill=fill or C["green"], lw=0)
    sc.text(x, y, w - 4, h, label, size=13, bold=True, color=C["white"], align="c",
            anchor="m", font=FONT_HEAD)


# ------------------------------------------------------------------ PNG backend
class PngRenderer:
    def __init__(self, scale=2.0):
        self.s = scale
        self.W, self.H = int(960 * scale), int(540 * scale)

    def px(self, v):
        return v * self.s

    def render(self, sc):
        img = Image.new("RGB", (self.W, self.H), "#" + (C["green_deep"] if sc.dark else C["paper"]))
        if not sc.dark:
            self._paper(img)
        d = ImageDraw.Draw(img, "RGBA")
        for it in sc.items:
            getattr(self, "_" + it["kind"])(d, img, it)
        return img

    def _paper(self, img):
        d = ImageDraw.Draw(img, "RGBA")
        # very light woven texture, like the printed paper of the source deck
        step = int(8 * self.s)
        for y in range(0, self.H, step):
            d.line([(0, y), (self.W, y)], fill=(0, 0, 0, 4), width=1)
        for x in range(0, self.W, step):
            d.line([(x, 0), (x, self.H)], fill=(0, 0, 0, 3), width=1)

    # -- text helpers ----------------------------------------------------
    def _wrap(self, runs, width, size, base_bold, base_italic):
        """Split styled runs into lines of [(word, style)] fitting `width` px."""
        words = []  # (word, style, space_before)
        for text, style in runs:
            parts = re.split(r"(\s+)", text)
            for part in parts:
                if not part:
                    continue
                if part.isspace():
                    continue
                words.append((part, style))
        lines, line, cur = [], [], 0.0
        space_w = self.px(size) * 0.28
        for word, style in words:
            f = _font(self.px(size), style.get("bold", base_bold), style.get("italic", base_italic))
            w = f.getlength(word)
            add = w + (space_w if line else 0)
            if line and cur + add > width:
                lines.append(line)
                line, cur = [(word, style)], w
            else:
                line.append((word, style))
                cur += add
        if line:
            lines.append(line)
        return lines

    def _draw_runs(self, d, x, y, w, h, it, color, size, bold, italic, align, anchor,
                   lh, caps, bullet, margin):
        t = it["t"]
        if caps:
            t = t.upper()
        paras = t.split("\n")
        size_px = self.px(size)
        line_h = size_px * 1.22 * lh
        rendered = []
        for pi, para in enumerate(paras):
            pb = bullet and pi > 0
            if bullet and pi == 0:
                pb = True
            prefix = "•  " if pb else ""
            runs = parse_runs(prefix + para) if para else [("", {})]
            if pb:
                indent = self.px(9)
            else:
                indent = 0
            lines = self._wrap(runs, self.px(w) - indent - self.px(margin) * 2, size, bold, italic)
            rendered.append((lines, indent))
        total = sum(len(l[0]) for l in rendered) * line_h + it.get("space_after", 3) * self.s * 0.3 * (len(paras) - 1)
        ty = self.px(y)
        if anchor == "m":
            ty += (self.px(h) - total) / 2
        elif anchor == "b":
            ty += self.px(h) - total
        ty += self.px(margin)
        for pi, (lines, indent) in enumerate(rendered):
            for line in lines:
                widths, extras_line = [], []
                for (word, style), extras in zip(line, _spacing_offsets(line, size_px)):
                    f = _font(size_px, style.get("bold", bold), style.get("italic", italic))
                    widths.append(f.getlength(word) + sum(extras))
                    extras_line.append(extras)
                space_w = size_px * 0.28
                lw = sum(widths) + space_w * (len(line) - 1)
                if align == "c":
                    tx = self.px(x) + (self.px(w) - lw) / 2
                elif align == "r":
                    tx = self.px(x) + self.px(w) - lw - self.px(margin)
                else:
                    tx = self.px(x) + indent + self.px(margin)
                for (word, style), wd, extras in zip(line, widths, extras_line):
                    col = style.get("color") or color
                    f = _font(size_px, style.get("bold", bold), style.get("italic", italic))
                    if style.get("hl"):
                        pad = size_px * 0.10
                        d.rectangle([tx - pad, ty + size_px * 0.06, tx + wd + pad,
                                     ty + size_px * 1.16], fill="#FFF200")
                    cx = tx
                    for ch, ex in zip(word, extras):
                        d.text((cx, ty), ch, font=f, fill="#" + col)
                        cx += f.getlength(ch) + ex
                    if style.get("underline"):
                        d.line([(tx, ty + size_px * 1.12), (cx, ty + size_px * 1.12)],
                               fill="#" + col, width=max(1, int(size_px * 0.06)))
                    tx = cx + space_w
                ty += line_h
            ty += it.get("space_after", 3) * self.s * 0.3

    # -- shapes ----------------------------------------------------------
    def _fill(self, it, key="fill"):
        c = it.get(key)
        if not c:
            return None
        if isinstance(c, tuple):
            return c
        c = str(c)
        return c if c.startswith("#") else "#" + c

    def _rect_points(self, x, y, w, h, r):
        x, y, w, h, r = self.px(x), self.px(y), self.px(w), self.px(h), self.px(r)
        return [x, y, x + w, y + h], min(r, min(w, h) / 2)

    def _rect(self, d, img, it):
        (x0, y0, x1, y1), r = self._rect_points(it["x"], it["y"], it["w"], it["h"], it.get("radius") or 0)
        box = [(x0 + 1, y0 + 2), (x1 + 1, y1 + 3)]
        if it.get("shadow"):
            d.rounded_rectangle(box, radius=r, fill=(0, 0, 0, 26))
        d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=self._fill(it),
                            outline=self._fill(it, "line") or None,
                            width=max(1, int(self.px(it.get("lw") or 1.0)) if it.get("line") else 0))
        if it.get("text"):
            self._text(d, img, {**it, "kind": "text"})

    def _ellipse(self, d, img, it):
        x0, y0 = self.px(it["x"]), self.px(it["y"])
        x1, y1 = x0 + self.px(it["w"]), y0 + self.px(it["h"])
        d.ellipse([x0, y0, x1, y1], fill=self._fill(it), outline=self._fill(it, "line"),
                  width=max(1, int(self.px(it.get("lw") or 1.0))))
        if it.get("text"):
            self._text(d, img, {**it, "kind": "text"})

    def _chevron(self, d, img, it):
        x, y, w, h = it["x"], it["y"], it["w"], it["h"]
        p = it.get("point", 0.22) * h
        pts = [(x, y), (x + w - p, y), (x + w, y + h / 2), (x + w - p, y + h), (x, y + h), (x + p, y + h / 2)]
        pts = [(self.px(a), self.px(b)) for a, b in pts]
        d.polygon(pts, fill=self._fill(it), outline=self._fill(it, "line"))
        if it.get("text"):
            self._text(d, img, {**it, "kind": "text", "x": x + p * 0.7, "w": w - p * 1.4})

    def _pentagon(self, d, img, it):
        x, y, w, h = it["x"], it["y"], it["w"], it["h"]
        pts = [(x, y), (x + w - 6, y), (x + w, y + h / 2), (x + w - 6, y + h), (x, y + h)]
        d.polygon([(self.px(a), self.px(b)) for a, b in pts], fill=self._fill(it),
                  outline=self._fill(it, "line"))
        if it.get("text"):
            self._text(d, img, {**it, "kind": "text"})

    def _poly(self, d, img, it):
        pts = [(self.px(a), self.px(b)) for a, b in it["pts"]]
        if it.get("arrow") and len(pts) > 1:
            self._arrow(d, pts[-2], pts[-1], self._fill(it), it.get("lw", 1.5))
        fill = self._fill(it)
        line = self._fill(it, "line") if it.get("line") else None
        if it.get("hole") and fill and all(h and len(h) > 2 for h in it["hole"]):
            mask = Image.new("1", img.size, 0)
            md = ImageDraw.Draw(mask)
            md.polygon(pts, fill=1)
            for hole in it["hole"]:
                if len(hole) > 2:
                    md.polygon([(self.px(a), self.px(b)) for a, b in hole], fill=0)
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(layer).polygon(pts, fill=fill)
            img.paste(layer, (0, 0), Image.composite(layer.split()[3], Image.new("L", img.size, 0), mask))
            if line:
                d.line(pts + [pts[0]], fill=line, width=max(1, int(self.px(it.get("lw") or 1.0))))
            return
        d.polygon(pts, fill=fill, outline=line)
        if it.get("text"):
            self._text(d, img, {**it, "kind": "text"})

    def _arrow(self, d, p0, p1, color, lw):
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        size = self.px(5.5) + (lw or 1.0) * self.px(0.6)
        a1 = (p1[0] - size * math.cos(ang - 0.42), p1[1] - size * math.sin(ang - 0.42))
        a2 = (p1[0] - size * math.cos(ang + 0.42), p1[1] - size * math.sin(ang + 0.42))
        d.polygon([p1, a1, a2], fill=color)

    def _line(self, d, img, it):
        p0 = (self.px(it["x1"]), self.px(it["y1"]))
        p1 = (self.px(it["x2"]), self.px(it["y2"]))
        wdt = max(1, int(self.px(it.get("lw") or 1.0)))
        col = self._fill(it)
        if it.get("dash"):
            self._dash(d, p0, p1, col, wdt, it["dash"])
        else:
            d.line([p0, p1], fill=col, width=wdt)
        if it.get("arrow"):
            self._arrow(d, p0, p1, col, it.get("lw", 1.0))
        if it.get("head"):
            self._arrow(d, p1, p0, col, it.get("lw", 1.0))

    def _dash(self, d, p0, p1, col, wdt, style):
        total = math.dist(p0, p1)
        if total == 0:
            return
        on, off = (10, 6) if style in (None, "dash") else (3, 4)
        t = 0.0
        while t < total:
            a = (p0[0] + (p1[0] - p0[0]) * t / total, p0[1] + (p1[1] - p0[1]) * t / total)
            t2 = min(total, t + on)
            b = (p0[0] + (p1[0] - p0[0]) * t2 / total, p0[1] + (p1[1] - p0[1]) * t2 / total)
            d.line([a, b], fill=col, width=wdt)
            t += on + off

    def _image(self, d, img, it):
        p = pathlib.Path(it["path"])
        if not p.exists():
            d.rectangle([self.px(it["x"]), self.px(it["y"]),
                         self.px(it["x"] + (it.get("w") or 100)), self.px(it["y"] + (it.get("h") or 60))],
                        outline="#CC0000", width=2)
            d.text((self.px(it["x"]) + 4, self.px(it["y"]) + 4), f"MISSING {p.name}", fill="#CC0000",
                   font=_font(self.px(8)))
            return
        im = Image.open(p).convert("RGBA")
        w = it.get("w") or im.width / self.s
        h = it.get("h") or im.height / self.s
        im = im.resize((max(1, int(self.px(w))), max(1, int(self.px(h)))), Image.LANCZOS)
        img.paste(im, (int(self.px(it["x"])), int(self.px(it["y"]))), im)

    def _text(self, d, img, it):
        self._draw_runs(d, it["x"], it["y"], it["w"], it["h"], it, it.get("color", C["ink"]),
                        it.get("size", 12), it.get("bold", False), it.get("italic", False),
                        it.get("align", "l"), it.get("anchor", "t"), it.get("lh", 1.05),
                        it.get("caps", False), it.get("bullet", False), it.get("margin", 0))

    def _table(self, d, img, it):
        x, y, w = it["x"], it["y"], it["w"]
        ncols = len(it["cols"])
        cw = it.get("col_w") or [w / ncols] * ncols
        scale = w / sum(cw)
        cw = [c * scale for c in cw]
        row_h = it.get("row_h") or (14 if it["head_size"] < 10 else 18)
        hh = row_h * 1.15
        # header
        cx = x
        for i, col in enumerate(it["cols"]):
            d.rectangle([self.px(cx), self.px(y), self.px(cx + cw[i]), self.px(y + hh)],
                        fill="#" + it["head_fill"], outline="#" + it["line"], width=1)
            self._draw_runs(d, cx + 2, y, cw[i] - 4, hh, {"t": col, "space_after": 0},
                            it["head_color"], it["head_size"], it["head_bold"], False,
                            it["align"][i], "m", 1.0, False, False, 1)
            cx += cw[i]
        ry = y + hh
        for r, row in enumerate(it["rows"]):
            fill = "#" + (it.get("zebra") and C["grey_pale"] or C["white"]) if r % 2 else "#FFFFFF"
            if it.get("cell_fills") and it["cell_fills"].get((r, 0)):
                pass
            cx = x
            for i, cell in enumerate(row):
                cellfill = fill
                if it.get("cell_fills") and (r, i) in it["cell_fills"]:
                    cellfill = "#" + it["cell_fills"][(r, i)]
                d.rectangle([self.px(cx), self.px(ry), self.px(cx + cw[i]), self.px(ry + row_h)],
                            fill=cellfill, outline="#" + it["line"], width=1)
                color = it.get("cell_colors", {}).get((r, i), C["ink"]) if it.get("cell_colors") else C["ink"]
                bold = it["first_col_bold"] and i == 0
                self._draw_runs(d, cx + 2, ry, cw[i] - 4, row_h,
                                {"t": str(cell), "space_after": 0}, color, it["size"], bold,
                                False, it["align"][i], "m", 1.0, False, False, 1)
                cx += cw[i]
            ry += row_h

    def save(self, sc, path):
        img = self.render(sc)
        pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True)
        img.save(path)
        return img
