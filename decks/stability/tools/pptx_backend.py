"""PPTX backend: native shapes, styled runs, internal hyperlinks, entrance animation."""
from __future__ import annotations

import math
import pathlib
from xml.sax.saxutils import escape

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD, parse_runs, strip_markup

EMU_PER_PT = 12700
NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
ALIGN = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT, "j": PP_ALIGN.JUSTIFY}
ANCHOR = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}


def _rgb(hexstr):
    hexstr = hexstr.lstrip("#")
    return RGBColor.from_string(hexstr.upper())


def _no_line(shape):
    shape.line.fill.background()


def _set_alpha(fill_el, alpha_pct):
    srgb = fill_el.find(qn("a:srgbClr"))
    if srgb is None:
        return
    a = etree.SubElement(srgb, qn("a:alpha"))
    a.set("val", str(int(alpha_pct * 100000)))


class PptxRenderer:
    def __init__(self, theme_fonts=True):
        self.prs = Presentation()
        self.prs.slide_width = Emu(960 * EMU_PER_PT)
        self.prs.slide_height = Emu(540 * EMU_PER_PT)
        self.blank = self.prs.slide_layouts[6]
        self.slides = []            # (slide, scene)
        self.animations = []        # list per slide of [(shape_id, anim_group)]
        self.links = []             # (slide_index, shape, target_key)
        self._theme_fonts()

    # ------------------------------------------------------------------ theme
    def _theme_fonts(self):
        master = self.prs.slide_masters[0]
        theme_part = master.part.part_related_by(
            "http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme")
        xml = theme_part.blob.decode("utf-8")
        xml = xml.replace('typeface="Calibri"', f'typeface="{FONT_BODY}"', 1)
        xml = xml.replace('typeface="Calibri Light"', f'typeface="{FONT_HEAD}"', 1)
        theme_part._blob = xml.encode("utf-8")

    # ------------------------------------------------------------------ slide
    def add(self, sc):
        slide = self.prs.slides.add_slide(self.blank)
        idx = len(self.slides)
        anims = []
        for it in sc.items:
            shape = self._shape(slide, it)
            if shape is None:
                continue
            if it.get("link"):
                self.links.append((idx, shape, it["link"]))
            if it.get("anim"):
                anims.append((shape.shape_id, int(it["anim"])))
        self.slides.append((slide, sc))
        self.animations.append(anims)
        if sc.notes:
            slide.notes_slide.notes_text_frame.text = sc.notes
        return slide

    # ------------------------------------------------------------------ shapes
    def _shape(self, slide, it):
        kind = it["kind"]
        if kind == "rect":
            shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if it.get("radius") else
                                         MSO_SHAPE.RECTANGLE,
                                         Emu(int(it["x"] * EMU_PER_PT)), Emu(int(it["y"] * EMU_PER_PT)),
                                         Emu(int(it["w"] * EMU_PER_PT)), Emu(int(it["h"] * EMU_PER_PT)))
            if it.get("radius"):
                rad = min(it["radius"] / min(it["w"], it["h"]), 0.5)
                shp.adjustments[0] = rad
            self._style(shp, it)
            if it.get("shadow"):
                self._shadow(shp)
            else:
                self._no_shadow(shp)
            if it.get("text"):
                self._fill_text(shp, it)
            return shp
        if kind == "ellipse":
            shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, Emu(int(it["x"] * EMU_PER_PT)),
                                         Emu(int(it["y"] * EMU_PER_PT)),
                                         Emu(int(it["w"] * EMU_PER_PT)), Emu(int(it["h"] * EMU_PER_PT)))
            self._style(shp, it)
            self._no_shadow(shp)
            if it.get("text"):
                self._fill_text(shp, it)
            return shp
        if kind == "chevron":
            shp = slide.shapes.add_shape(MSO_SHAPE.CHEVRON, Emu(int(it["x"] * EMU_PER_PT)),
                                         Emu(int(it["y"] * EMU_PER_PT)),
                                         Emu(int(it["w"] * EMU_PER_PT)), Emu(int(it["h"] * EMU_PER_PT)))
            shp.adjustments[0] = it.get("point", 0.22)
            self._style(shp, it)
            self._no_shadow(shp)
            if it.get("text"):
                self._fill_text(shp, it)
            return shp
        if kind == "pentagon":
            shp = slide.shapes.add_shape(MSO_SHAPE.HOME_PLATE, Emu(int(it["x"] * EMU_PER_PT)),
                                         Emu(int(it["y"] * EMU_PER_PT)),
                                         Emu(int(it["w"] * EMU_PER_PT)), Emu(int(it["h"] * EMU_PER_PT)))
            self._style(shp, it)
            self._no_shadow(shp)
            if it.get("text"):
                self._fill_text(shp, it)
            return shp
        if kind == "line":
            shp = slide.shapes.add_connector(1, Emu(int(it["x1"] * EMU_PER_PT)),
                                             Emu(int(it["y1"] * EMU_PER_PT)),
                                             Emu(int(it["x2"] * EMU_PER_PT)),
                                             Emu(int(it["y2"] * EMU_PER_PT)))
            shp.line.color.rgb = _rgb(it.get("fill") or C["grey"])
            shp.line.width = Pt(it.get("lw", 1.0))
            ln = shp.line._get_or_add_ln()
            if it.get("dash"):
                d = etree.SubElement(ln, qn("a:prstDash"))
                d.set("val", "dash" if it["dash"] == "dash" else "sysDot")
            if it.get("arrow"):
                tail = etree.SubElement(ln, qn("a:headEnd"))
                tail.set("type", "triangle")
                tail.set("w", "med")
                tail.set("len", "med")
            if it.get("head"):
                hd = etree.SubElement(ln, qn("a:tailEnd"))
                hd.set("type", "triangle")
            return shp
        if kind in ("poly", "text", "table", "image"):
            return getattr(self, "_" + kind)(slide, it)
        raise ValueError(f"unknown shape {kind}")

    def _poly(self, slide, it):
        pts = it["pts"]
        if it.get("arrow") or (it.get("fill") is None and it.get("line")):
            # thin stroked path
            builder = slide.shapes.build_freeform(Emu(int(pts[0][0] * EMU_PER_PT)),
                                                  Emu(int(pts[0][1] * EMU_PER_PT)))
            builder.add_line_segments([(Emu(int(x * EMU_PER_PT)), Emu(int(y * EMU_PER_PT)))
                                       for x, y in pts[1:]], close=False)
            shp = builder.convert_to_shape()
            shp.fill.background()
            shp.line.color.rgb = _rgb(it.get("fill") or it.get("line"))
            shp.line.width = Pt(it.get("lw", 1.0))
            self._no_shadow(shp)
            return shp
        builder = slide.shapes.build_freeform(Emu(int(pts[0][0] * EMU_PER_PT)),
                                              Emu(int(pts[0][1] * EMU_PER_PT)))
        builder.add_line_segments([(Emu(int(x * EMU_PER_PT)), Emu(int(y * EMU_PER_PT)))
                                   for x, y in pts[1:]], close=True)
        shp = builder.convert_to_shape()
        if it.get("fill"):
            shp.fill.solid()
            shp.fill.fore_color.rgb = _rgb(it["fill"])
        else:
            shp.fill.background()
        if it.get("line"):
            shp.line.color.rgb = _rgb(it["line"])
            shp.line.width = Pt(it.get("lw", 1.0))
        else:
            _no_line(shp)
        self._no_shadow(shp)
        return shp

    def _style(self, shp, it):
        if it.get("fill"):
            shp.fill.solid()
            shp.fill.fore_color.rgb = _rgb(it["fill"])
            if it.get("alpha"):
                _set_alpha(shp.fill._xPr.find(qn("a:solidFill")), it["alpha"])
        else:
            shp.fill.background()
        if it.get("line"):
            shp.line.color.rgb = _rgb(it["line"])
            shp.line.width = Pt(it.get("lw", 1.0))
            if it.get("dash"):
                ln = shp.line._get_or_add_ln()
                d = etree.SubElement(ln, qn("a:prstDash"))
                d.set("val", "dash" if it["dash"] == "dash" else "sysDot")
        else:
            _no_line(shp)
        shp.text_frame.word_wrap = True

    def _no_shadow(self, shp):
        spPr = shp._element.spPr
        for el in spPr.findall(qn("a:effectLst")):
            spPr.remove(el)
        etree.SubElement(spPr, qn("a:effectLst"))

    def _shadow(self, shp):
        spPr = shp._element.spPr
        for el in spPr.findall(qn("a:effectLst")):
            spPr.remove(el)
        eff = etree.SubElement(spPr, qn("a:effectLst"))
        sh = etree.SubElement(eff, qn("a:outerShdw"))
        sh.set("blurRad", "50800")
        sh.set("dist", "25400")
        sh.set("dir", "5400000")
        sh.set("algn", "t")
        sh.set("rotWithShape", "0")
        clr = etree.SubElement(sh, qn("a:srgbClr"))
        clr.set("val", "808080")
        a = etree.SubElement(clr, qn("a:alpha"))
        a.set("val", "30000")

    # ------------------------------------------------------------------ text
    def _fill_text(self, shp, it):
        tf = shp.text_frame
        tf.word_wrap = True
        tf.margin_left = Emu(int(4 * EMU_PER_PT))
        tf.margin_right = Emu(int(4 * EMU_PER_PT))
        tf.margin_top = 0
        tf.margin_bottom = 0
        tf.vertical_anchor = ANCHOR.get(it.get("anchor", "m"))
        t = it.get("text") or ""
        if it.get("caps"):
            t = t.upper()
        lines = t.split("\n")
        self._write_paragraphs(tf, lines, it, it.get("tcolor", C["white"]), it.get("tsize", 12),
                              it.get("bold", True), it.get("font", FONT_HEAD),
                              it.get("align", "c"), first=True)
        if len(lines) == 1:
            tf.paragraphs[0].alignment = ALIGN.get(it.get("align", "c"), PP_ALIGN.CENTER)

    def _write_paragraphs(self, tf, lines, it, color, size, bold, font, align,
                          first=False, bullet=False, lh=1.0, space_after=0):
        for i, line in enumerate(lines):
            p = tf.paragraphs[0] if (i == 0 and first) else tf.add_paragraph()
            p.alignment = ALIGN.get(align, PP_ALIGN.LEFT)
            p.line_spacing = lh
            if space_after:
                p.space_after = Pt(space_after)
            runs = parse_runs(line) if line else [("", {})]
            bullet_here = bullet
            if bullet:
                pPr = p._pPr if p._pPr is not None else p._p.get_or_add_pPr()
                pPr.set("marL", str(int(11 * EMU_PER_PT)))
                pPr.set("indent", str(int(-11 * EMU_PER_PT)))
                for tag in ("a:buNone", "a:buChar", "a:buAutoNum"):
                    for el in pPr.findall(qn(tag)):
                        pPr.remove(el)
                bu = etree.SubElement(pPr, qn("a:buChar"))
                bu.set("char", "•")
                bu_clr = etree.SubElement(pPr, qn("a:buClr"))
                sc = etree.SubElement(bu_clr, qn("a:srgbClr"))
                sc.set("val", C["green"])
            for text, style in runs:
                r = p.add_run()
                r.text = text
                f = r.font
                f.size = Pt(size * (0.94 if style.get("bold") and not bold else 1.0))
                f.bold = style.get("bold", bold)
                f.italic = style.get("italic", False)
                f.underline = bool(style.get("underline"))
                f.name = font
                f.color.rgb = _rgb(style.get("color") or color)
                rPr = r._r.get_or_add_rPr()
                ea = rPr.find(qn("a:ea"))
                if ea is None:
                    ea = etree.SubElement(rPr, qn("a:ea"))
                ea.set("typeface", font)
                if style.get("hl"):
                    h = etree.SubElement(rPr, qn("a:highlight"))
                    hc = etree.SubElement(h, qn("a:srgbClr"))
                    hc.set("val", "FFF200")

    def _text(self, slide, it):
        shp = slide.shapes.add_textbox(Emu(int(it["x"] * EMU_PER_PT)), Emu(int(it["y"] * EMU_PER_PT)),
                                       Emu(int(it["w"] * EMU_PER_PT)), Emu(int(it["h"] * EMU_PER_PT)))
        tf = shp.text_frame
        tf.word_wrap = True
        tf.margin_left = Emu(int(it.get("margin", 0) * EMU_PER_PT))
        tf.margin_right = Emu(int(it.get("margin", 0) * EMU_PER_PT))
        tf.margin_top = 0
        tf.margin_bottom = 0
        tf.vertical_anchor = ANCHOR.get(it.get("anchor", "t"))
        t = it["t"]
        if it.get("caps"):
            t = t.upper()
        lines = t.split("\n")
        self._write_paragraphs(tf, lines, it, it.get("color", C["ink"]), it.get("size", 12),
                              it.get("bold", False), it.get("font", FONT_BODY),
                              it.get("align", "l"), first=True, bullet=it.get("bullet", False),
                              lh=it.get("lh", 1.05), space_after=it.get("space_after", 3))
        # trim leading blank paragraph artefact
        if lines and not lines[0]:
            p0 = tf.paragraphs[0]
            p0._p.getparent().remove(p0._p)
        return shp

    def _image(self, slide, it):
        p = pathlib.Path(it["path"])
        if not p.exists():
            return None
        if it.get("w") and it.get("h"):
            return slide.shapes.add_picture(str(p), Emu(int(it["x"] * EMU_PER_PT)),
                                            Emu(int(it["y"] * EMU_PER_PT)),
                                            Emu(int(it["w"] * EMU_PER_PT)),
                                            Emu(int(it["h"] * EMU_PER_PT)))
        return slide.shapes.add_picture(str(p), Emu(int(it["x"] * EMU_PER_PT)),
                                        Emu(int(it["y"] * EMU_PER_PT)))

    def _table(self, slide, it):
        nrows = len(it["rows"]) + 1
        ncols = len(it["cols"])
        row_h = it.get("row_h") or 14
        hh = row_h * 1.15
        w = it["w"]
        shape = slide.shapes.add_table(nrows, ncols, Emu(int(it["x"] * EMU_PER_PT)),
                                       Emu(int(it["y"] * EMU_PER_PT)),
                                       Emu(int(w * EMU_PER_PT)),
                                       Emu(int((hh + row_h * len(it["rows"])) * EMU_PER_PT)))
        tbl = shape.table
        cw = it.get("col_w") or [w / ncols] * ncols
        scale = w / sum(cw)
        for i, c in enumerate(cw):
            tbl.columns[i].width = Emu(int(c * scale * EMU_PER_PT))
        tbl.rows[0].height = Emu(int(hh * EMU_PER_PT))
        for r in range(1, nrows):
            tbl.rows[r].height = Emu(int(row_h * EMU_PER_PT))
        # kill default style banding
        tblPr = tbl._tbl.tblPr
        tblPr.set("firstRow", "1")
        tblPr.set("bandRow", "0")
        for i, col in enumerate(it["cols"]):
            cell = tbl.cell(0, i)
            self._cell(cell, col, it["head_size"], True, it["head_fill"], it["head_color"],
                       it["align"][i], it["line"])
        for r, row in enumerate(it["rows"]):
            fill = C["grey_pale"] if (it.get("zebra") and r % 2) else C["white"]
            for i, val in enumerate(row):
                if it.get("cell_fills") and (r, i) in it["cell_fills"]:
                    fill = it["cell_fills"][(r, i)]
                color = it["cell_colors"].get((r, i), C["ink"]) if it.get("cell_colors") else C["ink"]
                bold = it.get("first_col_bold") and i == 0
                self._cell(tbl.cell(r + 1, i), val, it["size"], bold, fill, color,
                           it["align"][i], it["line"])
        return shape

    def _cell(self, cell, val, size, bold, fill, color, align, line):
        cell.fill.solid()
        cell.fill.fore_color.rgb = _rgb(fill)
        cell.margin_left = Emu(int(2 * EMU_PER_PT))
        cell.margin_right = Emu(int(2 * EMU_PER_PT))
        cell.margin_top = 0
        cell.margin_bottom = 0
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = ALIGN.get(align, PP_ALIGN.LEFT)
        for text, style in (parse_runs(str(val)) or [("", {})]):
            r = p.add_run()
            r.text = text
            r.font.size = Pt(size)
            r.font.bold = style.get("bold", bold)
            r.font.name = FONT_DATA
            r.font.color.rgb = _rgb(style.get("color") or color)
            if style.get("hl"):
                rPr = r._r.get_or_add_rPr()
                h = etree.SubElement(rPr, qn("a:highlight"))
                hc = etree.SubElement(h, qn("a:srgbClr"))
                hc.set("val", "FFF200")

    # ------------------------------------------------------------------ links
    def apply_links(self, targets):
        """targets: dict key -> slide index."""
        for idx, shape, target in self.links:
            key = target
            if key not in targets:
                raise KeyError(f"unresolved link target {key}")
            shape.click_action.target_slide = self.prs.slides[targets[key]]

    # ------------------------------------------------------------------ animation
    def apply_animations(self):
        """Sequential entrance builds, one click per animation group."""
        for idx, anims in enumerate(self.animations):
            if not anims:
                continue
            slide = self.prs.slides[idx]
            grouped = {}
            for sid, grp in anims:
                grouped.setdefault(grp, []).append(sid)
            self._build_timing(slide, [grouped[g] for g in sorted(grouped)])

    def _build_timing(self, slide, groups):
        sld = slide._element
        for old in sld.findall(qn("p:timing")):
            sld.remove(old)
        timing = etree.SubElement(sld, qn("p:timing"))
        tnLst = etree.SubElement(timing, qn("p:tnLst"))
        root = etree.SubElement(tnLst, qn("p:par"))
        cTn = etree.SubElement(root, qn("p:cTn"))
        cTn.set("id", "1")
        cTn.set("dur", "indefinite")
        cTn.set("restart", "never")
        cTn.set("nodeType", "tmRoot")
        rootChild = etree.SubElement(cTn, qn("p:childTnLst"))
        seq = etree.SubElement(rootChild, qn("p:seq"))
        seq.set("concurrent", "1")
        seq.set("nextAc", "seek")
        cTnSeq = etree.SubElement(seq, qn("p:cTn"))
        cTnSeq.set("id", "2")
        cTnSeq.set("dur", "indefinite")
        cTnSeq.set("nodeType", "mainSeq")
        child = etree.SubElement(cTnSeq, qn("p:childTnLst"))
        click_id = 3
        for g in groups:
            click_par = etree.SubElement(child, qn("p:par"))
            c = etree.SubElement(click_par, qn("p:cTn"))
            c.set("id", str(click_id))
            c.set("fill", "hold")
            click_id += 1
            st = etree.SubElement(c, qn("p:stCondLst"))
            cond = etree.SubElement(st, qn("p:cond"))
            cond.set("delay", "indefinite")
            inner = etree.SubElement(c, qn("p:childTnLst"))
            for sid in g:
                eff_par = etree.SubElement(inner, qn("p:par"))
                ce = etree.SubElement(eff_par, qn("p:cTn"))
                ce.set("id", str(click_id))
                ce.set("fill", "hold")
                click_id += 1
                st2 = etree.SubElement(ce, qn("p:stCondLst"))
                cond2 = etree.SubElement(st2, qn("p:cond"))
                cond2.set("delay", "0")
                inner2 = etree.SubElement(ce, qn("p:childTnLst"))
                setpar = etree.SubElement(inner2, qn("p:par"))
                cp = etree.SubElement(setpar, qn("p:cTn"))
                cp.set("id", str(click_id))
                cp.set("presetID", "10")
                cp.set("presetClass", "entr")
                cp.set("presetSubtype", "0")
                cp.set("fill", "hold")
                cp.set("grpId", "0")
                cp.set("nodeType", "withEffect")
                click_id += 1
                st3 = etree.SubElement(cp, qn("p:stCondLst"))
                c3 = etree.SubElement(st3, qn("p:cond"))
                c3.set("delay", "0")
                ch = etree.SubElement(cp, qn("p:childTnLst"))
                ch_set = etree.SubElement(ch, qn("p:set"))
                ch_c = etree.SubElement(ch_set, qn("p:cBhvr"))
                ch_tn = etree.SubElement(ch_c, qn("p:cTn"))
                ch_tn.set("id", str(click_id))
                click_id += 1
                ch_tn.set("dur", "1")
                ch_tn.set("fill", "hold")
                ch_st = etree.SubElement(ch_tn, qn("p:stCondLst"))
                cc = etree.SubElement(ch_st, qn("p:cond"))
                cc.set("delay", "0")
                tgt = etree.SubElement(ch_c, qn("p:tgtEl"))
                sp = etree.SubElement(tgt, qn("p:spTgt"))
                sp.set("spid", str(sid))
                at = etree.SubElement(ch_c, qn("p:attrNameLst"))
                an = etree.SubElement(at, qn("p:attrName"))
                an.text = "style.visibility"
                to = etree.SubElement(ch_set, qn("p:to"))
                sv = etree.SubElement(to, qn("p:strVal"))
                sv.set("val", "visible")
                # fade + small rise for grace
                fade = etree.SubElement(ch, qn("p:animEffect"))
                fade.set("transition", "in")
                fade.set("filter", "fade")
                fade_c = etree.SubElement(fade, qn("p:cBhvr"))
                fc_tn = etree.SubElement(fade_c, qn("p:cTn"))
                fc_tn.set("id", str(click_id))
                click_id += 1
                fc_tn.set("dur", "500")
                f_st = etree.SubElement(fc_tn, qn("p:stCondLst"))
                f_c = etree.SubElement(f_st, qn("p:cond"))
                f_c.set("delay", "0")
                f_tgt = etree.SubElement(fade_c, qn("p:tgtEl"))
                f_sp = etree.SubElement(f_tgt, qn("p:spTgt"))
                f_sp.set("spid", str(sid))
                anim_eff = etree.SubElement(ch, qn("p:anim"))
                anim_eff.set("calcmode", "lin")
                anim_eff.set("valueType", "num")
                a_c = etree.SubElement(anim_eff, qn("p:cBhvr"))
                a_c.set("additive", "base")
                ac_tn = etree.SubElement(a_c, qn("p:cTn"))
                ac_tn.set("id", str(click_id))
                click_id += 1
                ac_tn.set("dur", "500")
                a_st = etree.SubElement(ac_tn, qn("p:stCondLst"))
                a_cnd = etree.SubElement(a_st, qn("p:cond"))
                a_cnd.set("delay", "0")
                a_tgt = etree.SubElement(a_c, qn("p:tgtEl"))
                a_sp = etree.SubElement(a_tgt, qn("p:spTgt"))
                a_sp.set("spid", str(sid))
                a_attr = etree.SubElement(a_c, qn("p:attrNameLst"))
                a_an = etree.SubElement(a_attr, qn("p:attrName"))
                a_an.text = "ppt_x"
                tav = etree.SubElement(anim_eff, qn("p:tavLst"))
                tv = etree.SubElement(tav, qn("p:tav"))
                tv.set("tm", "0")
                val = etree.SubElement(tv, qn("p:val"))
                sval = etree.SubElement(val, qn("p:strVal"))
                sval.set("val", "#ppt_x")
                tb = etree.SubElement(seq, qn("p:prevCondLst"))
                pc = etree.SubElement(tb, qn("p:cond"))
                pc.set("evt", "onPrev")
                pc.set("delay", "0")
                tgt2 = etree.SubElement(pc, qn("p:tgtEl"))
                etree.SubElement(tgt2, qn("p:sldTgt"))
        nb = etree.SubElement(seq, qn("p:nextCondLst"))
        nc = etree.SubElement(nb, qn("p:cond"))
        nc.set("evt", "onNext")
        nc.set("delay", "0")
        tgt3 = etree.SubElement(nc, qn("p:tgtEl"))
        etree.SubElement(tgt3, qn("p:sldTgt"))

    # ------------------------------------------------------------------ save
    def save(self, path, targets=None, do_anim=True):
        if targets:
            self.apply_links(targets)
        if do_anim:
            self.apply_animations()
        pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(path)
