"""Part VII — appendices: CI compliance matrix, fiscal and district annexes, Gantt, sources."""
from __future__ import annotations

import kit
import kpgeo
from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD, Scene, poly_badge
from scaffold import back_pill, section_divider, slide as slide_x

SEC = "APPENDICES · ANNEXES TO THE STABILITY PLAN"


def s65_divider(sc):
    section_divider(sc, "APPENDICES", "ANNEXES",
                    "The audit trail: the compliance matrix that maps every CI instruction to the slide that answers it, "
                    "and the fiscal, district, milestone and source annexes that a staff college or a cabinet committee "
                    "will ask for.",
                    [("Compliance matrix", "Every CI and framework instruction"),
                     ("Annex A–B", "Fiscal and district tables"),
                     ("Annex C–D", "Milestones and authorities"),
                     ("Sources and method", "What is cited and what is estimated")])
    sc.page = 65
    poly_badge(sc, 892, 8, 52, 50, "65", fill=C["gold"])
    sc.note("Optical break. Say plainly: this is the audit trail, and it exists so that nothing in the guidance can be "
            "said to have been ignored.")
    sc.group()
    return sc


CI_ROWS = [
    ("Optical breaks between parts, not one continuous run", "Part dividers 13, 23, 33, 41, 50, 65"),
    ("Draft is a means to an end — no abstractions", "36 (Frame), 35 (six lines), 42 (campaign anatomy)"),
    ("Diagnosis and prescription kept strictly apart", "Parts I–III (1–32); Parts IV–VI (33–64)"),
    ("State timescales explicitly, per instrument", "3 (four clocks), 36 (one clock per stage), 71 (Gantt)"),
    ("Use empirical data, label what is estimated", "9, 19, 20, 21, 53; every footnote flags estimates"),
    ("Treat the province as differentiated — north and south", "1, 8 (four maps), 22 (six regions), 28 (convergence)"),
    ("Identify the tumour and the hardest-hit districts", "14 (tumour), 9 (ten poorest), 47 (Bannu belt)"),
    ("Never leave the HOW undefined", "35–40, 42–49, 51–63 all carry owners, cost, date"),
    ("KPIs from federal to district level", "51 (94-point index), 52 (twelve exit benchmarks), 49 (scorecards)"),
    ("50 / 70 / 1,000-year clocks alongside the 24-month clock", "3, 36, 63 (100 days)"),
    ("Security, culture and politics handled together", "17–20, 58–59 (culture), 40 (politics of the gate)"),
    ("Civil-led reconciliation, not military-led", "35, 42, 55 (handover rule), 59"),
    ("Whole-of-government and transitional structure", "37 (WoG), 39 (Art 146 cell), 38 (NIFTAC)"),
    ("No incoherence between plan and federal programme", "37, 53 (tied 3%), 62 (risk: fiscal)"),
    ("Avoid parallel structures", "36 rule 4, 38 (dissolution test), 39 (cell must not be a government)"),
    ("Military and CT redesign; sub-provincial formations", "60 (force design, twelve MoPs), 26 (corridors)"),
    ("Prioritise the border, population centres and roads", "18, 26, 49 (sequencing), 61 (Afghanistan)"),
    ("NIFTAC under CDF HQ", "37, 38 (membership, cadence, authority, secretariat)"),
    ("Honest information operations", "59 (claim discipline, weekly ledger)"),
    ("Judiciary first; transitional justice; police reform", "54 (justice first), 55 (police), 39 (transitional cell)"),
    ("PSRP and ADS", "55 (applied with published disposal times)"),
    ("MJDA and land / goods delivery", "39 (NMD zone), 56 (land and credit), 57 (supply chains)"),
    ("Credit against property; land records", "56 (four-point property programme)"),
    ("Education and CVE", "58 (schools, district CVE boards, reintegration)"),
    ("Afghan diaspora and the Pashtunistan flip", "59, 61 (four tracks, ask and give)"),
    ("Supply chains: AliExpress, urea, contractors", "57 actions 4–7 (explosives, e-commerce, procurement)"),
    ("Border, population and roads as priorities", "18, 26, 49"),
    ("Six-province option analysed, not assumed", "24–32 (three lenses, fourteen options, gate)"),
    ("One master campaign-plan slide with everything linked", "34 (hub) — every later slide returns to it"),
    ("Sequence every slide so the audience is led", "animation groups on all 64 slides"),
]


