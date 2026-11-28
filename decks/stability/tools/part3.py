"""Part III — the options analysis: three lenses, 34 districts, 14 options, one recommendation."""
from __future__ import annotations

import kit
import kpgeo
from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD, poly_badge
from scaffold import back_pill, section_divider, slide as slide_x

SEC = "PART III · WHAT IS POSSIBLE — OPTIONS TESTED THROUGH THREE LENSES"

OPTIONS = [
    ("1", "Empowered divisions", "admin", 4.5, 3.7, 2.1, 10.3, 15, 25.3),
    ("2", "Three regional secretariats *", "admin", 3.9, 3.7, 2.1, 9.7, 14, 23.7),
    ("3", "Area development secretariat 8+4 *", "admin", 3.6, 3.1, 1.4, 8.1, 15, 23.1),
    ("13", "Hybrid — Hazara + secretariats *", "hybrid", 4.4, 3.9, 2.5, 10.8, 8, 18.8),
    ("14", "Sequenced reorganisation, gated *", "hybrid", 4.4, 3.9, 2.5, 10.8, 13, 23.8),
    ("4", "Hazara province + KP", "const", 3.3, 3.7, 1.7, 8.7, 7, 15.7),
    ("5", "Malakand province + KP", "const", 2.8, 3.6, 1.7, 8.1, 7, 15.1),
    ("6", "Hazara + Malakand + KP", "const", 3.3, 3.8, 2.1, 9.2, 5, 14.2),
    ("7", "North–South: two provinces *", "const", 3.1, 3.7, 1.5, 8.3, 5, 13.3),
    ("8", "Three administrative provinces *", "const", 3.9, 3.7, 2.1, 9.7, 5, 14.7),
    ("9", "Four provinces (Option 2, V1) *", "const", 4.4, 3.9, 2.5, 10.8, 4, 14.8),
    ("10", "Six provinces (Option 2, V3) *", "const", 4.5, 3.4, 1.9, 9.8, 3, 12.8),
    ("11", "Seven divisions = seven provinces", "const", 4.5, 3.7, 2.1, 10.3, 3, 13.3),
    ("12", "Tribal province (merger reversed)", "const", 2.2, 1.0, 1.0, 4.2, 5, 9.2),
]

FAMILY = {"admin": ("ADMINISTRATIVE", "No amendment", C["green"]),
          "hybrid": ("HYBRID", "Notification + one step", C["gold"]),
          "const": ("CONSTITUTIONAL", "Article 239(4)", C["maroon"])}


def score_bar(sc, x, y, w, rows, anim=None, label_w=54):
    for i, (name, val, maxv, colour) in enumerate(rows):
        yy = y + i * 13
        sc.text(x, yy - 1, label_w, 11, name, size=5.8, color=C["grey"], font=FONT_DATA, anim=anim)
        sc.rect(x + label_w, yy, w, 6, fill=C["grey_pale"], lw=0, anim=anim)
        sc.rect(x + label_w, yy, w * (val / maxv), 6, fill=colour, lw=0, anim=anim)
        sc.text(x + label_w + w + 2, yy - 1, 18, 9, f"{val:g}", size=5.8, bold=True, color=colour,
                font=FONT_DATA, anim=anim)


def s23_divider(sc):
    section_divider(sc, "PART III", "WHAT IS POSSIBLE",
                    "Fourteen options for the administrative reorganisation of KP, each tested through three lenses on "
                    "34 districts, then redrawn where the lenses diverge. Options are costed here; the choice is made "
                    "in Part IV.",
                    [("Three lenses, one model", "Governance · security · socio-economic"),
                     ("Fourteen options", "Administrative, hybrid, constitutional"),
                     ("Convergence, then redraw", "Where all three lenses agree"),
                     ("One recommendation", "Six provinces, sequenced")])
    sc.page = 23
    poly_badge(sc, 892, 8, 52, 50, "23", fill=C["gold"])
    sc.note("Optical break. This part is analysis: it ends with a recommendation, which is the first prescription in the deck.")
    sc.group()
    return sc


