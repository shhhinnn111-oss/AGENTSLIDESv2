"""Composition kit — original MoFA/Ex-TeN skin, 960 x 540 pt (13.333 x 7.5 in).

Keeps the geometry of the source decks:
  * dark-green rounded title band, centred white title
  * crest slot top-left, page badge (circle) top-right
  * glossy panel headers with drop shadow, pale bodies
  * dark-green takeaway bar with gold rule
  * bottom section-tab strip  -> doubles as the navigation bar
  * source line above the tabs

Renders to PDF/PNG here; the same primitives map 1:1 onto python-pptx shapes.
Internal links are registered in ``self.links`` and written on save.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import pymupdf

W, H = 960.0, 540.0

# ------------------------------------------------------------------ tokens
BAND = "#0A3B22"        # title band, page badge
BAND_LIGHT = "#14563C"
TAKE_FILL = "#0F3D24"
GOLD = "#C8A94B"
WHITE = "#FFFFFF"
INK = "#111111"
GREY = "#5A6570"
GREY_LIGHT = "#C9CDD2"
TAB_OFF = "#E8EBE8"
TAB_ON = "#0A3B22"
NAVY = "#1F3864"
RED = "#9E1B1B"
PALE_BLUE = "#E3EAF4"
PALE_RED = "#FAEDEA"
PALE_GREEN = "#E9F2EC"
RULE = "#C6D2CA"
SHADOW = "#D5D8DA"

FONT, FONT_B, FONT_I, FONT_BI = "helv", "hebo", "heit", "hebi"


def _font(bold: bool, italic: bool) -> str:
    return FONT_BI if bold and italic else FONT_B if bold else FONT_I if italic else FONT


def _c(color):
    if color is None:
        return None
    if isinstance(color, (tuple, list)):
        return tuple(color)
    h = color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def text_width(s: str, size: float, bold=False, italic=False) -> float:
    return pymupdf.get_text_length(s, fontname=_font(bold, italic), fontsize=size)


def wrap(s: str, width: float, size: float, bold=False, italic=False) -> list[str]:
    out, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if not cur or text_width(trial, size, bold, italic) <= width:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


@dataclass
class Rect4:
    x: float
    y: float
    w: float
    h: float


@dataclass
class Slide:
    doc: pymupdf.Document
    section: str = "ENV"
    page_no: int = 1
    page_total: int = 13
    links: list[tuple[Rect4, int]] = field(default_factory=list)
    overflow: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.doc.new_page(width=W, height=H)
        self.pno = self.doc.page_count - 1
        self.sections: list[str] = []

    @property
    def page(self):
        """Re-fetch by index: page objects are invalidated when pages are appended."""
        return self.doc[self.pno]

    # ------------------------------------------------------------ primitives
    def rect(self, x, y, w, h, fill=None, line=None, lw=0.9, radius=0.0,
             shadow=False, gloss=False, link: int | None = None, opacity=None):
        if shadow:
            sh = self.page.new_shape()
            shr = pymupdf.Rect(x + 2.2, y + 2.8, x + w + 2.2, y + h + 2.8)
            if radius:
                sh.draw_rect(shr, radius=min(radius / 100.0, 0.5))
            else:
                sh.draw_rect(shr)
            sh.finish(color=_c(SHADOW), fill=_c(SHADOW), width=0.6)
            sh.commit()
        shape = self.page.new_shape()
        r = pymupdf.Rect(x, y, x + w, y + h)
        if radius:
            shape.draw_rect(r, radius=min(radius / 100.0, 0.5))
        else:
            shape.draw_rect(r)
        shape.finish(color=_c(line), fill=_c(fill), width=lw,
                     fill_opacity=opacity if opacity is not None else 1)
        shape.commit()
        if gloss and fill:
            g = self.page.new_shape()
            g.draw_rect(pymupdf.Rect(x + 1, y + 1, x + w - 1, y + h * 0.42),
                        radius=(radius / 100.0) if radius else 0)
            g.finish(color=None, fill=_c("#FFFFFF"), fill_opacity=0.13)
            g.commit()
        if link is not None:
            self.links.append((Rect4(x, y, w, h), link))

    def rule(self, x1, y1, x2, y2, color=RULE, lw=1.0, dash=None):
        self.page.draw_line(pymupdf.Point(x1, y1), pymupdf.Point(x2, y2),
                            color=_c(color), width=lw, dashes=dash)

    def poly(self, points, fill=None, line=None, lw=0.9, link: int | None = None):
        shape = self.page.new_shape()
        shape.draw_polyline([pymupdf.Point(*p) for p in points] + [pymupdf.Point(*points[0])])
        shape.finish(color=_c(line or fill), fill=_c(fill), width=lw)
        shape.commit()
        if link is not None:
            xs, ys = [p[0] for p in points], [p[1] for p in points]
            self.links.append((Rect4(min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)), link))

    def image(self, path, x, y, w, h):
        self.page.insert_image(pymupdf.Rect(x, y, x + w, y + h), filename=path)

    def text(self, x, y, s, size=11, bold=False, italic=False, color=INK,
             align="left", w=None, link: int | None = None):
        width = text_width(s, size, bold, italic)
        if align == "center" and w:
            x = x + (w - width) / 2
        elif align == "right" and w:
            x = x + w - width
        self.page.insert_text(pymupdf.Point(x, y), s, fontname=_font(bold, italic),
                              fontsize=size, color=_c(color))
        if link is not None:
            self.links.append((Rect4(x - 1, y - size, width + 2, size * 1.35), link))
        return width

    def rich(self, x, y, w, runs, size=12.0, align="center"):
        """Centred line built from (text, colour, bold) runs."""
        total = sum(text_width(t, size, b, False) for t, _c_, b in runs)
        cx = x + (w - total) / 2 if align == "center" else x
        for t, col, b in runs:
            self.page.insert_text(pymupdf.Point(cx, y), t, fontname=_font(b, False),
                                  fontsize=size, color=_c(col))
            cx += text_width(t, size, b, False)

    def para(self, x, y, w, s, size=10, bold=False, italic=False, color=INK,
             leading=1.3, bullet=None, indent=10.0, max_lines=None):
        lines = wrap(s, w - (indent if bullet else 0), size, bold, italic)
        if max_lines:
            lines = lines[:max_lines]
        cy = y
        for i, line in enumerate(lines):
            if bullet and i == 0:
                self.page.insert_text(pymupdf.Point(x, cy + size * 0.85), bullet,
                                      fontname=FONT_B, fontsize=size, color=_c(color))
            self.page.insert_text(pymupdf.Point(x + (indent if bullet else 0),
                                                cy + size * 0.85), line,
                                  fontname=_font(bold, italic), fontsize=size,
                                  color=_c(color))
            cy += size * leading
        if cy > H - 64:
            self.overflow.append(s[:52])
        return cy - y

    # ------------------------------------------------------------ components
    def header(self, title: str, crest: str | None = None):
        if crest:
            self.image(crest, 14, 10, 42, 42)
        size = 21.0
        while text_width(title, size, True) > 600 and size > 12:
            size -= 0.5
        self.rect(148, 12, 648, 46, fill=BAND, line=BAND, lw=1.0, radius=10,
                  shadow=True, gloss=True)
        self.text(148, 12 + 30, title, size=size, bold=True, color=WHITE,
                  align="center", w=648)
        # page badge
        self.page.draw_circle(pymupdf.Point(910, 34), 25, color=_c(BAND), fill=_c(BAND),
                              width=1.0)
        self.text(885, 37, str(self.page_no), size=15, bold=True, color=WHITE,
                  align="center", w=50)
        self.text(885, 50, str(self.page_total), size=6.2, color="#CFE3D6",
                  align="center", w=50)
        return 72.0

    def panel(self, x, y, w, header, bullets, head_fill, body_fill, text_color,
              body_h=170.0, size=10.2, head_size=9.4):
        self.rect(x, y, w, 25, fill=head_fill, line=head_fill, lw=0.8, radius=6,
                  shadow=True, gloss=True)
        self.text(x, y + 17, header, size=head_size, bold=True, color=WHITE,
                  align="center", w=w)
        self.rect(x, y + 25, w, body_h, fill=body_fill, line=head_fill, lw=0.7,
                  shadow=True)
        cy = y + 41
        for b in bullets:
            cy += self.para(x + 12, cy, w - 24, b, size=size, color=text_color,
                            bullet="•", indent=9, leading=1.34) + 11
        return y + 25 + body_h

    def takeaway(self, runs, y=None):
        y = y if y is not None else 446
        self.rect(40, y, 880, 38, fill=TAKE_FILL, line=GOLD, lw=1.3, radius=14, shadow=True)
        self.rich(40, y + 24, 880, runs, size=12.5)

    def footer(self, source: str | None, tabs: list[tuple[str, int | None]] | None = None):
        self.text(40, 496, "Ex Tadbeer-e-Nau · Secretary Foreign Affairs · Dec 2026",
                  size=7.2, italic=True, color=GREY)
        if source:
            self.text(40, 507, f"Source: {source}", size=6.8, italic=True, color=GREY)
        tabs = tabs or []
        if not tabs:
            return
        n = len(tabs)
        tw, skew, gap = 140.0, 12.0, 2.0
        x0 = 40.0
        for i, (label, target) in enumerate(tabs):
            x = x0 + i * (tw + gap)
            on = label.split("—")[0].strip().upper().startswith(self.section)
            pts = [(x, 514), (x + tw, 514), (x + tw - skew, 528), (x + skew, 528)]
            self.poly(pts, fill=TAB_ON if on else TAB_OFF,
                      line=None if on else RULE, lw=0.5,
                      link=target if target is not None else None)
            self.text(x, 524, label, size=6.6, bold=on, color=WHITE if on else GREY, align="center", w=tw)


    # ------------------------------------------------------------ flow parts
    def box(self, x, y, w, h, title, lines=None, fill=BAND, fg=WHITE,
            sub=None, title_size=9.5, body_size=8.4, gloss=True, shadow=True,
            radius=6, align="left", pad=9.0, body_color=None, link=None):
        self.rect(x, y, w, h, fill=fill, line=fill, lw=0.8, radius=radius,
                  shadow=shadow, gloss=gloss, link=link)
        cy = y + 15
        if sub:
            self.text(x + (pad if align == "left" else 0), cy, sub.upper(),
                      size=6.6, bold=True, color=GOLD,
                      align=align, w=(w - 2 * pad) if align != "left" else None)
            cy += 10
        self.text(x + (pad if align == "left" else 0), cy + 2, title,
                  size=title_size, bold=True, color=fg,
                  align=align, w=(w - 2 * pad) if align != "left" else None)
        cy += title_size + 5
        for line in (lines or []):
            cy += self.para(x + pad, cy, w - 2 * pad, line, size=body_size,
                            color=body_color or fg, leading=1.26) + 3
        return y + h

    def arrow(self, x1, y1, x2, y2, color=BAND, lw=1.8, head=6.5):
        import math
        self.page.draw_line(pymupdf.Point(x1, y1), pymupdf.Point(x2, y2),
                            color=_c(color), width=lw)
        ang = math.atan2(y2 - y1, x2 - x1)
        pts = [(x2, y2),
               (x2 - head * math.cos(ang - 0.45), y2 - head * math.sin(ang - 0.45)),
               (x2 - head * math.cos(ang + 0.45), y2 - head * math.sin(ang + 0.45))]
        self.poly(pts, fill=color, line=color)

    def tri_down(self, x, y, w, h, fill, labels=None, color=WHITE):
        """Downward triangle (the source deck's 'navigation' motif)."""
        self.poly([(x, y), (x + w, y), (x + w / 2, y + h)], fill=fill, line=fill)
        if labels:
            for label, ly, size, bold in labels:
                self.text(x, ly, label, size=size, bold=bold, color=color,
                          align="center", w=w)

    def head_ribbon(self, x, y, w, h, title, fill=BAND, color=WHITE, size=9.2, radius=5):
        self.rect(x, y, w, h, fill=fill, line=fill, lw=0.8, radius=radius,
                  shadow=True, gloss=True)
        self.text(x, y + h - 6, title, size=size, bold=True, color=color, align="center", w=w)

    def decision(self, x, y, w, h, text, label="DECISION SOUGHT"):
        self.rect(x, y, w, h, fill=PALE_GREEN, line=RULE, lw=0.7, shadow=True)
        self.rect(x, y, 4.0, h, fill=GOLD)
        self.text(x + 12, y + 13, label, size=7.2, bold=True, color=GOLD)
        self.text(x + 12, y + 28, text, size=9.2, color=INK)


    def table(self, x, y, widths, rows, header=None, row_h=34.0, header_h=20.0,
              head_fill=BAND, head_color=WHITE, zebra=("#F4F7F5", WHITE),
              size=7.4, bold_cols=(0,), col_colors=None, tag_col=None, tag_colors=None,
              line=RULE):
        """Simple gridded table. rows: list of list of strings."""
        total_w = sum(widths)
        cy = y
        if header:
            self.rect(x, cy, total_w, header_h, fill=head_fill, line=head_fill, lw=0.6)
            cx = x
            for i, h in enumerate(header):
                self.text(cx + 6, cy + header_h - 6, h, size=6.8, bold=True,
                          color=head_color)
                cx += widths[i]
            cy += header_h
        for r, row in enumerate(rows):
            fill = zebra[r % 2] if zebra else WHITE
            self.rect(x, cy, total_w, row_h, fill=fill, line=line, lw=0.45)
            cx = x
            for i, cell in enumerate(row):
                if tag_col is not None and i == tag_col and tag_colors:
                    tag = cell.strip().upper()
                    col = tag_colors.get(tag, GREY)
                    self.rect(cx + 3, cy + row_h / 2 - 6, widths[i] - 6, 12, fill=col, line=col, lw=0.4)
                    self.text(cx + 3, cy + row_h / 2 + 2, tag, size=5.8, bold=True,
                              color=WHITE, align="center", w=widths[i] - 6)
                else:
                    bold = i in bold_cols
                    col = INK
                    if col_colors and i in col_colors:
                        col = col_colors[i]
                    lines = wrap(cell, widths[i] - 10, size, bold)
                    ty = cy + 10
                    for ln in lines[:3]:
                        self.text(cx + 6, ty, ln, size=size, bold=bold, color=col)
                        ty += size * 1.2
                cx += widths[i]
            cy += row_h
        return cy

    def chip(self, x, y, w, h, title, desc=None, fill=BAND, fg=WHITE, desc_color=None,
             size=8.0, radius=5, shadow=True, gloss=True, link=None):
        self.rect(x, y, w, h, fill=fill, line=fill, lw=0.7, radius=radius,
                  shadow=shadow, gloss=gloss, link=link)
        if desc:
            self.text(x + 8, y + 16, title, size=size, bold=True, color=fg)
            self.para(x + 8, y + 20, w - 16, desc, size=6.9,
                      color=desc_color or "#DCE9E0", leading=1.24)
        else:
            self.text(x + 8, y + h / 2 + 3, title, size=size, bold=True, color=fg)

    def sector_label(self, x, y, w, text, fill=BAND):
        self.rect(x, y, w, 16, fill=fill, line=fill, lw=0.5)
        self.text(x + 6, y + 11.5, text, size=6.8, bold=True, color=WHITE)

    # ------------------------------------------------------------ output
    def apply_links(self):
        for rect, target in self.links:
            if 0 <= target < len(self.doc):
                self.page.insert_link({
                    "kind": pymupdf.LINK_GOTO,
                    "from": pymupdf.Rect(rect.x, rect.y, rect.x + rect.w, rect.y + rect.h),
                    "page": target,
                    "to": pymupdf.Point(0, 0),
                })
        self.links.clear()

    def finish(self, pdf_path: str, png_path: str | None = None, dpi: int = 170):
        self.apply_links()
        if png_path:
            self.page.get_pixmap(dpi=dpi).save(png_path)
        self.doc.save(pdf_path, garbage=4, deflate=True)
        return self.overflow