def s66_ci_matrix(sc):
    slide_sc, top = slide_x("ANNEX 1 · CI COMPLIANCE — EVERY INSTRUCTION, AND WHERE IT IS ANSWERED",
                            "APPENDICES · AUDIT TRAIL", 66, title_w=830)
    sc = slide_sc
    rows = [[f"{i + 1:02d}", a, b] for i, (a, b) in enumerate(CI_ROWS[:15])]
    kit.table(sc, 26, 100, 908, 0, ["#", "THE INSTRUCTION", "WHERE IT IS ANSWERED IN THIS DECK"], rows,
              col_w=[26, 430, 340], size=6.8, head_size=6.8, row_h=25.6, anim=1,
              align=["c", "l", "l"], first_col_bold=True)
    sc.text(26, 500, 908, 14,
            "Nothing in the guidance is left as an aspiration; every line has a slide number.", size=7.2, italic=True,
            color=C["grey"], anim=2, space_after=0)
    sc.note("Annex 1 is the answer to the only question that matters at the end of the presentation: 'did you do what "
            "was asked?' Read the instruction, name the slide, move on.")
    sc.group()
    return sc


def s67_ci_matrix2(sc):
    slide_sc, top = slide_x("ANNEX 1 (CONT.) · CI COMPLIANCE, REMAINING INSTRUCTIONS",
                            "APPENDICES · AUDIT TRAIL", 67, title_w=830)
    sc = slide_sc
    rows = [[f"{i + 16:02d}", a, b] for i, (a, b) in enumerate(CI_ROWS[15:])]
    kit.table(sc, 26, 100, 908, 0, ["#", "THE INSTRUCTION", "WHERE IT IS ANSWERED IN THIS DECK"], rows,
              col_w=[26, 430, 340], size=6.8, head_size=6.8, row_h=24.6, anim=1,
              align=["c", "l", "l"], first_col_bold=True)
    sc.note("The second half of the matrix. If challenged on any specific bullet, this is the page to turn to.")
    sc.group()
    return sc


def s68_fiscal(sc):
    slide_sc, top = slide_x("ANNEX 2 · FISCAL FRAME — FIVE YEARS, FOUR SOURCES, ONE REPORTING LINE",
                            "APPENDICES · FISCAL ANNEX", 68)
    sc = slide_sc
    rows = [
        ["SECURE", "42", "98", "74", "52", "38", "304"],
        ["CONSOLIDATE", "18", "46", "52", "44", "32", "192"],
        ["SETTLE", "12", "34", "38", "34", "26", "144"],
        ["GROW", "8", "42", "58", "62", "54", "224"],
        ["WIN", "6", "22", "28", "26", "22", "104"],
        ["PAY", "4", "12", "18", "20", "18", "72"],
        ["INDEX / M&E", "1", "2", "2", "2", "2", "9"],
    ]
    tot = [sum(float(r[i]) for r in rows) for i in range(1, 6)] + [sum(float(r[6]) for r in rows)]
    kit.table(sc, 26, 100, 908, 0, ["LINE OF EFFORT", "2026–27", "2027–28", "2028–29", "2029–30", "2030–32", "TOTAL"],
              rows, col_w=[200, 96, 96, 96, 96, 96, 96], size=8.0, head_size=7.0, row_h=24,
              anim=1, align=["l", "r", "r", "r", "r", "r", "r"], first_col_bold=True)
    # total row
    y = 100 + 10.5 + 7 * 24
    sc.rect(26, y, 908, 24, fill=C["green_deep"], lw=0, radius=0, anim=2)
    sc.text(30, y, 196, 24, "TOTAL · Rs BN", size=8.0, bold=True, color=C["white"], anchor="m", anim=2)
    for i, v in enumerate(tot):
        sc.text(226 + i * 118, y, 112, 24, f"{v:,.0f}", size=8.0, bold=True, color=C["white"], align="r",
                anchor="m", font=FONT_DATA, anim=2)
    sc.rect(26, y + 32, 448, 96, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=3)
    sc.text(38, y + 38, 424, 14, "WHAT THE PROFILE SHOWS", size=7.6, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=3)
    sc.text(38, y + 56, 424, 66,
            "Money fronts early and shifts south and east. Security and consolidation take 47% of the five-year total in "
            "the first two years, then fall away as the campaigns close. Growth spending rises as security falls — the "
            "crossover in 2028–29 is the test that the plan is transitioning, not just spending.", size=7.8,
            anim=3, lh=1.04, space_after=0)
    sc.rect(490, y + 32, 444, 96, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=4)
    sc.text(502, y + 38, 420, 14, "WHAT IT EXCLUDES", size=7.6, bold=True, color=C["green"], font=FONT_DATA, anim=4)
    sc.text(502, y + 56, 420, 66,
            "Army and FC pay and operations (federal, outside the provincial frame); CPEC and federal PSDP projects; "
            "the federal package's existing commitments. Presenting these as new money would double-count Rs 490 Bn "
            "that is already on the books.", size=7.8, anim=4, lh=1.04, space_after=0)
    kit.footnote(sc, "Indicative allocation model, not an approved budget; to be re-based by the KP Finance Department "
                     "into the MTBF before Stage I begins.", y=484)
    sc.note("The fiscal annex exists to pre-empt the first question a cabinet committee asks. Note the exclusion line: "
            "not double-counting is what makes the number credible.")
    sc.group()
    return sc