def s24_three_lenses(sc):
    slide_sc, top = slide_x("THREE LENSES, MEASURED AT DISTRICT LEVEL — 34 DISTRICTS, ONE MODEL",
                            SEC, 24, title_w=830)
    sc = slide_sc
    lenses = [
        ("GOVERNANCE", "Can one capital govern it?", [
            ("Reach", "km from unit capital to its farthest district"),
            ("Identity", "share of population in the unit's main language"),
            ("Legacy", "settled / PATA / FATA — three legal histories")], C["navy"]),
        ("SECURITY", "Does one authority own each corridor?", [
            ("Threat tier", "1–4 per district, 2024–26 incidents"),
            ("Corridors", "six corridors — kept whole or split?"),
            ("Spread", "the range of tiers inside one unit")], C["maroon"]),
        ("SOCIO-ECONOMIC", "Can it pay for itself and lift its laggards?", [
            ("Literacy", "2023 gap inside a unit"),
            ("Coherence", "does one economic zone sit inside the line?"),
            ("Engine", "a revenue engine in every unit")], C["green"]),
    ]
    for i, (head, q, rows, colour) in enumerate(lenses):
        x = 26 + i * 232
        sc.rect(x, 104, 220, 214, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, shadow=True, anim=1)
        sc.rect(x, 104, 220, 40, fill=colour, lw=0, radius=4, anim=1)
        sc.text(x + 10, 108, 200, 16, head, size=10.2, bold=True, color=C["white"], font=FONT_HEAD, anim=1)
        sc.text(x + 10, 126, 200, 16, q, size=6.8, italic=True, color="EFE7D2", anim=1, space_after=0)
        for j, (a, b) in enumerate(rows):
            y = 156 + j * 52
            sc.text(x + 10, y, 200, 12, a, size=7.6, bold=True, color=colour, font=FONT_DATA, anim=1)
            sc.text(x + 10, y + 14, 200, 34, b, size=7.2, anim=1, lh=1.0, space_after=0)
    sc.rect(26, 330, 688, 56, fill=C["green_pale"], line=C["green_soft"], lw=0.8, radius=4, anim=2)
    sc.text(38, 336, 664, 14, "CONVERGENCE IS THE TEST", size=8.4, bold=True, color=C["green"], font=FONT_DATA, anim=2)
    sc.text(38, 352, 664, 28, "A boundary is sound only where all three lenses point the same way. Where they diverge, "
                              "the district is redrawn — not argued about.", size=8.6, anim=2, space_after=0)
    for i, (a, b) in enumerate([("Each lens scored 1–5 per option", "34 mapped districts"),
                                ("Same model before and after redrawing", "so options are comparable"),
                                ("Data: PBS Census 2023", "population, area, literacy"),
                                ("Data: CTD KP, PICSS, CRSS via EUAA", "2024–25 incidents; tiers coded")]):
        x = 26 + (i % 2) * 348
        y = 398 + (i // 2) * 46
        sc.rect(x, y, 336, 38, fill=C["white"], line=C["grey_line"], lw=0.7, radius=3, anim=3)
        sc.text(x + 8, y + 4, 320, 12, a, size=7.2, bold=True, color=C["green_deep"], font=FONT_DATA, anim=3)
        sc.text(x + 8, y + 18, 320, 16, b, size=7.0, color=C["grey"], anim=3, space_after=0)
    kit.kp_map(sc, (742, 104, 196, 340), kit.fill_provinces(), labels=False, label_size=5.0,
               district_lines=True, province_lines=True, anim=4)
    sc.text(742, 452, 196, 24, "Six provinces on the convergent map.", size=7.2, italic=True, color=C["grey"],
            align="c", anim=4, space_after=0)
    sc.note("Explain the method once. Every later option slide is read with this page in mind: same model, same districts, "
            "same scoring.")
    sc.group()
    return sc


def s25_lens1(sc):
    slide_sc, top = slide_x("LENS 1 · GOVERNANCE — REACH, IDENTITY AND LEGACY", SEC, 25, title_w=800)
    sc = slide_sc

    def fill(rec):
        return kpgeo.LEGACY_FILL[rec["data"][4] if rec["data"] else "Settled"], "FFFFFF", 0.6, None

    kit.kp_map(sc, (26, 104, 330, 356), fill, labels=True, label_size=5.4, district_lines=True,
               province_lines=False, anim=1)
    # 150 km ring approximation around Peshawar
    px, py, scale = kit._to_pt(71.58, 34.01, (26, 104, 330, 356))
    r = (150 / 111.32) * scale
    import math as _m
    for k in range(48):
        if k % 2:
            continue
        a0 = 2 * _m.pi * k / 48
        a1 = 2 * _m.pi * (k + 1) / 48
        sc.line(px + r * _m.cos(a0), py + r * _m.sin(a0), px + r * _m.cos(a1), py + r * _m.sin(a1),
                color=C["maroon"], lw=1.4, arrow=False, anim=2)
    sc.text(px + 4, py - r - 13, 110, 12, "150 km from Peshawar", size=6.0, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=2)
    kit.legend(sc, 30, 466, [(kpgeo.LEGACY_FILL["Settled"], "Settled"), (kpgeo.LEGACY_FILL["PATA"], "PATA"),
                             (kpgeo.LEGACY_FILL["FATA"], "FATA 2018")], size=6.0, sw=6, sh=5.5, gap=2, item_w=100)
    sc.rect(372, 104, 562, 104, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=3)
    sc.text(384, 110, 540, 14, "REACH — ONE CAPITAL CANNOT HOLD IT", size=8.2, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=3)
    sc.text(384, 128, 540, 74,
            "Peshawar's 150 km ring misses Chitral, the whole of Kohistan and the entire south. District officers in "
            "Upper Chitral are further from the capital in travel time than Islamabad is. [[h]]Reach alone rules out a "
            "single-capital province.[[/h]]", size=8.2, anim=3, lh=1.04, space_after=0)
    blocks = [("IDENTITY — FEW BREAKS", "Hindko in Hazara, Kohistani on the Indus, Khowar in Chitral, Saraiki–Pashto in "
                                        "D.I. Khan. Few enough that identity alone never justifies a new province.", C["navy"]),
              ("LEGACY — RUNS NORTH TO SOUTH", "PATA in the north, FATA on the western belt, settled districts in the "
                                               "east. Three legal histories inside one budget line.", C["green"]),
              ("WHAT IT MEANS FOR BOUNDARIES", "Governance favours more capitals — but along existing division lines, "
                                               "which already fit reach, identity and legacy better than any new design.", C["slate"])]
    for i, (head, body, colour) in enumerate(blocks):
        y = 216 + i * 92
        sc.rect(372, y, 562, 84, fill=C["white"] if i < 2 else C["green_pale"],
                line=C["grey_line"] if i < 2 else C["green_soft"], lw=0.8, radius=4, anim=4)
        sc.rect(372, y, 4, 84, fill=colour, lw=0, anim=4)
        sc.text(386, y + 6, 530, 14, head, size=8.0, bold=True, color=colour, font=FONT_DATA, anim=4)
        sc.text(386, y + 22, 530, 56, body, size=8.0, anim=4, lh=1.02, space_after=0)
    kit.footnote(sc, "PBS Census 2023; legacy per the 25th Amendment; reach computed from district centroids.", y=484)
    sc.note("Lens one. The point is not that boundaries are wrong — it is that the divisions already encode most of the "
            "governance answer.")
    sc.group()
    return sc


def s26_lens2(sc):
    slide_sc, top = slide_x("LENS 2 · SECURITY — THREAT TIERS AND SIX CORRIDORS", SEC, 26, title_w=800)
    sc = slide_sc
    kit.kp_map(sc, (26, 104, 330, 356), kit.fill_tier(), labels=True, label_size=5.2, district_lines=True,
               province_lines=False, anim=1)
    kit.legend(sc, 30, 468, [(kpgeo.TIER_COLOURS[k], f"T{k}") for k in (1, 2, 3, 4)],
               size=6.0, sw=6, sh=5.5, gap=2, item_w=22)
    sc.text(128, 468, 232, 10, "T1 hostile · T2 contested · T3 fragile · T4 stable", size=5.4, color=C["grey"],
            font=FONT_DATA, space_after=0)
    sc.rect(372, 104, 562, 96, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=2)
    sc.text(384, 110, 540, 14, "SIX CORRIDORS, ALL RUNNING WEST TO EAST", size=8.2, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=2)
    sc.text(384, 128, 540, 66,
            "Kunar–Dir, Tirah–Peshawar, Kurram, NWD–Bannu, Gomal and the KKH spine. Each begins at the border, crosses a "
            "merged district and ends in a settled town. Each existing division already holds one corridor whole.",
            size=8.0, anim=2, lh=1.02, space_after=0)
    kit.kp_map(sc, (372, 206, 250, 250), kit.fill_provinces(), labels=False, district_lines=True,
               corridor=[(n, d, c) for n, d, c in kpgeo.CORRIDORS], anim=3)
    blocks = [("KOHAT IS THE HINGE", "Tirah and the Kurram belt both pass through it. Any boundary that separates Kohat "
                                     "from either corridor creates a seam the militants will use.", C["maroon_mid"]),
              ("CUTTING THE NMDs CUTS EVERY CORRIDOR", "A unit made of the merged districts alone would sever all five "
                                                       "border corridors at their mid-point. It is the one design the data rejects outright.", C["maroon"]),
              ("WHY TIERS MATTER", "Tier spread inside a unit decides who owns the lead: a unit that mixes Tier 1 and "
                                   "Tier 4 districts cannot hand over to police in part of itself.", C["slate"])]
    for i, (head, body, colour) in enumerate(blocks):
        y = 206 + i * 84
        sc.rect(636, y, 298, 76, fill=C["white"] if i < 2 else C["green_pale"],
                line=C["grey_line"] if i < 2 else C["green_soft"], lw=0.8, radius=4, anim=4)
        sc.rect(636, y, 4, 76, fill=colour, lw=0, anim=4)
        sc.text(650, y + 5, 276, 12, head, size=7.4, bold=True, color=colour, font=FONT_DATA, anim=4)
        sc.text(650, y + 19, 276, 54, body, size=7.2, anim=4, lh=0.99, space_after=0)
    sc.text(372, 462, 562, 22,
            "Six corridors drawn between district centres. Every one begins at the border and ends in a market town.",
            size=6.8, italic=True, color=C["grey"], anim=4, space_after=0)
    kit.footnote(sc, "Threat tiers: 2024–25 CTD / PICSS / CRSS incident data, as coded in the Three-Lens paper.", y=484, w=330)
    sc.note("Lens two: security is the lens that most constrains boundaries, because a corridor split in two is a corridor lost.")
    sc.group()
    return sc


def s27_lens3(sc):
    slide_sc, top = slide_x("LENS 3 · SOCIO-ECONOMIC — LITERACY AND ENGINES", SEC, 27, title_w=800)
    sc = slide_sc
    kit.kp_map(sc, (26, 104, 330, 330), kit.fill_literacy(), labels=True, label_size=5.0, district_lines=True,
               province_lines=False, anim=1)
    for j, (col, lab) in enumerate([("#8C2F39", "<30%"), ("#C0662F", "30–45%"), ("#C9B037", "45–60%"), ("#2D6A4F", ">60%")]):
        lx = 30 + j * 60
        sc.rect(lx, 452, 7, 6, fill=col, line="FFFFFF", lw=0.5, anim=1)
        sc.text(lx + 9, 447, 48, 16, lab, size=6.2, anchor="m", font=FONT_DATA, anim=1)
    sc.text(26, 468, 330, 28, "Literacy 2023. Gap runs 19% (Kolai Palas) to 77% (Abbottabad) — often inside one division.",
            size=6.8, italic=True, color=C["grey"], anim=1, lh=0.98, space_after=0)
    sc.rect(372, 104, 562, 116, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=2)
    sc.text(384, 110, 540, 14, "EVERY REGION HAS AN ENGINE — NONE HAS ENOUGH OF ONE", size=8.2, bold=True,
            color=C["green"], font=FONT_DATA, anim=2)
    sc.text(384, 128, 540, 86,
            "Hydel and tourism in the north, industry in the centre, oil and gas in the south, border trade along the "
            "western belt. The economies of the merged districts face east — Khar to Timergara, Khyber to Peshawar, "
            "NWD to Bannu, SWD to Tank — which is an argument against cutting them out, not for it.",
            size=8.0, anim=2, lh=1.04, space_after=0)
    for i, (v, l) in enumerate([("19 – 77%", "literacy range across 34 districts"),
                                ("39% / 37%", "merged districts' share of mineral value / new jobs"),
                                ("7%", "own revenue as a share of the provincial budget")]):
        x = 372 + i * 190
        sc.rect(x, 232, 178, 62, fill=C["cream"], line=C["gold"], lw=0.8, radius=3, anim=3)
        sc.text(x + 8, 236, 162, 26, v, size=15, bold=True, color=C["maroon"], align="c", anchor="m",
                font=FONT_HEAD, anim=3)
        sc.text(x + 10, 262, 158, 28, l, size=6.6, color=C["grey"], align="c", anim=3, lh=0.98, space_after=0)
    sc.rect(372, 306, 562, 84, fill=C["green_pale"], line=C["green_soft"], lw=0.8, radius=4, anim=4)
    sc.text(384, 312, 540, 14, "WHAT THE LENS SAYS ABOUT BOUNDARIES", size=8.2, bold=True, color=C["green"],
            font=FONT_DATA, anim=4)
    sc.text(384, 330, 540, 54,
            "No boundary closes the literacy gap; only ring-fenced budgets and devolved delivery do. The lens is "
            "therefore permissive about redrawing and demanding about funding. It rewards units with a real engine, and "
            "punishes units that would be entirely dependent on the centre.", size=8.0, anim=4, lh=1.02, space_after=0)
    sc.rect(372, 398, 562, 62, fill=C["maroon_pale"], line=C["maroon_mid"], lw=0.8, radius=4, anim=5)
    sc.text(384, 404, 540, 50,
            "SOUTHERN KP IS THE TEST CASE — 40.1% poverty in DI Khan, 45.1% in Lakki Marwat, an oil and gas belt, and a "
            "canal that has been approved three times and never dug. Any option must put an engine and a delivery "
            "mechanism in the south.", size=8.0, anim=5, lh=1.02, space_after=0)
    sc.note("Lens three. The socio-economic lens is the weakest of the three in separating options — it constrains "
            "funding more than boundaries. Say so plainly.")
    sc.group()
    return sc


def s28_convergence(sc):
    slide_sc, top = slide_x("WHERE ALL THREE LENSES CONVERGE — FOUR REGIONS", SEC, 28, title_w=800)
    sc = slide_sc
    # four-region map
    regions = {
        "1": ("MALAKAND (NW)", ["Chitral", "Upper Dir", "Lower Dir", "Swat", "Shangla", "Buner",
                                "Malakand PA", "Bajaur", "Mohmand"], C["green_mid"]),
        "2": ("HAZARA (NE)", ["Abbottabad", "Haripur", "Mansehra", "Batagram", "Tor Ghar", "Kohistan"], "#9B72AA"),
        "3": ("CENTRAL (Peshawar + Kohat)", ["Peshawar", "Charsadda", "Nowshera", "Mardan", "Swabi", "Khyber",
                                             "Kohat", "Hangu", "Orakzai", "Kurram"], kpgeo.PROVINCE_COLOURS["central"]),
        "4": ("SOUTH (Bannu, DIK, Karak)", ["Bannu", "Lakki Marwat", "Karak", "North Waziristan",
                                            "Dera Ismail Khan", "Tank", "South Waziristan"], "#C57B7B"),
    }
    from shapely.ops import unary_union
    for i, (num, (name, districts, colour)) in enumerate(regions.items()):
        geoms = [kpgeo.district_geom(d) for d in districts]
        g = unary_union([x for x in geoms if not x.is_empty])
        polys, _ = kpgeo.project(g, (26, 104, 300, 348))
        for rings in polys:
            outer = rings[0][0]
            if outer[0] != outer[-1]:
                outer = outer + [outer[0]]
            hole = rings[1][0] if len(rings) > 1 else None
            if hole and hole[0] != hole[-1]:
                hole = hole + [hole[0]]
            sc.poly(outer, fill=colour, line=C["green_deep"], lw=1.4, hole=[hole] if hole else None, anim=1)
        lon, lat = kpgeo.centre(g)
        px, py, _ = kit._to_pt(lon, lat, (26, 104, 300, 348))
        sc.ellipse(px - 9, py - 9, 18, 18, fill=C["green_deep"], line="FFFFFF", lw=1.2, anim=2)
        sc.text(px - 9, py - 9, 18, 18, num, size=8.4, bold=True, color=C["white"], align="c", anchor="m",
                font=FONT_DATA, anim=2)
    rows = [("1", "Malakand (NW)", "10.0 Mn", "47%", "Fragile", "Hydel / tourism"),
            ("2", "Hazara (NE)", "6.2 Mn", "58%", "Stable", "Industry"),
            ("3", "Central (Peshawar + Kohat)", "17.6 Mn", "52%", "Fragile", "Industry"),
            ("4", "South (Bannu, DIK, Karak)", "7.1 Mn", "45%", "Hostile", "Irrigated farming")]
    sc.rect(346, 104, 588, 26, fill=C["green"], lw=0, radius=3, anim=3)
    for h, x, w in [("#", 356, 20), ("REGION", 380, 190), ("POP", 574, 54), ("LIT", 632, 40),
                    ("TIER", 676, 62), ("ENGINE", 742, 180)]:
        sc.text(x, 104, w, 26, h, size=6.6, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=3)
    for j, (num, name, pop, lit, tier, eng) in enumerate(rows):
        y = 134 + j * 34
        sc.rect(346, y, 588, 30, fill=C["white"] if j % 2 == 0 else C["grey_pale"], line=C["grey_line"], lw=0.5,
                anim=3)
        sc.text(356, y, 20, 30, num, size=7.4, bold=True, color=C["gold"], font=FONT_DATA, anchor="m", anim=3)
        sc.text(380, y, 194, 30, name, size=7.4, bold=True, color=C["green_deep"], anchor="m", anim=3)
        sc.text(574, y, 54, 30, pop, size=7.2, anchor="m", font=FONT_DATA, anim=3)
        sc.text(632, y, 40, 30, lit, size=7.2, anchor="m", font=FONT_DATA, anim=3)
        col = {"Fragile": C["amber"], "Stable": C["green"], "Hostile": C["maroon_mid"]}[tier]
        sc.text(676, y, 62, 30, tier, size=7.0, bold=True, color=col, anchor="m", font=FONT_DATA, anim=3)
        sc.text(742, y, 184, 30, eng, size=7.2, anchor="m", anim=3)
    sc.rect(346, 278, 588, 74, fill=C["maroon"], lw=0, radius=4, anim=4)
    sc.text(358, 284, 564, 14, "THE ONLY REDRAW THE DATA ASKS FOR", size=8.2, bold=True, color=C["gold"],
            font=FONT_DATA, anim=4)
    sc.text(358, 302, 564, 44,
            "Kohat, Hangu, Orakzai and Kurram join Peshawar; Karak joins the South. Result: all six corridors whole, "
            "Kohat one hour from Peshawar by tunnel, and Karak–Lakki oil and gas inside one unit.", size=8.2,
            color=C["white"], anim=4, lh=1.04, space_after=0)
    score_bar(sc, 346, 364, 380, [("GOVERNANCE", 4.4, 5, C["navy"]), ("SECURITY", 3.9, 5, C["maroon"]),
                                  ("SOCIO-ECONOMIC", 2.5, 5, C["green"])], anim=5, label_w=74)
    sc.text(346, 408, 588, 44,
            "These four regions are not a proposal yet — they are what the three lenses produce when they are scored "
            "independently and then overlaid. Part IV turns them into a route.", size=8.0, italic=True,
            color=C["grey"], anim=5, lh=1.02, space_after=0)
    kit.footnote(sc, "Corridor lines join district centres; regions scored with the same model as every option.", y=472, w=908)
    sc.note("The moment the analysis becomes concrete: four regions, one redraw, all six corridors whole. Still not a "
            "recommendation — the constitutional question is next.")
    sc.group()
    return sc


def s29_matrix(sc):
    slide_sc, top = slide_x("THE DISTRICT MATRIX — THE EVIDENCE BEHIND EVERY LINE", SEC, 29, title_w=800)
    sc = slide_sc
    order = ["Chitral", "Upper Dir", "Lower Dir", "Swat", "Shangla", "Buner", "Malakand PA", "Bajaur", "Mohmand",
             "Abbottabad", "Haripur", "Mansehra", "Batagram", "Tor Ghar", "Kohistan", "Peshawar", "Charsadda"]
    order2 = ["Nowshera", "Mardan", "Swabi", "Khyber", "Kohat", "Karak", "Hangu", "Orakzai", "Kurram",
              "Bannu", "Lakki Marwat", "North Waziristan", "Dera Ismail Khan", "Tank", "South Waziristan"]
    tier_name = {1: "Hostile", 2: "Contested", 3: "Fragile", 4: "Stable"}

    def rows_for(names):
        out = []
        for n in names:
            d = kpgeo.DISTRICTS.get(n)
            if not d:
                continue
            out.append([kpgeo.SHORT.get(n, n), f"{d[0]:.2f}", f"{d[1]}", tier_name[d[2]], d[3], d[4]])
        return out

    cols = ["District", "Pop Mn", "Lit %", "Threat", "Economy", "Legacy"]
    for i, names in enumerate((order, order2)):
        x = 26 + i * 468
        rows = rows_for(names)
        colors = {}
        for r, n in enumerate([n for n in names if n in kpgeo.DISTRICTS]):
            tier = kpgeo.DISTRICTS[n][2]
            colors[(r, 3)] = {"1": C["maroon"], "2": C["amber"], "3": C["gold"], "4": C["green"]}[str(tier)]
        kit.table(sc, x, 104, 452, 0, cols, rows, col_w=[76, 42, 38, 62, 142, 52], size=6.8, head_size=6.8,
                  row_h=19.2, anim=1, cell_colors=colors, first_col_bold=True,
                  align=["l", "c", "c", "c", "l", "c"])
    kit.footnote(sc, "PBS Census 2023 (Chitral U+L and SWD U+L combined); threat tiers from 2024–25 CTD / PICSS / CRSS incident data; "
                     "economy and legacy are analyst coding.", y=486, w=908)
    sc.note("The evidence table. Do not read it aloud; leave it up and say the matrix is the audit trail for every claim "
            "in the options chapter.")
    sc.group()
    return sc


def s30_gallery(sc):
    slide_sc, top = slide_x("FOURTEEN OPTIONS, THREE FAMILIES — AND THE PRICE OF EACH", SEC, 30, title_w=800)
    sc = slide_sc
    fams = [("ADMINISTRATIVE — NO AMENDMENT", ["1  Empowered divisions", "2  Three regional secretariats",
                                               "3  Area development secretariat 8+4"], C["green"],
             "Notification and budget only."),
            ("HYBRID", ["13  Hazara province + secretariats", "14  Sequenced reorganisation, gated"], C["gold"],
             "One constitutional step, then notification."),
            ("CONSTITUTIONAL — ART 239(4)", ["4  Hazara + KP", "5  Malakand + KP", "6  Hazara + Malakand + KP",
                                             "7  North–South: two", "8  Three administrative",
                                             "9  Four provinces", "10  Six provinces", "11  Seven provinces",
                                             "12  Tribal province"], C["maroon"],
             "Two-thirds of both Houses; Senate recomposition.")]
    for i, (head, items, colour, note) in enumerate(fams):
        h = 124 if i < 2 else 250
        x = 26 + i * 310
        sc.rect(x, 104, 296, h, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, shadow=True, anim=1)
        sc.rect(x, 104, 296, 30, fill=colour, lw=0, radius=4, anim=1)
        sc.text(x + 8, 104, 280, 30, head, size=7.4, bold=True, color=C["white"], font=FONT_DATA, anchor="m", anim=1)
        for j, item in enumerate(items):
            sc.text(x + 10, 140 + j * 14, 276, 14, item, size=7.0, anim=1, space_after=0)
        sc.text(x + 10, 104 + h - 26, 276, 20, note, size=6.4, italic=True, color=C["grey"], anim=1, space_after=0)
    # scoring strips
    sc.text(26, 366, 908, 14, "SCORE, AFTER REDRAWING (CONVERGENCE /15, FEASIBILITY /15, OVERALL /30)", size=7.6,
            bold=True, color=C["green"], font=FONT_DATA, anim=2)
    top = sorted(OPTIONS, key=lambda o: -o[7])[:6]
    for i, (num, name, fam, g, s_, e, conv, feas, total) in enumerate(top):
        y = 384 + i * 20
        sc.rect(26, y, 908, 18, fill=C["white"] if i % 2 == 0 else C["grey_pale"], line=C["grey_line"], lw=0.4,
                anim=2)
        sc.text(32, y, 22, 18, num, size=7.2, bold=True, color=FAMILY[fam][2], font=FONT_DATA, anchor="m", anim=2)
        sc.text(58, y, 292, 18, name.replace(" *", ""), size=7.2, bold=(num in ("14", "10")), anchor="m", anim=2)
        sc.text(360, y, 26, 18, f"{g:g}", size=6.8, anchor="m", font=FONT_DATA, anim=2)
        sc.text(386, y, 26, 18, f"{s_:g}", size=6.8, anchor="m", font=FONT_DATA, anim=2)
        sc.text(412, y, 26, 18, f"{e:g}", size=6.8, anchor="m", font=FONT_DATA, anim=2)
        sc.text(444, y, 58, 18, f"{conv:g}/15", size=6.8, bold=True, anchor="m", font=FONT_DATA, anim=2)
        sc.rect(506, y + 5, 236 * conv / 15, 8, fill=C["green"], lw=0, anim=2)
        sc.text(750, y, 58, 18, f"{feas}/15", size=6.8, anchor="m", font=FONT_DATA, anim=2)
        sc.text(816, y, 52, 18, f"{total:g}", size=8.0, bold=True, color=C["maroon"] if num in ("14", "10") else C["ink"],
                anchor="m", font=FONT_DATA, anim=2)
        sc.text(872, y, 56, 18, FAMILY[fam][0][:5].title(), size=5.4, color=C["grey"], anchor="m", anim=2)
    sc.text(360, 370, 84, 12, "GOV · SEC · ECO", size=5.6, color=C["grey"], font=FONT_DATA, anim=2)
    sc.text(444, 370, 58, 12, "CONVERGENCE", size=5.6, color=C["grey"], font=FONT_DATA, anim=2)
    sc.text(750, 370, 58, 12, "FEASIBILITY", size=5.6, color=C["grey"], font=FONT_DATA, anim=2)
    sc.text(816, 370, 52, 12, "TOTAL", size=5.6, color=C["grey"], font=FONT_DATA, anim=2)
    kit.callout(sc, 26, 506, 908, 22,
                "Option 14 scores highest at lowest constitutional cost; Option 1 tops cost and speed and is Stage I of "
                "Option 14. Option 12 is the only outright rejection.", size=7.8, anim=3)
    sc.note("Present the families first, then the score strip. The argument is not 'which is best' but 'what can be done "
            "now, and what must wait for consensus'.")
    sc.group()
    return sc


def s31_six_map(sc):
    slide_sc, top = slide_x("OPTION 10 · SIX PROVINCES — THE CONSTITUTIONAL END STATE", SEC, 31, title_w=800)
    sc = slide_sc
    kit.kp_map(sc, (26, 104, 320, 356), kit.fill_provinces(),
               pins=[(p[0], i + 1, None) for i, p in enumerate(kpgeo.PROVINCES)], pin_anim=1, anim=1)
    sc.text(26, 464, 320, 24, "Chitral · Malakand · Hazara · Central · Bannu + Karak · D.I. Khan", size=7.0,
            italic=True, color=C["grey"], anim=1, space_after=0)
    rows = [("1", "Chitral", "0.5", "69", "Fragile", "Hydel / tourism"),
            ("2", "Malakand (less Chitral)", "9.4", "46", "Fragile", "Hydel / tourism"),
            ("3", "Hazara", "6.2", "58", "Stable", "Industry"),
            ("4", "Central (Peshawar + Kohat)", "17.6", "52", "Fragile", "Industry"),
            ("5", "Bannu (+ Karak)", "4.3", "47", "Hostile", "Oil & gas"),
            ("6", "D.I. Khan", "3.2", "42", "Hostile", "Irrigated farming")]
    sc.rect(366, 104, 568, 26, fill=C["green"], lw=0, radius=3, anim=2)
    for h, x, w in [("#", 374, 20), ("UNIT", 398, 180), ("POP", 580, 44), ("LIT", 628, 36),
                    ("TIER", 668, 58), ("ENGINE", 730, 196)]:
        sc.text(x, 104, w, 26, h, size=6.4, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=2)
    for j, (n, name, pop, lit, tier, eng) in enumerate(rows):
        y = 134 + j * 30
        sc.rect(366, y, 568, 26, fill=C["white"] if j % 2 == 0 else C["grey_pale"], line=C["grey_line"], lw=0.5,
                anim=2)
        sc.rect(366, y, 4, 26, fill=kpgeo.PROVINCE_COLOURS[kpgeo.PROVINCES[j][0]], lw=0, anim=2)
        sc.text(374, y, 20, 26, n, size=7.0, bold=True, color=C["gold"], font=FONT_DATA, anchor="m", anim=2)
        sc.text(398, y, 182, 26, name, size=7.0, anchor="m", anim=2)
        sc.text(580, y, 44, 26, pop, size=6.8, anchor="m", font=FONT_DATA, anim=2)
        sc.text(628, y, 36, 26, lit, size=6.8, anchor="m", font=FONT_DATA, anim=2)
        col = {"Fragile": C["amber"], "Stable": C["green"], "Hostile": C["maroon_mid"]}[tier]
        sc.text(668, y, 58, 26, tier, size=6.6, bold=True, color=col, anchor="m", font=FONT_DATA, anim=2)
        sc.text(730, y, 196, 26, eng, size=6.8, anchor="m", anim=2)
    # score block (Option 10 numbers from the analysis)
    score_rows = [("GOVERNANCE", 4.5, "Closest government of any option"),
                   ("SECURITY", 3.4, "Kunar axis still split — Chitral cut from Dir"),
                   ("SOCIO-ECONOMIC", 1.9, "Chitral and D.I. Khan lack an engine of scale")]
    for i, (name, val, note) in enumerate(score_rows):
        y = 322 + i * 30
        sc.rect(366, y, 568, 26, fill=C["white"], line=C["grey_line"], lw=0.6, anim=3)
        sc.rect(366, y, 92, 26, fill=[C["navy"], C["maroon"], C["green"]][i], lw=0, anim=3)
        sc.text(366, y, 92, 26, name, size=6.0, bold=True, color=C["white"], align="c", anchor="m",
                font=FONT_DATA, anim=3)
        sc.text(462, y, 24, 26, f"{val:g}", size=7.4, bold=True, color=C["white"] if False else C["ink"], anchor="m",
                font=FONT_DATA, anim=3)
        sc.text(490, y, 440, 26, note, size=7.0, anchor="m", anim=3)
    sc.rect(366, 418, 568, 44, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=4)
    sc.text(378, 424, 544, 32,
            "DOVETAIL 9.8 / 15 — proximity converges, security and economy do not. Route: Article 239(4), two-thirds of "
            "both Houses. Senate 96 → 211.", size=7.8, anim=4, lh=1.02, space_after=0)
    sc.rect(366, 470, 568, 28, fill=C["green_deep"], lw=0, radius=3, anim=5)
    sc.text(378, 470, 544, 28, "Why this map: it answers Chitral's distance and DI Khan's size, and keeps every corridor "
                               "inside one authority — except the Kunar axis.", size=7.2, color=C["white"], anchor="m",
            anim=5, space_after=0)
    kit.footnote(sc, "Scores: three-lens model on 34 districts (1–5 each). Census 2023. Option numbering as in the Three-Lens paper.",
                 y=506, w=908)
    sc.note("This is the map the deck argues for as the end state — but not on day one. The next slide is the route.")
    sc.group()
    return sc


def s32_recommendation(sc):
    slide_sc, top = slide_x("RECOMMENDATION — CONVERGE, THEN CONSTITUTE", "PART III · THE FIRST PRESCRIPTION IN THE DECK", 32)
    sc = slide_sc
    stages = [
        ("STAGE I · 0–2 YEARS", "CONVERGE", [
            "Empowered divisions by KP law and budget — no amendment",
            "Area development secretariat in five corridor wings",
            "Kohat–Hangu–Orakzai–Kurram working board with Peshawar",
            "Karak grouped with the southern oil and gas belt"], C["green"]),
        ("STAGE II · 2–4 YEARS", "CONSOLIDATE", [
            "Four regional secretariats on the convergent map",
            "Ring-fenced regional budgets, published milestones",
            "District-wise exit from emergency on the Stability Index",
            "FATA commission and transitional justice in place"], C["gold"]),
        ("STAGE III · 5 YEARS +", "CONSTITUTE", [
            "Six provinces (Option 10) only through the gate",
            "Gate: Stability Index ≥ 60, KP Assembly two-thirds,",
            "national package agreed and Senate recomposition costed",
            "If only one split: Hazara province + three secretariats"], C["maroon"]),
    ]
    for i, (head, verb, items, colour) in enumerate(stages):
        x = 26 + i * 306
        sc.rect(x, 104, 294, 40, fill=colour, lw=0, radius=4, anim=1)
        sc.text(x + 10, 106, 274, 14, head, size=7.2, bold=True, color="F2EDE0", font=FONT_DATA, anim=1)
        sc.text(x + 10, 118, 274, 22, verb, size=14.4, bold=True, color=C["white"], font=FONT_HEAD, anim=1)
        for j, item in enumerate(items):
            y = 152 + j * 52
            sc.rect(x, y, 294, 46, fill=C["white"], line=C["grey_line"], lw=0.7, radius=3, anim=2 + i)
            sc.text(x + 10, y + 5, 274, 38, item, size=7.6, anim=2 + i, lh=1.0, space_after=0)
    # gate diagram
    sc.rect(26, 372, 448, 96, fill=C["green_deep"], lw=0, radius=4, anim=4)
    sc.text(38, 378, 424, 14, "THE GATE — THREE KEYS, ALL REQUIRED", size=8.4, bold=True, color=C["gold"],
            font=FONT_DATA, anim=4)
    for i, (k, v) in enumerate([("INDEX", "≥ 60 on the KP Stability Index"), ("ASSEMBLY", "two-thirds of KP members"),
                                ("PACKAGE", "federal finance + Senate costed")]):
        yy = 398 + i * 22
        sc.text(38, yy, 60, 18, k, size=6.6, bold=True, color=C["gold"], font=FONT_DATA, anim=4)
        sc.text(104, yy, 356, 18, v, size=7.4, color=C["white"], anim=4, space_after=0)
    sc.rect(490, 372, 444, 96, fill=C["maroon_pale"], line=C["maroon_mid"], lw=0.9, radius=4, anim=5)
    sc.text(502, 378, 420, 14, "REJECTED — AND WHY", size=8.2, bold=True, color=C["maroon"], font=FONT_DATA, anim=5)
    sc.text(502, 394, 420, 68,
            "Any unit made of the merged districts alone (Options 3 as drawn, and 12). It cuts every border corridor at "
            "its mid-point and severs each district from the market town its economy faces.", size=7.8, anim=5,
            lh=1.02, space_after=0)
    kit.callout(sc, 26, 476, 908, 26,
                "Converge administratively now, constitute only when the three lenses hold and the political gate is "
                "open. That is Option 14 — and it is Stage I of Option 1.", size=8.2, anim=6)
    sc.note("The recommendation, stated once: Option 14 sequencing with Option 10 as the constitutional destination. "
            "Nothing is constituted before the gate.")
    sc.group()
    return sc


def build(add):
    add(s23_divider)      # 23
    add(s24_three_lenses)  # 24
    add(s25_lens1)        # 25
    add(s26_lens2)        # 26
    add(s27_lens3)        # 27
    add(s28_convergence)  # 28
    add(s29_matrix)       # 29
    add(s30_gallery)      # 30
    add(s31_six_map)      # 31
    add(s32_recommendation)  # 32
