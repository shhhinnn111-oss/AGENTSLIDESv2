"""Part I — frame and diagnosis. Analysis only: no recommendation appears here."""
from __future__ import annotations

import kit
import kpgeo
from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD
from scaffold import back_pill, section_divider
from scaffold import slide as slide_x

SEC = "PART I · WHERE WE ARE AND WHY — DIAGNOSIS, NO PRESCRIPTION"


def s01_title(sc):
    sc.rect(0, 0, 960, 540, fill=C["green_deep"], lw=0)
    # emerald field with a faint topographic weave
    for i in range(26):
        sc.line(0, 120 + i * 17, 960, 92 + i * 17, color="2A5236", lw=0.8, arrow=False)
    sc.image(kit.EMBLEM, 64, 54, 84, 84)
    sc.text(64, 160, 620, 18, "NATIONAL SECURITY PAPER  ·  NSWC 27  ·  KHYBER PAKHTUNKHWA",
            size=10.5, bold=True, color=C["gold"], font=FONT_HEAD)
    sc.text(64, 186, 640, 110, "A STABILITY PLAN\nFOR KP", size=46, bold=True, color=C["white"],
            font=FONT_HEAD, lh=0.92, space_after=0)
    sc.rect(64, 306, 120, 4, fill=C["gold"], lw=0)
    sc.text(64, 326, 560, 60,
            "A draft plan that lays a possible path to closure — diagnosis first, then the bridge "
            "between means and ends.", size=12.5, color="D9E5D6", italic=True, lh=1.12, space_after=0)
    # horizon bar
    pips = [("PAST 5 YEARS", "2021 – 2026"), ("PRESENT", "OCT 2026"), ("NEXT 5 YEARS", "2027 – 2032")]
    for i, (a, b) in enumerate(pips):
        x = 64 + i * 168
        sc.rect(x, 400, 150, 46, fill="25492F", line="3E6B4A", lw=0.8, radius=3)
        sc.text(x + 8, 406, 134, 14, a, size=8.6, bold=True, color=C["gold"], font=FONT_DATA)
        sc.text(x + 8, 422, 134, 18, b, size=11.5, bold=True, color=C["white"], font=FONT_HEAD)
    sc.text(64, 470, 560, 30,
            "Span: the last five years of diagnosis, the next five years of delivery. "
            "Longer clocks run underneath.", size=8.6, color="A9C0A6", italic=True, space_after=0)
    # right: six-province ghost map with province names on the regions
    kit.kp_map(sc, (626, 96, 320, 372), kit.fill_dim(keep=()), labels=False, province_lines=True,
               district_lines=False, label_size=5)
    for pid, name, _sub in kpgeo.PROVINCES:
        g = kpgeo.province_geom(pid)
        lon, lat = kpgeo.centre(g)
        px, py, _ = kit._to_pt(lon, lat, (626, 96, 320, 372))
        short = {"CHITRAL": "CHITRAL", "MALAKAND": "MALAKAND", "HAZARA": "HAZARA",
                 "CENTRAL KP": "CENTRAL", "BANNU + KARAK": "BANNU\n+ KARAK", "D.I. KHAN": "D.I.\nKHAN"}[name]
        sc.text(px - 34, py - 8, 68, 16, short, size=7.0, bold=True, color=C["green_deep"],
                align="c", anchor="m", font=FONT_DATA, lh=0.9, space_after=0)
    sc.text(626, 470, 320, 30,
            "Six proposed provinces, one campaign. Every region is a door back to the same plan.",
            size=7.6, italic=True, color="A9C0A6", align="c", space_after=0)
    sc.rect(0, 528, 960, 12, fill=C["green"], lw=0)
    sc.text(24, 528, 620, 12, "STABILITY PLAN FOR KP  ·  DRAFT FOR CI REVIEW", size=7,
            bold=True, color=C["white"], anchor="m", font=FONT_DATA)
    sc.text(700, 528, 236, 12, "MAPS: OCHA ADM2 · CENSUS 2023", size=7, color="CFE0CF",
            align="r", anchor="m", font=FONT_DATA)
    sc.note("Open on the end state, not on violence. The deck is a draft plan, not a strategy paper: "
            "diagnosis in Part I–II, options in Part III, prescriptions from Part IV.")
    sc.group()
    return sc


def s02_programme(sc):
    slide_sc, top = slide_x("PROGRAMME OF WORK", "HOW THIS DECK RUNS · ANALYSIS FIRST, PRESCRIPTIONS SECOND", 2,
                          hub=False)
    sc = slide_sc
    kit.banner(sc, 26, 100, 908, 24, "Two halves, one path to closure — every measure carries an owner, a district, a date and a KPI",
               fill=C["green"], size=9.4, anim=1)
    cols = [
        ("PART I", "WHERE WE ARE", "Diagnosis only", C["slate"],
         ["Strategic environment", "KP as six different problems", "Three clocks and the collision", "Institutional and fiscal deficits"], "No recommendation appears in Part I."),
        ("PART II", "WHY IT PERSISTS", "The tumour, not the fever", C["maroon"],
         ["Four pathologies", "The consolidation void", "Emergency without conversion", "What 2014 shows us"], "Ends with the problem statement."),
        ("PART III", "WHAT IS POSSIBLE", "Six provinces, three lenses", C["navy"],
         ["14 options, 34 districts", "Governance · security · economy", "Convergence and redraw", "Scale of the choice"], "Options costed, not yet chosen."),
        ("PART IV", "WHERE WE GO", "The plan", C["green"],
         ["One master campaign slide", "Seven lines of effort", "Six regional campaigns", "Measurement and gates"], "Prescription, owned and dated."),
    ]
    cw = 214
    for i, (part, name, sub, colour, items, foot) in enumerate(cols):
        x = 26 + i * (cw + 12)
        sc.rect(x, 132, cw, 322, fill=C["white"], line=C["grey_line"], lw=0.9, radius=4, shadow=True,
                anim=2)
        sc.rect(x, 132, cw, 44, fill=colour, lw=0, radius=4, anim=2)
        sc.text(x + 10, 136, cw - 20, 14, part, size=7.6, bold=True, color="F0E6C8", font=FONT_DATA, anim=2)
        sc.text(x + 10, 148, cw - 20, 18, name, size=12.4, bold=True, color=C["white"], font=FONT_HEAD, anim=2)
        sc.text(x + 10, 182, cw - 20, 16, sub, size=8.8, italic=True, color=colour, font=FONT_HEAD, anim=3)
        for j, item in enumerate(items):
            yy = 204 + j * 44
            sc.text(x + 10, yy, cw - 20, 36, "—  " + item, size=8.5, anim=3, lh=1.02)
        sc.rect(x + 10, 398, cw - 20, 0.8, fill=C["grey_line"], lw=0, anim=3)
        sc.text(x + 10, 404, cw - 20, 34, foot, size=7.4, italic=True, color=C["grey"], anim=3)
    kit.banner(sc, 26, 464, 908, 26,
               "Optical breaks separate diagnosis from prescription. Nothing in Parts I–III recommends; everything in Part IV does.",
               fill=C["cream"], color=C["green_deep"], size=9, anim=4, line=C["green_soft"], lw=0.8)
    kit.footnote(sc, "Programme follows CI guidance: a draft plan, empirical diagnosis, the HOW, and measurement.", y=496)
    sc.note("Set the contract with the audience: they will not hear a recommendation until Part IV. "
            "The options chapter is scored, not argued.")
    sc.group()
    return sc