def s69_districts(sc):
    slide_sc, top = slide_x("ANNEX 3 · THE 34 DISTRICTS — BASELINE, TIER AND CAMPAIGN",
                            "APPENDICES · DISTRICT ANNEX", 69)
    sc = slide_sc
    tier_name = {1: "T1", 2: "T2", 3: "T3", 4: "T4"}
    camp = {"Chitral": "1", "Upper Dir": "2", "Lower Dir": "2", "Swat": "2", "Shangla": "2", "Buner": "2",
            "Malakand PA": "2", "Bajaur": "2", "Mohmand": "2", "Abbottabad": "3", "Haripur": "3", "Mansehra": "3",
            "Batagram": "3", "Tor Ghar": "3", "Kohistan": "3", "Peshawar": "4", "Charsadda": "4", "Nowshera": "4",
            "Mardan": "4", "Swabi": "4", "Khyber": "4", "Kohat": "4", "Hangu": "4", "Orakzai": "4", "Kurram": "4",
            "Bannu": "5", "Lakki Marwat": "5", "Karak": "5", "North Waziristan": "5", "Dera Ismail Khan": "6",
            "Tank": "6", "South Waziristan": "6"}
    names = [n for n in kpgeo.DISTRICTS if n in camp]
    rows = []
    for n in names:
        d = kpgeo.DISTRICTS[n]
        rows.append([kpgeo.SHORT.get(n, n), f"{d[0]:.2f}", f"{d[1]}", tier_name[d[2]], d[3], camp[n]])
    half = (len(rows) + 1) // 2
    colours = {}
    for half_idx, chunk in enumerate([rows[:half], rows[half:]]):
        cc = {}
        for r, row in enumerate(chunk):
            if row[3] == "T1":
                cc[(r, 3)] = C["maroon"]
            elif row[3] == "T2":
                cc[(r, 3)] = C["amber"]
        for k, v in cc.items():
            colours[(half_idx,) + k] = v
    for i, chunk in enumerate([rows[:half], rows[half:]]):
        x = 26 + i * 468
        cc = {(r, 3): v for (k, r, c), v in colours.items() if k == i}
        kit.table(sc, x, 100, 452, 0, ["DISTRICT", "POP", "LIT", "TIER", "ECONOMY", "CAMP"], chunk,
                  col_w=[82, 40, 36, 34, 152, 40], size=6.6, head_size=6.4, row_h=20.5, anim=1,
                  align=["l", "c", "c", "c", "l", "c"], first_col_bold=True, cell_colors=cc)
    kit.footnote(sc, "Population and literacy: PBS Census 2023. Tiers T1 hostile → T4 stable from 2024–25 incident data. "
                     "CAMP = campaign number in Part V.", y=496)
    sc.note("The full baseline annex. Nothing here is new information to the audience — its purpose is to show that the "
            "campaigns are built on every district, not a selection.")
    sc.group()
    return sc


def s70_gantt(sc):
    slide_sc, top = slide_x("ANNEX 4 · MILESTONES 2026–2032 — THE PLAN ON ONE PAGE",
                            "APPENDICES · MILESTONE ANNEX", 70)
    sc = slide_sc
    years = ["2026", "2027", "2028", "2029", "2030", "2031", "2032"]
    for i, yr in enumerate(years):
        x = 200 + i * 105
        sc.text(x, 100, 100, 12, yr, size=7.0, bold=True, color=C["grey"], align="c", font=FONT_DATA, anim=1)
        sc.line(x, 114, x, 424, color=C["grey_pale"], lw=0.6, anim=1)
    bars = [("Emergency notification", 0, 0.8, C["maroon"], "Ends district by district"),
            ("NIFTAC + 100 days", 0, 0.35, C["maroon_mid"], "Board, benchmarks, baseline index"),
            ("Campaigns 3 + 4 (Central, Bannu)", 0.1, 2.2, C["gold"], "Shortest fuse, densest presence"),
            ("Campaign 5 (D.I. Khan) + CRBC", 0.4, 2.6, C["gold"], "Water as credibility"),
            ("Campaign 2 (Malakand)", 1.0, 2.8, C["green_mid"], "Mineral leasing after corridor posts"),
            ("Campaigns 1 + 6 (Chitral, Hazara)", 1.6, 2.6, C["green"], "Connectivity and CPEC"),
            ("District exit benchmarks", 0.6, 2.0, C["navy"], "Twelve districts, twelve dates"),
            ("Four regional secretariats", 1.5, 3.0, C["slate"], "Stage II of the options strand"),
            ("Gate assessment", 4.4, 0.5, C["maroon"], "Index, Assembly, package, Senate"),
            ("Constitutional step (if gated)", 5.0, 1.0, C["green_deep"], "Six provinces or none")]
    for i, (name, start, dur, colour, note) in enumerate(bars):
        y = 128 + i * 29
        sc.text(26, y, 168, 22, name, size=6.8, anchor="m", anim=1 + i // 4)
        bx = 200 + start * 105
        bw = max(6, dur * 105)
        sc.rect(bx, y + 4, bw, 14, fill=colour, lw=0, radius=2, anim=1 + i // 4)
        sc.text(bx + 6, y + 4, max(90, bw - 8), 14, note, size=5.8, color=C["white"], anchor="m",
                anim=1 + i // 4, space_after=0)
    sc.rect(26, 434, 908, 40, fill=C["green_deep"], lw=0, radius=3, anim=4)
    sc.text(38, 434, 884, 40, "Read the bars, not the dates: a bar that ends before its successor begins is a gap in "
                              "authority, and a gap is where the militants wait.", size=8.4, color=C["white"],
            anchor="m", anim=4, lh=1.04, space_after=0)
    kit.footnote(sc, "Milestones are the plan's own and are expressed in plan-years from Oct 2026; the statutory emergency "
                     "lapse of 11 Apr 2027 is the binding constraint on the first bar.", y=486)
    sc.note("One-page Gantt. The message is that no bar is allowed to end before its successor starts — that overlap is "
            "what prevents the void.")
    sc.group()
    return sc


def s71_sources(sc):
    slide_sc, top = slide_x("ANNEX 5 · SOURCES, METHOD AND WHAT IS ESTIMATED",
                            "APPENDICES · SOURCES", 71)
    sc = slide_sc
    groups = [("PRIMARY — PAKISTANI OFFICIAL", [
        "NSP KP presentation, 26 0400 (reduced) — data, maps, expenditure tables",
        "KP Police, CTD and Home Department reporting, 2024–26",
        "Peshawar High Court registrar; prosecution service conviction data",
        "KP Finance Department: budget, ADP, own-revenue series",
        "PBS Census 2023: population, literacy, households",
        "ECNEC decisions on CRBC (Oct 2022); Irrigation Department appraisal"], C["green"]),
        ("ACADEMIC AND ANALYTICAL", [
            "Three-Lens options paper: 34-district model, 14 options, scoring",
            "CI guidance note on the KP national security paper",
            "CI overhaul v3: institutional, fiscal and CT chapters",
            "Sir M's framework: WoG architecture, Article 146 cell, NMD, 12 MoPs",
            "CTD / PICSS / CRSS incident data as compiled by EUAA"], C["navy"]),
        ("INTERNATIONAL", [
            "UNHCR and IOM returns data to 3 Oct 2026",
            "World Bank poverty map 2019–20 (district estimates)",
            "OCHA 2018 district and province boundaries (ADM1 / ADM2)",
            "SBP and FMU circulars on cash and hawala reporting",
            "USGS and provincial mines data for mineral values"], C["slate"])]
    for i, (head, items, colour) in enumerate(groups):
        x = 26 + i * 306
        sc.rect(x, 100, 294, 250, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, shadow=True, anim=1)
        sc.rect(x, 100, 294, 26, fill=colour, lw=0, radius=4, anim=1)
        sc.text(x + 10, 100, 274, 26, head, size=7.0, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=1)
        for j, item in enumerate(items):
            sc.text(x + 10, 136 + j * 40, 274, 38, "—  " + item, size=7.0, anim=1, lh=0.98, space_after=0)
    sc.rect(26, 362, 448, 120, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=2)
    sc.text(38, 368, 424, 14, "WHAT IS ESTIMATED, AND WHY IT IS LABELLED", size=7.6, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=2)
    sc.text(38, 386, 424, 88,
            "There is no official provincial GDP series, so GRP and per-head figures are constructed from the NSP deck's "
            "own trend slides and are marked as estimates. Extortion and illegal-extraction flows are ranges, not "
            "measurements. Every such figure carries a footnote on the slide where it appears.", size=7.8, anim=2,
            lh=1.04, space_after=0)
    sc.rect(490, 362, 444, 120, fill=C["green_deep"], lw=0, radius=3, anim=3)
    sc.text(502, 368, 420, 14, "HOW THE ANALYSIS WAS BUILT", size=7.6, bold=True, color=C["gold"],
            font=FONT_DATA, anim=3)
    sc.text(502, 386, 420, 88,
            "Thirty-four districts were coded on population, area, literacy, legacy regime, threat tier and economy. "
            "Three lenses scored every district, then every option was re-scored after redrawing. The six-province map "
            "is the one used in the Three-Lens deck — 34 districts, red-dashed redraw — reproduced, not reinterpreted.",
            size=7.8, color=C["white"], anim=3, lh=1.04, space_after=0)
    kit.callout(sc, 26, 494, 908, 22,
                "Where this deck disagrees with a source, the source is cited and the disagreement is stated on the "
                "slide — not smoothed over.", size=8.0, anim=4)
    sc.note("Sources annex. The honest bit is the estimate box: a Pakistani military audience will test the numbers, and "
            "the answer to 'where does this come from' must be immediate.")
    sc.group()
    return sc


def s72_close(sc):
    sc = Scene(title="STABILITY PLAN FOR KP", section="", page=72, dark=False, foot="")
    from scene import chrome
    chrome(sc, title=None, section=None, page=None, foot=None, band=False)
    sc.rect(0, 0, 960, 540, fill=C["green_deep"], lw=0)
    sc.image(kit.EMBLEM, 60, 52, 84, 84)
    sc.text(158, 62, 700, 22, "KHYBER PAKHTUNKHWA · NSWC 27", size=10.4, bold=True, color=C["gold"], font=FONT_HEAD)
    sc.text(158, 88, 760, 90, "STABILITY PLAN\nFOR KP", size=44, bold=True, color=C["white"], font=FONT_HEAD,
            lh=0.94, space_after=0)
    sc.rect(158, 186, 120, 3, fill=C["gold"], lw=0)
    sc.text(158, 204, 466, 66,
            "A governed province by 2032 — every district under civil lead, every corridor under one authority, and "
            "every rupee tied to a district milestone.", size=10.6, color="D8E4D5", italic=True, lh=1.12)
    sc.rect(158, 276, 400, 40, fill=C["white"], lw=0, radius=3, link="hub")
    sc.text(158, 276, 400, 40, "←  RETURN TO THE MASTER CAMPAIGN-PLAN SLIDE", size=8.2, bold=True,
            color=C["green_deep"], align="c", anchor="m", font=FONT_DATA, link="hub")
    for i, (h, b) in enumerate([("SIX LINES OF EFFORT", "secure · consolidate · settle · grow · win · pay"),
                                ("SIX REGIONAL CAMPAIGNS", "Chitral → D.I. Khan, sequenced by fuse"),
                                ("ONE GATE", "converge now, constitute only on evidence")]):
        y = 336 + i * 32
        sc.text(158, y, 200, 14, h, size=7.2, bold=True, color=C["gold"], font=FONT_DATA)
        sc.text(158, y + 14, 460, 18, b, size=7.4, color="BFD2BC")
    kit.kp_map(sc, (640, 130, 280, 340), kit.fill_provinces(), labels=False, district_lines=True,
               province_lines=True)
    sc.text(640, 476, 280, 20, "Six provinces on the convergent map — the end state, gated.", size=6.6, italic=True,
            color="BFD2BC", align="c", space_after=0)
    sc.note("Closing slide with the return link to the master slide — the hub pattern closes the loop.")
    sc.group()
    return sc


def build(add):
    add(s65_divider)   # 65
    add(s66_ci_matrix)  # 66
    add(s67_ci_matrix2)  # 67
    add(s68_fiscal)    # 68
    add(s69_districts)  # 69
    add(s70_gantt)     # 70
    add(s71_sources)   # 71
    add(s72_close)     # 72