def s03_timescale(sc):
    slide_sc, top = slide_x("FOUR CLOCKS, ONE PLAN", SEC, 3)
    sc = slide_sc
    sc.text(26, 98, 620, 34,
            "A five-year plan is a short-clock instrument. It must pacify on the short clock and "
            "transform on the long one — at the same time.", size=10.4, italic=True, color=C["green_deep"],
            anim=1, lh=1.1)
    clocks = [
        ("5 – 15 YEARS", "The plan horizon", "Pacify, hold, devolve, sustain. This deck.", C["green"], 0.34),
        ("50 YEARS", "The Afghan conflict", "Sanctuaries, FAK, abandoned weapons, cross-border kinship.", C["maroon_mid"], 0.52),
        ("70 YEARS", "State corrections since 1947", "Tribal status, FCR, merger 2018, Articles 232 / 234.", C["navy"], 0.70),
        ("1,000 YEARS", "Societal transition", "Honour, jirga, dispute resolution, the social contract.", C["slate"], 0.92),
    ]
    for i, (span, name, body, colour, frac) in enumerate(clocks):
        y = 140 + i * 72
        sc.rect(26, y, 540, 62, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, shadow=True, anim=2)
        sc.rect(26, y, 4, 62, fill=colour, lw=0, anim=2)
        sc.text(40, y + 6, 120, 16, span, size=9.6, bold=True, color=colour, font=FONT_DATA, anim=2)
        sc.text(40, y + 24, 300, 16, name, size=11.4, bold=True, color=C["green_deep"], font=FONT_HEAD, anim=2)
        sc.text(40, y + 42, 510, 18, body, size=8.2, anim=2)
        # bar in the horizon column
        bar_x, bar_w = 600, 300
        sc.rect(bar_x, y + 20, bar_w, 12, fill=C["grey_pale"], lw=0, anim=3)
        sc.rect(bar_x, y + 20, bar_w * frac, 12, fill=colour, lw=0, anim=3)
        sc.text(bar_x, y + 34, bar_w, 12, f"relative weight on the outcome", size=6.6, color=C["grey"], anim=3)
    # the sequence strip
    kit.banner(sc, 26, 432, 908, 20, "PRUDENT SEQUENCE — each block is a gate, not a calendar", fill=C["green"],
               size=8.6, anim=4)
    seq = [("0–2 YRS", "Pacify irreconcilables\nDay-one civil entry"),
           ("2–5 YRS", "Hold · devolve\nHandover by metrics"),
           ("5–10 YRS", "Institutionalise\nProvinces after consensus"),
           ("10–15 YRS", "Sustain\nResidual threat under ordinary law")]
    bw = 908 / 4
    for i, (yr, txt) in enumerate(seq):
        x = 26 + i * bw
        sc.rect(x, 456, bw - 6, 44, fill=C["cream"], line=C["green_soft"], lw=0.8, radius=2, anim=4)
        sc.text(x + 8, 460, bw - 20, 13, yr, size=8.4, bold=True, color=C["green"], font=FONT_DATA, anim=4)
        sc.text(x + 8, 474, bw - 20, 24, txt, size=7.8, anim=4, lh=1.0)
    kit.footnote(sc, "Short clocks deliver stability. Long clocks decide whether it lasts. Both start on day one.", y=505)
    sc.note("This is the answer to 'why 2014?' and to 'how long?'. Four clocks run at once; the plan only "
            "controls the shortest one, but ignores none.")
    sc.group()
    return sc


def s04_ci_rules(sc):
    slide_sc, top = slide_x("WORKING RULES FOR EVERY MEASURE", "THE CI FRAMEWORK — APPLIED TO EVERY SLIDE THAT FOLLOWS", 4)
    sc = slide_sc
    rules = [
        ("DIAGNOSE BEFORE PRESCRIBING", "Analysis holds no recommendation. Prescriptions sit from Part IV.", C["slate"]),
        ("FIND THE TUMOUR", "Symptom = a militant act. Cause = the void, reversed policy, absent consensus, illicit money.", C["maroon"]),
        ("MEANS TO ENDS", "Every measure names who, what, district, date, KPI, mid-state and end state.", C["navy"]),
        ("DISSECT KP", "Six regions, not one province. North and south need different medicine.", C["green"]),
        ("PACIFY · HOLD · TRANSFORM", "Short clock pacifies, mid clock holds, long clock transforms society.", C["green_mid"]),
        ("MEASURE FEDERAL TO DISTRICT", "KPIs at every tier; reprioritise on the KP Stability Index.", C["slate"]),
        ("CIVIL LEAD", "Army as enabler. Governance inside 90 days of any operation.", C["green_deep"]),
        ("TEST EVERY LINE", "Does it move a district toward ordinary policing and civil administration?", C["maroon_mid"]),
    ]
    for i, (t, b, colour) in enumerate(rules):
        r, c = divmod(i, 2)
        x = 26 + c * 456
        y = 100 + r * 70
        sc.rect(x, y, 444, 62, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1 + r)
        sc.rect(x, y, 4, 62, fill=colour, lw=0, anim=1 + r)
        sc.text(x + 14, y + 7, 250, 14, t, size=9.2, bold=True, color=colour, font=FONT_HEAD, anim=1 + r)
        sc.text(x + 14, y + 23, 416, 34, b, size=8.8, anim=1 + r, lh=1.02)
    kit.banner(sc, 26, 392, 908, 44,
               "[[h]]A plan is judged by whether it changes what happens in a district on a Tuesday[[/h]] — "
               "not by the elegance of its design.",
               fill=C["green_pale"], color=C["green_deep"], size=12, anim=5, line=C["green_soft"], lw=0.8,
               italic=True)
    sc.text(26, 452, 908, 30,
            "These eight rules are the yardstick for the deck. Any slide that cannot name its district, its owner "
            "and its measure is a slogan, not a measure.", size=8.6, italic=True, color=C["grey"], anim=5)
    kit.footnote(sc, "CI guidance, 26 Nov: problem statement, HOW, KPIs and benchmarks, differentiated KP, diff solutions for the south.", y=492)
    sc.note("Explicit contract with the CI: these are the rules the overhaul is written against, line by line.")
    sc.group()
    return sc


def s05_what_is_stabilisation(sc):
    slide_sc, top = slide_x("STABILISATION IS A CLINICAL STATE, NOT A SLOGAN", "DEFINITIONS · STABILISATION · STABILITY · PEACEBUILDING · PACIFICATION", 5)
    sc = slide_sc
    sc.rect(26, 100, 420, 172, fill=C["green_pale"], line=C["green_soft"], lw=0.8, radius=4, anim=1)
    sc.text(38, 108, 396, 16, "THE YARDSTICK", size=9.4, bold=True, color=C["green"], font=FONT_HEAD, anim=1)
    sc.text(38, 128, 396, 136,
            "People of KP can live, travel, trade, educate their children and seek justice through "
            "accountable civilian institutions, without relying on armed groups or extraordinary "
            "measures. Residual threats are handled by [[h]]ordinary law[[/h]].",
            size=11.2, color=C["green_deep"], anim=1, lh=1.12)
    stages = [
        ("STABILISATION", "The bleeding stops.", "Violence is contained. The patient is alive, but on support.", C["maroon_mid"], 0.30),
        ("STABILITY", "The patient sits up.", "Authority is accepted because it delivers. Function without support.", C["amber"], 0.55),
        ("PEACEBUILDING", "The long repair.", "Rehabilitation, reintegration, rebuilding the trust tissue.", C["green_mid"], 0.80),
        ("PACIFICATION", "Sedation only.", "Symptoms muted, disease untouched. [[h]]KP has been sedated repeatedly.[[/h]]", C["slate"], 0.15),
    ]
    for i, (name, line, body, colour, frac) in enumerate(stages):
        y = 100 + i * 56
        sc.rect(470, y, 464, 48, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, shadow=True, anim=2)
        sc.rect(470, y, 4, 48, fill=colour, lw=0, anim=2)
        sc.text(482, y + 5, 150, 14, name, size=9.6, bold=True, color=colour, font=FONT_HEAD, anim=2)
        sc.text(482, y + 21, 170, 14, line, size=8.6, bold=True, italic=True, anim=2)
        sc.text(640, y + 5, 286, 40, body, size=8.2, anim=2, lh=1.02)
    sc.rect(26, 286, 420, 106, fill=C["maroon_pale"], line=C["maroon_mid"], lw=0.8, radius=4, anim=3)
    sc.text(38, 294, 396, 14, "WHY THE WORD MATTERS", size=9.2, bold=True, color=C["maroon"], font=FONT_HEAD, anim=3)
    sc.text(38, 312, 396, 76,
            "Stabilisation, stability, peacebuilding and pacification are clinical terms, not synonyms. "
            "Confusing them is how a province gets sedated for two decades and called stable.",
            size=9.4, color=C["maroon"], anim=3, lh=1.08)
    kit.banner(sc, 26, 408, 908, 52,
               "THE TEST FOR EVERY MEASURE THAT FOLLOWS — does it move a district closer to ordinary law, "
               "or does it extend the emergency by another year?", fill=C["green"], size=11.4, anim=4)
    kit.footnote(sc, "Definition carried from the NSP deck, slide 16; CI direction: stay away from abstract assertions.", y=472)
    sc.note("Define the end state before anything else. Every later slide is judged against this paragraph.")
    sc.group()
    return sc


def s06_assets(sc):
    slide_sc, top = slide_x("THE ASSETS ARE REAL — THE SECURITY DEFICIT HOLDS THEM HOSTAGE", "PROLOGUE · KP'S CASE FOR NORMALISATION", 6)
    sc = slide_sc
    tiles = [
        ("40.9 Mn", "people — a workforce, not a problem", C["green"]),
        ("13%", "of Pakistan's landmass", C["green_mid"]),
        ("US$ 939 Bn", "gross in-situ mineral value", C["gold"]),
        ("419,000", "additional mining jobs available — 1.7× today", C["amber"]),
    ]
    for i, (v, l, colour) in enumerate(tiles):
        kit.stat(sc, 26 + i * 172, 100, 160, 74, v, l, accent=colour, value_size=19,
                 value_color=colour if colour != C["gold"] else C["green"], anim=1)
    kit.bar_chart(sc, 40, 222, 258, 126,
                  [("Malakand", 305), ("Peshawar", 233), ("Kohat", 114), ("Hazara", 105),
                   ("Bannu", 72), ("D.I. Khan", 65), ("Mardan", 45)],
                  horizontal=True, colour=C["green"], label_w=66, size=7.4, value_size=7.2, anim=2,
                  max_val=340)
    sc.text(40, 204, 270, 14, "MINERAL VALUE BY DIVISION, US$ BN", size=7.4, bold=True, color=C["green"], font=FONT_DATA, anim=2)
    kit.bar_chart(sc, 330, 222, 258, 126,
                  [("Malakand", 114), ("Peshawar", 83), ("Kohat", 75), ("Hazara", 47),
                   ("D.I. Khan", 42), ("Bannu", 43), ("Mardan", 15)],
                  horizontal=True, colour=C["navy"], label_w=66, size=7.4, value_size=7.2, anim=2,
                  max_val=128)
    sc.text(330, 204, 280, 14, "ADDITIONAL JOBS THE LISTED DISTRICTS CAN ABSORB, '000", size=7.4, bold=True,
            color=C["navy"], font=FONT_DATA, anim=2)
    # merged districts callout
    sc.rect(614, 204, 320, 144, fill=C["cream"], line=C["gold"], lw=1.0, radius=4, anim=3)
    sc.text(626, 210, 296, 16, "THE MERGED DISTRICTS' SHARE", size=8.6, bold=True, color=C["green"], font=FONT_DATA, anim=3)
    for i, (a, b) in enumerate([("39%", "of gross mineral value"), ("37%", "of new jobs"),
                                ("26%", "of today's workforce")]):
        yy = 230 + i * 36
        sc.text(626, yy, 60, 22, a, size=15, bold=True, color=C["maroon_mid"], font=FONT_HEAD, anim=3)
        sc.text(690, yy + 4, 240, 20, b, size=8.8, anim=3)
    kit.callout(sc, 614, 356, 320, 44,
                "Security, jurisdiction and local stakes — not geology — are the binding constraints.",
                fill=C["maroon"], size=8.6, anim=4)
    kit.banner(sc, 26, 356, 568, 44,
               "Every figure on this slide is held hostage by the same thing: a security deficit that "
               "stops the state from delivering.", fill=C["green_pale"], color=C["green_deep"], size=9.4,
               anim=4, line=C["green_soft"], lw=0.8, italic=True)
    kit.kp_map(sc, (24, 404, 300, 112), kit.fill_provinces(), labels=False, province_lines=True,
               district_lines=False)
    sc.text(336, 410, 600, 96,
            "Read the two charts together. Value and jobs sit where the state is weakest. "
            "Merged districts hold the largest share of both and the smallest share of the workforce — "
            "[[h]]a dividend announced in 2018 and still not paid in 2026[[/h]].", size=9.4, anim=5, lh=1.12)
    kit.footnote(sc, "Division data as in the NSP deck; workforce and small-scale mining workers: Dawn (Apr 2025), mine owners' count.", y=516)
    sc.note("Open the diagnosis with assets, not grievances — the province is a case for normalisation, "
            "not a charity. Then show that the case is blocked by security, jurisdiction and stakes.")
    sc.group()
    return sc


def s07_timeline_discontinuity(sc):
    slide_sc, top = slide_x("STABILITY COLLAPSED AT EACH CHANGE OF COMMAND, NOT EACH CHANGE OF ENEMY",
                          "POLICY DISCONTINUITY · 1839 → 2026", 7, title_w=800)
    sc = slide_sc
    nodes = [("1839–42", "1st Anglo-Afghan war"), ("1893", "Durand Line"), ("1901", "FCR regime"),
             ("1947", "Pakistan"), ("1979", "Soviet invasion"), ("1994–96", "Taliban 1.0"),
             ("2001", "9/11"), ("2004–09", "Militancy surge"), ("2014–15", "Zarb-e-Azb"),
             ("2018", "FATA merger"), ("2021", "Taliban 2.0"), ("2026", "Intervention")]
    # stability band
    sc.rect(26, 104, 908, 74, fill=C["grey_pale"], lw=0)
    for i, lbl in enumerate(["V. HIGH", "HIGH", "MODERATE", "LOW"]):
        sc.text(30, 106 + i * 18, 60, 12, lbl, size=6.4, color=C["grey_mid"], font=FONT_DATA)
    kit.timeline(sc, 96, 156, 826, nodes, colour=C["maroon_mid"], size=6.6, year_size=7.4,
                 height=80, dot=3.0, anim=1, alt=True)
    # saw-tooth stability line above
    pts = []
    n = len(nodes)
    for i in range(n):
        x = 96 + 826 * i / (n - 1)
        dip = 30 if i % 3 == 2 else 12
        pts.append((x, 108 + (18 if i % 2 else 2) + dip * 0.3))
    for a, b in zip(pts, pts[1:]):
        sc.line(a[0], a[1], b[0], b[1], color=C["green"], lw=1.6, arrow=False, anim=1)
    sc.text(96, 100, 500, 12, "STABILITY (SCHEMATIC)", size=6.8, bold=True, color=C["green"], font=FONT_DATA, anim=1)
    # the 2021-26 window
    sc.rect(742, 92, 192, 92, fill=None, line=C["gold"], lw=1.2, dash="dash", anim=2)
    sc.text(744, 84, 192, 12, "THE DIAGNOSTIC WINDOW — LAST 5 YEARS", size=6.6, bold=True, color=C["gold"],
            font=FONT_DATA, anim=2)
    kit.callout(sc, 26, 240, 440, 96,
                "The lesson in the record: reform is set aside whenever a new government or command "
                "arrives. Gradual reform needs longer duration and phasing.",
                fill=C["maroon"], size=9.6, anim=3)
    sc.rect(478, 240, 456, 96, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=3)
    sc.text(490, 246, 430, 14, "THE FIX, THEN DEPLOY, THEN DELIVER", size=8.6, bold=True, color=C["green"],
            font=FONT_DATA, anim=3)
    for i, (a, b) in enumerate([("FIX", "Repair the instrument: policy, command, law, budget."),
                                ("DEPLOY", "Apply it where the threat is, in sequence, without a reset."),
                                ("DELIVER", "Hold the gain with civil presence and let it compound.")]):
        sc.text(490, 264 + i * 22, 40, 16, a, size=7.8, bold=True, color=C["maroon_mid"], font=FONT_DATA, anim=3)
        sc.text(532, 264 + i * 22, 390, 18, b, size=8.2, anim=3)
    # three clocks reminder
    kit.banner(sc, 26, 352, 908, 40,
               "WHY 2014 IS NOT THE STARTING POINT — 2014 was a kinetic success inside a united nation. "
               "2026 is a divided nation inside a consolidating threat. The comparison that matters is not year on year; "
               "it is cohesion on cohesion.", fill=C["green"], size=8.8, anim=4)
    # continuity chart of plans
    sc.text(26, 404, 440, 14, "PLANS SINCE 2014 — EACH SUPERSEDED BEFORE ITS METRICS MATURED", size=8, bold=True,
            color=C["green"], font=FONT_DATA, anim=5)
    plans = [("NAP 2014", "20 points"), ("Revised NAP", "National Action Plan refresh"),
             ("KP PAP", "84 points"), ("NACTA CVE", "policy document"),
             ("Paigham-e-Pakistan", "narrative"), ("Azm-e-Istehkam 2024", "kinetic re-set"),
             ("NSP 2026/27", "this paper")]
    for i, (name, sub) in enumerate(plans):
        x = 26 + i * 130
        sc.rect(x, 422, 122, 40, fill=C["cream"] if i < 6 else C["green_pale"], line=C["gold"] if i == 6 else C["grey_line"],
                lw=1.0 if i == 6 else 0.6, radius=2, anim=5)
        sc.text(x + 5, 426, 112, 14, name, size=7.6, bold=True, color=C["green_deep"], anim=5)
        sc.text(x + 5, 440, 112, 18, sub, size=6.6, color=C["grey"], anim=5)
    kit.footnote(sc, "Timeline as in the NSP deck (slide 27); plans since 2014 per the backup slides on NAP, KP PAP and Azm-e-Istehkam.", y=470)
    sc.note("Answer 'why 2014?' directly: 2014 is the wrong baseline for cohesion, the right baseline for kinetics. "
            "The pattern to break is policy discontinuity at every change of command.")
    sc.group()
    return sc


def s08_two_maps(sc):
    slide_sc, top = slide_x("KP IS NOT ONE PROVINCE — IT IS SIX DIFFERENT PROBLEMS",
                            "DIFFERENTIATED KP · THE SAME 34 DISTRICTS, READ FOUR WAYS", 8, title_w=800)
    sc = slide_sc
    maps = [
        ("1 · THREAT TIER, 2024–26", kit.fill_tier(),
         [(kpgeo.TIER_COLOURS[k], kpgeo.TIER_NAMES[k]) for k in (1, 2, 3, 4)],
         "Hostile districts cluster in the west and south."),
        ("2 · LITERACY, CENSUS 2023", kit.fill_literacy(),
         [("#8C2F39", "< 30%"), ("#C0662F", "30–45%"), ("#C9B037", "45–60%"), ("#2D6A4F", "> 60%")],
         "The gap runs 19% to 77%."),
        ("3 · ADMINISTRATIVE LEGACY", kit.fill_legacy(),
         [(kpgeo.LEGACY_FILL["Settled"], "Settled"), (kpgeo.LEGACY_FILL["PATA"], "PATA (ex-states)"),
          (kpgeo.LEGACY_FILL["FATA"], "FATA (merged 2018)")],
         "Three legal histories in one province."),
        ("4 · SIX PROVINCES, THREE LENSES", kit.fill_provinces(),
         [(kpgeo.PROVINCE_COLOURS[p], n.title()) for p, n, _s in kpgeo.PROVINCES],
         "Where all three lenses converge."),
    ]
    for i, (title, fill, legend_items, note) in enumerate(maps):
        x = 22 + (i % 2) * 246
        y = 100 + (i // 2) * 210
        sc.text(x, y, 230, 12, title, size=7.6, bold=True, color=C["green"], font=FONT_DATA, anim=1 + i // 2)
        kit.kp_map(sc, (x, y + 13, 168, 150), fill, labels=(i == 3), label_size=3.9,
                   province_lines=(i == 3), district_lines=(i != 3), anim=1 + i // 2)
        kit.legend(sc, x + 172, y + 16, legend_items, size=5.6, sw=6, sh=5.5, gap=3, rows=4, item_w=36)
        sc.text(x, y + 166, 240, 22, note, size=6.4, italic=True, color=C["grey"], anim=1 + i // 2,
                lh=0.98, space_after=0)
    # right column: the dissection
    sc.rect(516, 100, 418, 192, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=4)
    sc.text(528, 106, 394, 16, "THE DISSECTION THE CI ASKED FOR", size=9.0, bold=True, color=C["green"],
            font=FONT_HEAD, anim=4)
    pairs = [
        ("NORTH & FRINGE", "Chitral, Malakand, Hazara. Distance and neglect; Chitral's problem is "
                           "[[h]]connectivity, not clearance[[/h]]. Torghar and the eastern districts need administrative "
                           "fixes before they become security problems.", C["green_mid"]),
        ("SOUTH", "Kohat, Bannu, DI Khan and the merged districts. Deep deprivation and a sense of being left behind. "
                  "Mehsud–Wazir rivalry, Kurram's sectarian fault line and Tirah's narcotics economy "
                  "[[h]]defeat a single provincial template[[/h]].", C["maroon"]),
        ("WHO IS BETTER OFF", "Afridi and Mohmand areas of Khyber are better off than Wazir and Suleman Khel areas. "
                              "The blessed and the un-blessed sit inside one budget line.", C["navy"]),
    ]
    for i, (head, body, colour) in enumerate(pairs):
        y = 124 + i * 55
        sc.text(528, y, 110, 12, head, size=7.2, bold=True, color=colour, font=FONT_DATA, anim=4)
        sc.text(528, y + 12, 396, 42, body, size=7.4, anim=4, lh=0.98, space_after=0)
    sc.rect(516, 300, 418, 120, fill=C["cream"], line=C["gold"], lw=0.9, radius=4, anim=5)
    sc.text(528, 306, 394, 14, "THE HISTORY THAT EXPLAINS THE ASYMMETRY", size=8.2, bold=True, color=C["green"],
            font=FONT_DATA, anim=5)
    sc.text(528, 322, 394, 94,
            "Invaders came through the Khyber and Attock and went on to Multan and Gujarat. The north was on the road; "
            "the south was the cul-de-sac. Northern tribes learned to bargain with power. The south was left with the bill "
            "and no bargain. Add a 50-year Afghan war fought partly on southern soil, and deprivation becomes structural, "
            "not cultural.", size=7.6, anim=5, lh=1.0, space_after=0)
    kit.footnote(sc, "PBS Census 2023; threat tiers from 2024–25 CTD / PICSS / CRSS incident data; legacy per the 25th Amendment; "
                     "district matrix in Part III.", y=430, w=908)
    sc.note("The single most important analytical slide: one budget, four realities. North and south need different "
            "medicine, and saying so is a delivery constraint, not a political statement.")
    sc.group()
    return sc


def s09_poverty_fault(sc):
    slide_sc, top = slide_x("POVERTY CLUSTERS ON THE MILITANCY BELT AND THE MALAKAND FRINGE",
                            "DIFFERENTIATED KP · THE FAULT LINE IS NOT A BORDER", 9, title_w=800)
    sc = slide_sc
    data = [("Khyber", 52.0), ("Buner", 49.9), ("Lakki Marwat", 45.1), ("Bajaur", 40.2), ("DI Khan", 40.1),
            ("Bannu", 39.1), ("N Waziristan", 34.8), ("Torghar", 30.0), ("Shangla", 27.0), ("Kohistan", 21.9)]
    sc.text(30, 100, 430, 14, "POVERTY RATE BY DISTRICT, PER CENT", size=7.6, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=1)
    kit.bar_chart(sc, 30, 120, 430, 214, data, colour=C["maroon_mid"], size=6.6, value_size=6.8,
                  anim=1, max_val=58, gap=0.5)
    # map of the ten poorest, with the reading
    poorest = {"Khyber", "Buner", "Lakki Marwat", "Bajaur", "Dera Ismail Khan", "Bannu",
               "North Waziristan", "Tor Ghar", "Shangla", "Kohistan"}
    kit.kp_map(sc, (24, 340, 178, 140), kit.fill_one(C["maroon_mid"], highlight=poorest),
               labels=False, province_lines=False, district_lines=True, anim=3)
    sc.text(212, 350, 262, 100,
            "The ten poorest districts, mapped. Set them against the threat map on the previous page: "
            "[[h]]the fault line runs where the state is thinnest, not where the border is.[[/h]]\n"
            "That is why a province-wide template fails — and why the plan is built region by region.",
            size=7.8, anim=3, lh=1.04, space_after=4)
    panels = [
        ("READ IT AS A FAULT LINE, NOT A RANKING",
         "Southern militancy districts and the Malakand fringe score higher than the settled core. Poverty and insecurity "
         "overlap; neither explains the other alone. Treating either as the single cause produces a plan that fixes nothing.", C["maroon"]),
        ("CONNECTIVITY, NOT CLEARANCE",
         "Chitral and the northern fringe suffer from distance and neglect. They need roads, staff and services before any "
         "security framing. A clearance-first plan aimed at them spends money on the wrong problem.", C["navy"]),
        ("THE ONLY LIKE-FOR-LIKE COMPARISON",
         "Abbottabad 77% literacy against Kolai Palas 19% — a 58-point gap inside one province, and often inside one division. "
         "No redrawing of boundaries closes that gap. [[h]]Only ring-fenced budgets do.[[/h]]", C["green"]),
    ]
    for i, (head, body, colour) in enumerate(panels):
        y = 104 + i * 118
        sc.rect(500, y, 434, 104, fill=C["white"] if i < 2 else C["green_pale"],
                line=C["grey_line"] if i < 2 else C["green_soft"], lw=0.8, radius=4,
                shadow=(i < 2), anim=2 + (i // 2))
        sc.rect(500, y, 4, 104, fill=colour, lw=0, anim=2 + (i // 2))
        sc.text(514, y + 8, 404, 14, head, size=8.6, bold=True, color=colour, font=FONT_HEAD, anim=2 + (i // 2))
        sc.text(514, y + 26, 406, 72, body, size=8.4, anim=2 + (i // 2), lh=1.06, space_after=0)
    kit.footnote(sc, "World Bank poverty map 2019–20 as cited in the NSP deck; literacy: PBS Census 2023.", y=470, w=460)
    sc.note("This is the empirical spine of the 'differentiated KP' instruction. The overlap is real but partial — "
            "which is why both a security answer and a development answer are needed, sequenced.")
    sc.group()
    return sc


def s10_crbc(sc):
    slide_sc, top = slide_x("THE SOUTH HAS WATER ON PAPER AND NO GROUND BROKEN", "DIFFERENTIATED KP · CRBC AND THE SOUTHERN DAMS", 10)
    sc = slide_sc
    nodes = [("MAR 2016", "CCI\nnew PC-I"), ("AUG 2020", "PC-II\napproved"),
             ("OCT 2022", "ECNEC\nRs 189.6 Bn"), ("2026", "[[m]]No ground\nbroken[[/m]]")]
    kit.timeline(sc, 44, 136, 438, nodes, colour=C["maroon_mid"], size=7.2, height=58, anim=1)
    tiles = [("286,140", "acres the canal would irrigate", C["green"]),
             ("130.76 km", "canal length", C["green_mid"]),
             ("Rs 38 Bn", "annual benefit, KP's own estimate", C["gold"]),
             ("65 : 35", "federal to provincial cost share", C["navy"])]
    for i, (v, l, colour) in enumerate(tiles):
        kit.stat(sc, 26 + i * 120, 210, 112, 72, v, l, accent=colour, value_size=13.5, anim=2,
                 value_color=colour if colour != C["gold"] else C["green"])
    # dams
    sc.text(26, 296, 300, 14, "SOUTHERN DAMS — 4 + 1 + 6", size=8.2, bold=True, color=C["green"],
            font=FONT_DATA, anim=3)
    dams = [("4", "completed", "Pezu · Khattak Bandhan · Makh Banda · Chashma Akora Khel", C["green"]),
            ("1", "under construction", "Kurram Tangi — 84,380 acres, 83.4 MW", C["amber"]),
            ("6", "at design", "Tank Zam · Larzan · Kora Nullah · Daraban · Sheikh Haider Zam · Chaudwan Zam", C["maroon_mid"])]
    for i, (n, state, names, colour) in enumerate(dams):
        y = 312 + i * 44
        sc.rect(26, y, 508, 38, fill=C["white"], line=C["grey_line"], lw=0.7, radius=3, anim=3)
        sc.rect(26, y, 34, 38, fill=colour, lw=0, anim=3)
        sc.text(26, y, 34, 38, n, size=17, bold=True, color=C["white"], align="c", anchor="m",
                font=FONT_HEAD, anim=3)
        sc.text(66, y + 4, 200, 12, state.upper(), size=7.2, bold=True, color=colour, font=FONT_DATA, anim=3)
        sc.text(66, y + 15, 456, 24, names, size=7.6, anim=3, lh=0.98)
    # right panel
    sc.rect(554, 104, 380, 232, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=4)
    sc.text(566, 110, 356, 14, "WHY THIS IS A STABILITY FACT, NOT AN AGRICULTURE FACT", size=8.2, bold=True,
            color=C["maroon"], font=FONT_DATA, anim=4)
    sc.text(566, 130, 356, 198,
            "A canal sanctioned and re-sanctioned for ten years is not a project in progress. It is standing "
            "proof that the state's promise does not arrive.\n"
            "In the south that proof is read against a longer ledger: land settlement, water share, jobs and the "
            "2018 merger dividend. [[h]]Delay becomes grievance; grievance becomes recruitment material.[[/h]]\n"
            "The answer is not a faster ribbon-cutting. It is a delivery mechanism a change of government cannot "
            "re-phase.",
            size=8.3, anim=4, lh=1.05, space_after=5)
    kit.callout(sc, 554, 346, 380, 56,
                "Diagnosis: a deprived belt with a water project that is not delivering. The project is not the problem; "
                "the delivery mechanism is.", size=8.4, anim=5)
    kit.kp_map(sc, (554, 408, 168, 96),
               kit.fill_one(C["amber"], highlight={"Dera Ismail Khan", "Tank", "Lakki Marwat", "Karak", "Bannu"}),
               labels=False, province_lines=False, district_lines=True)
    sc.text(734, 412, 200, 92,
            "The canal's command area, and the districts that would feel it. [[h]]Ring-fenced money, published "
            "milestones, third-party audit — the mechanism is the message.[[/h]]", size=7.6, anim=6, lh=1.02,
            space_after=0)
    kit.footnote(sc, "CRBC chronology and costs as in the NSP deck (slide 56); southern dams schedule per KP Irrigation data cited there.", y=442, w=520)
    sc.note("Concrete, verifiable grievance. Use it whenever the argument drifts to abstractions about trust.")
    sc.group()
    return sc


def s11_collision(sc):
    slide_sc, top = slide_x("SOLUTIONS MUST SIT INSIDE SECURITY, CULTURE AND POLITICS AT ONCE",
                            "THE COLLISION THE CI ASKED US TO LAY BARE", 11)
    sc = slide_sc
    # the three imperatives, as a triangle in its own field
    sc.rect(316, 100, 372, 300, fill=C["grey_pale"], line=C["grey_line"], lw=0.7, radius=4, anim=1)
    tri = [("SECURITY IMPERATIVE", "Clearance, control, the militant threat.", 502, 146, C["maroon"]),
           ("CULTURAL IMPERATIVE", "Honour, jirga, the local order.", 404, 316, C["green_mid"]),
           ("POLITICAL SOLUTION", "Consent, consensus, governance.", 600, 316, C["navy"])]
    for head, body, cx, cy, colour in tri:
        sc.ellipse(cx - 74, cy - 34, 148, 68, fill=C["white"], line=colour, lw=1.5, shadow=True, anim=1)
        sc.text(cx - 70, cy - 24, 140, 12, head, size=7.0, bold=True, color=colour, align="c",
                font=FONT_DATA, anim=1)
        sc.text(cx - 68, cy - 10, 136, 36, body, size=7.2, align="c", anim=1, lh=0.98, space_after=0)
    sc.line(502, 180, 404, 282, color=C["grey_mid"], lw=1.0, dash="dash", arrow=False, anim=1)
    sc.line(502, 180, 600, 282, color=C["grey_mid"], lw=1.0, dash="dash", arrow=False, anim=1)
    sc.line(404, 316, 600, 316, color=C["grey_mid"], lw=1.0, dash="dash", arrow=False, anim=1)
    sc.rect(432, 224, 140, 26, fill=C["green_deep"], lw=0, radius=3, anim=2)
    sc.text(432, 224, 140, 26, "SOLUTION LIVES HERE", size=6.4, bold=True, color=C["white"],
            align="c", anchor="m", font=FONT_DATA, anim=2)
    sc.text(316, 404, 372, 26, "Extending governor's rule is a contradiction: an emergency tool cannot build the "
                               "civil consent the solution needs.", size=7.6, italic=True, color=C["maroon"],
            align="c", anim=5, lh=1.0, space_after=0)
    # the three failures
    panels = [
        ("THE CONTRADICTION", "An emergency tool cannot build civil consent. Two years of emergency is not two "
                              "years of governance — and the district is the same district at the end of it.", C["maroon"]),
        ("THE INCOHERENCE", "Too many abstract plans: 18/14-point NAP, 84-point KP PAP, NACTA's CVE document, "
                            "Paigham-e-Pakistan. No unifying strategic guidance, no published CT policy.", C["navy"]),
        ("THE SILENCE", "No consensual, published path to closure. Junior ranks ask the only question that matters: "
                        "when and how does this end, sir?", C["slate"]),
    ]
    for i, (head, body, colour) in enumerate(panels):
        y = 100 + i * 104
        sc.rect(26, y, 272, 94, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=3)
        sc.rect(26, y, 4, 94, fill=colour, lw=0, anim=3)
        sc.text(40, y + 8, 244, 14, head, size=8.4, bold=True, color=colour, font=FONT_HEAD, anim=3)
        sc.text(40, y + 26, 246, 62, body, size=7.6, anim=3, lh=1.0, space_after=0)
    # right rail: what civil lead means
    sc.rect(704, 100, 230, 196, fill=C["green"], lw=0, radius=4, anim=4)
    sc.text(716, 108, 206, 14, "CIVIL LEAD IS A SEQUENCE", size=8.2, bold=True, color=C["gold"],
            font=FONT_DATA, anim=4)
    for i, (a, b) in enumerate([("SECURE", "the space"), ("STAND UP", "the civilian"), ("HAND OVER", "by metric")]):
        yy = 132 + i * 52
        sc.text(716, yy, 206, 14, f"{i+1}  {a}", size=8.6, bold=True, color=C["white"], font=FONT_HEAD, anim=4)
        sc.text(716, yy + 14, 206, 30, b, size=7.8, color="D5E4D2", anim=4)
    kit.callout(sc, 704, 306, 230, 94,
                "Reversed — emergency extended, civil entry postponed — the state buys the same district twice.",
                size=7.8, anim=5)
    kit.footnote(sc, "Problem statement adapted from Sir M's framework; CI direction on the emergency / civil-lead contradiction.",
                 y=414, w=908)
    sc.note("Lay the contradiction bare — CI asked for exactly this. The emergency and the civil-led path are in "
            "structural conflict, and the plan must say so before proposing anything.")
    sc.group()
    return sc


def s12_problem_statement(sc):
    slide_sc, top = slide_x("PROBLEM STATEMENT — FIVE FAILURES, ONE NAME: INCOHERENCE", "CLOSING PART I · WHAT IS ACTUALLY AILING THE SYSTEM", 12)
    sc = slide_sc
    fails = [
        ("1", "TOO MANY ABSTRACT PLANS", "18/14-point NAP, 84-point KP PAP, NACTA's CVE document, Paigham-e-Pakistan. "
                                          "Each was superseded before its metrics matured.", C["slate"]),
        ("2", "NO UNIFYING STRATEGIC GUIDANCE", "No national internal security policy in force, no CT planning directive, "
                                                "no published grand strategy. Commanders improvise strategy at formation level.", C["navy"]),
        ("3", "INEFFECTIVE CONSULTATION AND OVERSIGHT", "Provincial HQ, intelligence architecture and country teams overlap "
                                                        "without a single chain. Eighty-plus detachments in one corps area.", C["green"]),
        ("4", "QUESTIONABLE PERFORMANCE METRICS", "Incident counts and kill counts stand in for effects. No honest information-"
                                                  "operations impact analysis exists.", C["maroon_mid"]),
        ("5", "NO CONSENSUAL PATH TO CLOSURE", "The political class, the federation and the province have not agreed what "
                                               "victory looks like in civil terms — so no measure can be judged against it.", C["maroon"]),
    ]
    for i, (n, head, body, colour) in enumerate(fails):
        y = 100 + i * 62
        sc.rect(26, y, 620, 56, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1 + i // 2)
        sc.rect(26, y, 38, 56, fill=colour, lw=0, anim=1 + i // 2)
        sc.text(26, y, 38, 56, n, size=20, bold=True, color=C["white"], align="c", anchor="m", font=FONT_HEAD,
                anim=1 + i // 2)
        sc.text(74, y + 6, 560, 14, head, size=8.8, bold=True, color=colour, font=FONT_HEAD, anim=1 + i // 2)
        sc.text(74, y + 22, 560, 32, body, size=8.0, anim=1 + i // 2, lh=0.99)
    # right: the one-sentence problem
    sc.rect(664, 100, 270, 206, fill=C["green_deep"], lw=0, radius=4, anim=4)
    sc.text(678, 108, 244, 14, "THE PROBLEM IN ONE SENTENCE", size=7.8, bold=True, color=C["gold"],
            font=FONT_DATA, anim=4)
    sc.text(678, 126, 244, 172,
            "KP's recurring insecurity is an [[h]]unfinished transition[[/h]]: kinetic clearance is never followed by "
            "civil presence, and policy is re-set at every change of command, so the state keeps re-fighting the "
            "same district.", size=9.6, color=C["white"], anim=4, lh=1.10)
    sc.rect(664, 316, 270, 116, fill=C["cream"], line=C["gold"], lw=0.9, radius=4, anim=5)
    sc.text(676, 322, 246, 14, "NOT THE PROBLEM", size=7.6, bold=True, color=C["maroon"], font=FONT_DATA, anim=5)
    sc.text(676, 338, 246, 88,
            "It is not a shortage of operations, of soldiers, or of plans. KP has had all three in abundance. "
            "It is a shortage of follow-through and of a published end state.", size=8.2, anim=5, lh=1.04)
    kit.banner(sc, 26, 430, 908, 36,
               "PART I ENDS HERE. PART II TAKES THE TUMOUR APART — THE FOUR PATHOLOGIES THAT PRODUCE THE VOID.",
               fill=C["green"], size=9.2, anim=6)
    kit.footnote(sc, "Problem statement per Sir M's framework; plan inventory from the NSP backup slides (NAP 2014, KP PAP, Azm-e-Istehkam).", y=472)
    sc.note("Close Part I on the one-sentence problem. Five failures, one name. No recommendation has been made.")
    sc.group()
    return sc


def build(add):
    add(s01_title)               # 1
    add(s02_programme)           # 2
    add(s03_timescale)           # 3
    add(s04_ci_rules)            # 4
    add(s05_what_is_stabilisation)  # 5
    add(s06_assets)              # 6
    add(s07_timeline_discontinuity)  # 7
    add(s08_two_maps)            # 8
    add(s09_poverty_fault)       # 9
    add(s10_crbc)                # 10
    add(s11_collision)           # 11
    add(s12_problem_statement)   # 12
