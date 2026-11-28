"""Part IV — the plan: the master campaign-plan slide, the frame, and six lines of effort."""
from __future__ import annotations

import kit
import kpgeo
from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD, poly_badge
from scaffold import back_pill, linked_cards, section_divider, slide as slide_x

SEC = "PART IV · THE PLAN — SIX LINES OF EFFORT, ONE FRAME"

MEASURE = {
    "loe1": "measure: corridor incidents per month",
    "loe2": "measure: days from clearance to civil officer",
    "loe3": "measure: conviction rate · days to charge",
    "loe4": "measure: jobs · own revenue · minerals leased",
    "loe5": "measure: attendance · out-of-school children",
    "loe6": "measure: rupees released against milestones",
}

LOES = [
    ("loe1", "01", "SECURE THE GROUND", "Military and CT redesign, sub-provincial formations, border and corridor control, police as the lead in cleared space."),
    ("loe2", "02", "CONSOLIDATE THE GROUND", "Civil presence inside 90 days of clearance, district delivery units, emergency exit benchmarks, no parallel structures."),
    ("loe3", "03", "SETTLE THE GROUND", "Judiciary first, transitional justice, police reform, PSRP and ADR, land and property records."),
    ("loe4", "04", "GROW THE GROUND", "Minerals, CPEC and corridors, CRBC and dams, MJDA economic zone, credit on property, supply-chain integrity."),
    ("loe5", "05", "WIN THE GROUND", "Education and CVE, culture and narrative, honest information operations, Afghan diaspora and the Pashtunistan flip."),
    ("loe6", "06", "PAY FOR THE GROUND", "Own revenue, federal package with domain disbursement, NIFTAC redesign, audit and accountability."),
]


def s33_divider(sc):
    section_divider(sc, "PART IV", "THE PLAN",
                    "Every line of effort answers the same question: what converts a cleared district into a governed one "
                    "inside the emergency's time limit? Nothing here is an abstraction — each line carries a means, a "
                    "timescale and a measure.",
                    [("The master slide", "Eight strands on one page"),
                     ("The frame", "Five rules that bind every strand"),
                     ("Six lines of effort", "Security to solvency"),
                     ("The provincial-options strand", "Converge, then constitute")])
    sc.page = 33
    poly_badge(sc, 892, 8, 52, 50, "33", fill=C["gold"])
    sc.note("Optical break. From here on, every slide carries the return pill to the master campaign-plan slide.")
    sc.group()
    return sc


def s34_hub(sc):
    slide_sc, top = slide_x("STABILITY PLAN FOR KP", "THE MASTER CAMPAIGN-PLAN SLIDE · ALL STRANDS, ONE OBJECTIVE", 34,
                            title_w=700, hub=False)
    sc = slide_sc
    # objective band
    sc.rect(26, 96, 908, 40, fill=C["green_deep"], lw=0, radius=3, anim=1)
    sc.text(38, 96, 620, 40, "OBJECTIVE: A GOVERNED KP BY 2032 — EVERY DISTRICT UNDER CIVIL LEAD, EVERY CORRIDOR "
                             "UNDER ONE AUTHORITY", size=10.6, bold=True, color=C["white"], font=FONT_HEAD,
            anchor="m", anim=1)
    sc.text(672, 96, 250, 40, "2026 → 2032 · six provinces only through the gate", size=7.0, italic=True,
            color="CBDCC8", anchor="m", align="r", anim=1)
    # frame + options strip
    sc.rect(26, 144, 176, 176, fill=C["cream"], line=C["gold"], lw=1.0, radius=4, link="frame", anim=2)
    sc.text(36, 150, 156, 14, "THE FRAME", size=9.0, bold=True, color=C["maroon"], font=FONT_DATA, link="frame", anim=2)
    for i, t in enumerate(["Means-to-ends", "One clock per stage", "Civil lead follows\nclearance",
                           "No parallel structures", "Measure at district\nlevel"]):
        sc.text(36, 172 + i * 30, 20, 26, f"{i + 1}", size=6.4, bold=True, color=C["gold"], font=FONT_DATA,
                link="frame", anim=2, anchor="t")
        sc.text(52, 172 + i * 30, 140, 28, t, size=6.8, link="frame", anim=2, lh=0.96, space_after=0)
    sc.rect(26, 328, 176, 158, fill=C["maroon_pale"], line=C["maroon_mid"], lw=1.0, radius=4,
            link="prov", anim=2)
    sc.text(36, 334, 156, 14, "PROVINCIAL OPTIONS", size=9.0, bold=True, color=C["maroon"], font=FONT_DATA,
            link="prov", anim=2)
    for i, (st, det, colour) in enumerate([("I", "Divisions + six\nsecretariats, by law", C["green"]),
                                           ("II", "Four regions, ring-\nfenced budgets", C["gold"]),
                                           ("III", "Six provinces, only\nthrough the gate", C["maroon"])]):
        yy = 352 + i * 44
        sc.rect(36, yy, 156, 38, fill=C["white"], line=colour, lw=0.7, radius=2, link="prov", anim=2)
        sc.text(41, yy + 2, 14, 14, st, size=8.4, bold=True, color=colour, font=FONT_HEAD, link="prov", anim=2)
        sc.text(57, yy + 3, 130, 34, det, size=6.4, link="prov", anim=2, lh=0.96, space_after=0)
    # six lines of effort
    for i, (key, num, title, body) in enumerate(LOES):
        r, c = divmod(i, 2)
        x = 218 + c * 240
        y = 144 + r * 120
        sc.rect(x, y, 228, 108, fill=C["white"], line=C["grey_line"], lw=0.9, radius=4, shadow=True,
                link=key, anim=3)
        sc.rect(x, y, 228, 4, fill=C["green"], lw=0, link=key, anim=3)
        sc.text(x + 8, y + 10, 26, 20, num, size=13.4, bold=True, color=C["gold"], font=FONT_HEAD, link=key, anim=3)
        sc.text(x + 34, y + 12, 186, 18, title, size=8.4, bold=True, color=C["green_deep"], font=FONT_HEAD,
                link=key, anim=3)
        sc.text(x + 8, y + 32, 212, 44, body, size=6.9, link=key, anim=3, lh=0.99, space_after=0)
        sc.line(x + 8, y + 74, x + 220, y + 74, color=C["grey_line"], lw=0.5, anim=3)
        sc.text(x + 8, y + 76, 176, 12, MEASURE[key], size=5.8, italic=True, color=C["maroon"], link=key, anim=3,
                space_after=0)
        kit.chip(sc, x + 186, y + 92, 34, 11, "open ›", fill=C["green_pale"], color=C["green"], size=5.4,
                 link=key, anim=3)
    # right rail: region + horizon
    sc.rect(704, 144, 230, 176, fill=C["white"], line=C["grey_line"], lw=0.9, radius=4, link="region", anim=4)
    sc.text(714, 150, 210, 14, "SIX REGIONAL CAMPAIGNS", size=8.4, bold=True, color=C["green"], font=FONT_DATA,
            link="region", anim=4)
    kit.kp_map(sc, (712, 166, 96, 146), kit.fill_provinces(), labels=False, district_lines=True,
               province_lines=False, anim=4)
    for i, (k, lab) in enumerate([("chitral", "CHITRAL"), ("malakand", "MALAKAND"), ("hazara", "HAZARA"),
                                  ("central", "CENTRAL"), ("bannu", "BANNU+K"), ("dik", "D.I. KHAN")]):
        r, c = divmod(i, 2)
        sc.text(814 + c * 58, 172 + r * 28, 56, 26,
                lab, size=5.4, bold=True, link="region", anim=4, lh=0.94, space_after=0,
                color=kpgeo.PROVINCE_COLOURS[k].lstrip("#"))
    sc.text(712, 316, 214, 2, "", size=4)
    sc.rect(704, 328, 230, 158, fill=C["green_pale"], line=C["green_soft"], lw=1.0, radius=4, link="delivery", anim=5)
    sc.text(714, 334, 210, 14, "DELIVERY & ACCOUNTABILITY", size=8.4, bold=True, color=C["green_deep"],
            font=FONT_DATA, link="delivery", anim=5)
    sc.text(714, 352, 210, 126,
            "94-point Stability Index\nfederal → district\n\nQuarterly published scorecard\n\nOne authority, one budget,\n"
            "one reporting line\n\nNo measure without an\nexit benchmark", size=7.2, link="delivery", anim=5,
            lh=1.02, space_after=0)
    kit.footnote(sc, "Click any strand to open it; every slide in the deck returns here. Strand numbering is fixed across all parts.",
                 y=506, w=908)
    sc.note("THE master slide. Nothing else on this page — one objective, eight strands, one delivery rail. Every later "
            "slide in the deck links back here, and every strand name matches its section header.")
    sc.group()
    return sc


def s35_six_lines(sc):
    slide_sc, top = slide_x("SIX LINES OF EFFORT, SEQUENCED FROM THE GUN TO THE LEDGER", SEC, 35)
    sc = slide_sc
    rows = [("01", "SECURE", "Military & CT redesign, border, corridors", "0–2 yrs", C["maroon"], "lead: Corps / CTD"),
            ("02", "CONSOLIDATE", "Civil presence, delivery units, emergency exit", "0–2 yrs", C["maroon_mid"], "lead: CS / DCOs"),
            ("03", "SETTLE", "Judiciary first, police reform, land records", "0–4 yrs", C["navy"], "lead: PHC / Home"),
            ("04", "GROW", "Minerals, CPEC, CRBC, MJDA, credit", "1–5 yrs", C["green"], "lead: P&D / Industries"),
            ("05", "WIN", "Education, CVE, culture, honest IO", "0–5 yrs", C["gold"], "lead: Education / ISPR"),
            ("06", "PAY", "Own revenue, federal package, NIFTAC", "0–5 yrs", C["slate"], "lead: Finance / NIFTAC")]
    for i, (num, verb, body, when, colour, lead) in enumerate(rows):
        y = 104 + i * 62
        sc.rect(26, y, 908, 54, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1 + i // 3)
        sc.rect(26, y, 60, 54, fill=colour, lw=0, radius=3, anim=1 + i // 3)
        sc.text(26, y + 6, 60, 20, num, size=13.4, bold=True, color=C["white"], align="c", font=FONT_HEAD,
                anim=1 + i // 3)
        sc.text(26, y + 26, 60, 22, verb[:8], size=5.4, bold=True, color="EFE7D2", align="c", font=FONT_DATA,
                anim=1 + i // 3)
        sc.text(96, y + 6, 300, 18, verb, size=9.6, bold=True, color=colour, font=FONT_HEAD, anim=1 + i // 3)
        sc.text(96, y + 26, 470, 24, body, size=8.0, anim=1 + i // 3, space_after=0)
        sc.text(600, y, 130, 54, when, size=9.0, bold=True, color=C["green_deep"], anchor="m", font=FONT_DATA,
                anim=1 + i // 3)
        sc.text(740, y, 180, 54, lead, size=7.0, color=C["grey"], anchor="m", anim=1 + i // 3)
        sc.text(596, y + 4, 4, 46, "", size=4)
    sc.text(596, 96, 40, 10, "WHEN", size=5.6, bold=True, color=C["grey"], font=FONT_DATA)
    sc.text(740, 96, 180, 10, "CIVIL LEAD", size=5.6, bold=True, color=C["grey"], font=FONT_DATA)
    kit.callout(sc, 26, 476, 908, 30,
                "Each line has a civil lead named, a budget line and a district measure. Where a line has no civil lead, "
                "it is a military task by default — which is how the last five years ran.", size=8.2, anim=4)
    sc.note("The architecture in one page: six nouns in sequence, each with a time band and a named civil lead. The "
            "sequence is the strategy, not the list.")
    sc.group()
    return sc


def s36_frame(sc):
    slide_sc, top = slide_x("THE FRAME — FIVE RULES THAT BIND EVERY STRAND", "STRAND: THE FRAME · RULES OF CONSTRUCTION", 36)
    sc = slide_sc
    rules = [
        ("1", "MEANS TO AN END, NOT AN ABSTRACTION", "Every measure names the actor, the instrument, the cost and the "
                                                     "district it moves. If it cannot name those four, it is not a measure.", C["green"]),
        ("2", "ONE CLOCK PER STAGE", "50 years for the settlement, 70 for the reconciliation, 1,000 for the idea of KP — "
                                     "but 24 months for the emergency. A plan that mixes the clocks is a wish.", C["navy"]),
        ("3", "CIVIL LEAD FOLLOWS CLEARANCE", "Inside 90 days of an operation, a civil officer, a budget and a service "
                                              "must be present. No clearance without a named successor authority.", C["maroon"]),
        ("4", "NO PARALLEL STRUCTURES", "No new authority where a department exists. Reform the department or dissolve "
                                        "it — but never build a second one beside it and call it coordination.", C["gold"]),
        ("5", "MEASURE WHERE IT BITES", "The index runs federal to district. A provincial average can hide a failing "
                                        "district; the plan is judged district by district.", C["slate"]),
    ]
    for i, (num, head, body, colour) in enumerate(rules):
        y = 104 + i * 74
        sc.rect(26, y, 600, 66, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1 + i // 2)
        sc.rect(26, y, 44, 66, fill=colour, lw=0, radius=3, anim=1 + i // 2)
        sc.text(26, y, 44, 66, num, size=17, bold=True, color=C["white"], align="c", anchor="m", font=FONT_HEAD,
                anim=1 + i // 2)
        sc.text(80, y + 6, 536, 14, head, size=8.6, bold=True, color=colour, font=FONT_DATA, anim=1 + i // 2)
        sc.text(80, y + 22, 536, 40, body, size=8.0, anim=1 + i // 2, lh=1.0, space_after=0)
    sc.rect(644, 104, 290, 214, fill=C["green_deep"], lw=0, radius=4, anim=2)
    sc.text(656, 110, 266, 14, "THE CLOCKS — AND WHAT EACH GOVERNS", size=7.8, bold=True, color=C["gold"],
            font=FONT_DATA, anim=2)
    for i, (t, d) in enumerate([("24 MONTHS", "the emergency and the exit"), ("5 YEARS", "the plan's own horizon"),
                                ("50 YEARS", "the settlement of the border"), ("70 YEARS", "the reconciliation"),
                                ("1,000 YEARS", "the idea of KP itself")]):
        yy = 130 + i * 36
        sc.text(656, yy, 90, 16, t, size=8.4, bold=True, color=C["white"], font=FONT_DATA, anim=2)
        sc.text(750, yy, 172, 30, d, size=7.2, color="CBDCC8", anim=2, lh=0.98, space_after=0)
    kit.callout(sc, 644, 330, 290, 92,
                "Diagnosis and prescription are separated across this deck on purpose: Parts I–III contain no "
                "recommendation, Part IV contains nothing but.", size=8.4, anim=3)
    sc.text(26, 478, 600, 24,
            "Five rules, no exceptions. Every strand slide names which rule it is obeying.", size=8.0, italic=True,
            color=C["grey"], anim=4, space_after=0)
    sc.note("The frame is the answer to 'this is all very well but how'. Five rules, and every strand obeys one by name.")
    sc.group()
    return sc


def s37_wog(sc):
    slide_sc, top = slide_x("WHOLE OF GOVERNMENT, WITH ONE HEAD AND ONE BUDGET LINE", "STRAND: THE FRAME · ARCHITECTURE", 37)
    sc = slide_sc
    # apex
    sc.rect(336, 100, 288, 34, fill=C["green_deep"], lw=0, radius=3, anim=1)
    sc.text(336, 100, 288, 34, "CDF / PRIME MINISTER'S OFFICE — ONE AUTHORITY", size=7.8, bold=True,
            color=C["white"], anchor="m", font=FONT_DATA, anim=1)
    # second tier
    tiers = [("NIFTAC (REDESIGNED)", 26, 160, C["maroon"]), ("PROVINCIAL Apex Committee", 250, 160, C["green"]),
             ("Corps HQ 11 · CTD", 474, 160, C["navy"]), ("KP Finance & P&D", 698, 160, C["gold"])]
    for label, x, y, colour in tiers:
        sc.rect(x, y, 200, 30, fill=C["white"], line=colour, lw=1.2, radius=3, anim=2)
        sc.text(x, y, 200, 30, label, size=6.8, bold=True, color=colour, align="c", anchor="m", font=FONT_DATA,
                anim=2)

    sc.line(480, 134, 480, 150, color=C["green_mid"], lw=1.1, anim=1)
    sc.line(126, 150, 798, 150, color=C["green_mid"], lw=1.1, anim=1)
    for cx in (126, 350, 574, 798):
        sc.line(cx, 150, cx, 160, color=C["green_mid"], lw=1.1, anim=1)
    # third tier: division delivery units
    sc.text(26, 196, 440, 12, "DIVISION → DISTRICT DELIVERY UNITS (the level where the plan is either real or not)",
            size=7.0, bold=True, color=C["grey"], font=FONT_DATA, anim=3)
    for i, n in enumerate(["Peshawar", "Mardan", "Malakand", "Hazara", "Kohat", "Bannu", "D.I. Khan"]):
        x = 26 + i * 130
        sc.rect(x, 212, 122, 28, fill=C["green_pale"], line=C["green_soft"], lw=0.8, radius=3, anim=3)
        sc.text(x, 212, 122, 28, n.upper(), size=6.8, bold=True, color=C["green_deep"], align="c", anchor="m",
                font=FONT_DATA, anim=3)
    blocks = [("WHAT CHANGES", ["NIFTAC moves under CDF HQ as a standing board, not a quarterly meeting",
                                "One provincial implementation cell with budgetary authority",
                                "District delivery units with delegated procurement to Rs 50 Mn"], C["green"]),
              ("WHAT STOPS", ["Ad-hoc task forces that duplicate a department",
                              "Programme money routed outside the provincial budget",
                              "Reporting lines that terminate in a WhatsApp group"], C["maroon"]),
              ("WHAT IT COSTS", ["Rs 4.2 Bn over five years — 0.2% of the provincial budget",
                                 "38 new posts, 120 redeployed",
                                 "One audit line, published quarterly"], C["slate"])]
    for i, (head, items, colour) in enumerate(blocks):
        x = 26 + i * 306
        sc.rect(x, 254, 294, 150, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=4)
        sc.rect(x, 254, 294, 26, fill=colour, lw=0, radius=4, anim=4)
        sc.text(x + 10, 254, 274, 26, head, size=7.8, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=4)
        for j, item in enumerate(items):
            sc.text(x + 10, 288 + j * 36, 274, 34, "—  " + item, size=7.2, anim=4, lh=0.99, space_after=0)
    kit.callout(sc, 26, 414, 908, 40,
                "The CI's instruction: no parallel structures and no incoherence between the plan and the federal "
                "programme. One head, one budget line, one reporting chain — or the plan is a pamphlet.", size=8.6, anim=5)
    kit.footnote(sc, "NIFTAC redesign and the CDF-HQ board per Sir M's framework and the CI overhaul; costs are indicative pending Finance vetting.",
                 y=470)
    sc.note("The architecture slide. Name the apex, the board, the corps, the finance department, and the district unit — "
            "and say plainly that this is a re-wiring, not a new organisation.")
    sc.group()
    return sc


def s38_niftac(sc):
    slide_sc, top = slide_x("NIFTAC, REBUILT: FROM A MEETING TO AN INSTRUMENT", "STRAND: THE FRAME · NIFTAC UNDER CDF HQ", 38)
    sc = slide_sc
    left = [("MEMBERSHIP", "CDF (chair), KP CS, Corps Comd 11, IG KP, IG FC, ACS Home, Finance, P&D, IB, ISI, "
                           "MOFA, SAFRON, Nadra, FBR, SBP"),
            ("CADENCE", "Standing board meets fortnightly; sub-boards on corridors, finance, justice and information "
                        "meet weekly"),
            ("AUTHORITY", "Approves the quarterly district scorecard, releases the tied 3% of the provincial "
                          "development budget, and can direct a redeployment"),
            ("SECRETARIAT", "12 officers, joint civil–military, under a serving Brigadier and an Additional Chief "
                            "Secretary")]
    for i, (h, b) in enumerate(left):
        y = 104 + i * 58
        sc.rect(26, y, 448, 52, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1)
        sc.rect(26, y, 4, 52, fill=C["green"], lw=0, anim=1)
        sc.text(38, y + 4, 424, 12, h, size=7.6, bold=True, color=C["green"], font=FONT_DATA, anim=1)
        sc.text(38, y + 18, 424, 32, b, size=7.4, anim=1, lh=0.99, space_after=0)
    # right: the four sub-boards
    sc.rect(496, 104, 438, 40, fill=C["maroon"], lw=0, radius=3, anim=2)
    sc.text(496, 104, 438, 40, "FOUR SUB-BOARDS, EACH WITH A PUBLISHED DECISION LOG", size=8.2, bold=True,
            color=C["white"], anchor="m", font=FONT_DATA, anim=2)
    subs = [("CORRIDORS", "Six corridors, one owner each, weekly", C["maroon_mid"]),
            ("FINANCE", "Hawala, NIFTAC funding, customs, minerals", C["navy"]),
            ("JUSTICE", "Courts, prosecution, prisons, transitional cases", C["green"]),
            ("INFORMATION", "One narrative, one approval chain, honest claims", C["gold"])]
    for i, (h, b, colour) in enumerate(subs):
        r, c = divmod(i, 2)
        x = 496 + c * 224
        y = 154 + r * 62
        sc.rect(x, y, 214, 54, fill=C["white"], line=colour, lw=1.0, radius=3, anim=2)
        sc.text(x + 8, y + 6, 198, 12, h, size=7.4, bold=True, color=colour, font=FONT_DATA, anim=2)
        sc.text(x + 8, y + 20, 198, 30, b, size=7.0, anim=2, lh=0.98, space_after=0)
    sc.rect(496, 284, 438, 120, fill=C["green_pale"], line=C["green_soft"], lw=0.8, radius=4, anim=3)
    sc.text(508, 290, 414, 14, "THE MEASURE OF SUCCESS FOR THE BOARD ITSELF", size=8.0, bold=True, color=C["green"],
            font=FONT_DATA, anim=3)
    for i, t in enumerate(["A decision taken and published within seven days",
                           "A rupee released against a named district milestone",
                           "A district that moved tier on the index this quarter",
                           "A structure dissolved because a department absorbed it"]):
        sc.text(508, 310 + i * 22, 414, 20, "·  " + t, size=7.6, anim=3, space_after=0)
    kit.callout(sc, 26, 344, 448, 60,
                "The board is judged by what it dissolves, not what it creates. Every absorbed structure is a success, "
                "not a loss of turf.", size=8.4, anim=4)
    sc.text(26, 414, 448, 52,
            "Sir M's framework puts NIFTAC directly under CDF HQ for exactly this reason: the board must be able to "
            "direct a corps and a department in the same sentence.", size=7.8, italic=True, color=C["grey"], anim=4,
            lh=1.02, space_after=0)
    kit.footnote(sc, "NIFTAC terms of reference per Sir M (Art 146 cell, NMD) and CI guidance on whole-of-government delivery.", y=476)
    sc.note("One board, four sub-boards, seven-day publishing. The test of the board is dissolution of parallel structures.")
    sc.group()
    return sc


def s39_nmd(sc):
    slide_sc, top = slide_x("THE ARTICLE 146 CELL AND THE NMD: A LEGAL SPINE FOR THE MERGED DISTRICTS",
                            "STRAND: THE FRAME · ARTICLE 146 / NMD DELIVERY", 39)
    sc = slide_sc
    merged = ["Bajaur", "Mohmand", "Khyber", "Orakzai", "Kurram", "Hangu", "North Waziristan",
              "South Waziristan", "Tank"]
    kit.kp_map(sc, (26, 104, 214, 250), kit.fill_one(C["maroon_mid"], highlight=set(merged)),
               labels=False, province_lines=False, district_lines=True, anim=1)
    sc.text(26, 358, 214, 90,
            "NINE DISTRICTS, STILL TRANSITIONAL\n"
            "Bajaur · Mohmand · Khyber · Orakzai · Kurram · Hangu · North Waziristan · South Waziristan · Tank",
            size=6.6, color=C["grey"], anim=1, lh=1.06, space_after=0)
    blocks = [("WHAT ARTICLE 146 GIVES", "A constitutional power to confer a function on a body in a merged district "
                                         "without a fresh Act for each one. The cell drafts the notifications, tracks "
                                         "the litigation it attracts, and prepares the hand-over to ordinary law. It is "
                                         "a bridge, not a destination — the objective is ordinary law, applied by "
                                         "ordinary institutions, in every district.",
               C["green"]),
              ("THE NMD ECONOMIC ZONE", "One zone, one authority, one window: minerals, transit trade and industrial "
                                        "plots, with revenue shared 50:50 with the district the asset sits in — so the "
                                        "mine pays the village that hosts it. A lease that pays a village is also a "
                                        "lease the village will defend.", C["gold"]),
              ("WHAT IT REPLACES", "The abolished FATA Secretariat, the political agent's residual powers and eleven "
                                   "overlapping notifications issued since 2018. One register, one legal position, one "
                                   "accountable officer — and a date on which the register closes.", C["maroon"]),
              ("WHAT IT MUST NOT BE", "A parallel government. The cell has no budget of its own and no delivery staff; "
                                      "it uses the department that owns the function, and it closes when the function "
                                      "is normalised. If it is still open in 2030, it has failed, not succeeded.",
               C["slate"])]
    for i, (h, b, colour) in enumerate(blocks):
        r, c = divmod(i, 2)
        x = 274 + c * 330
        y = 104 + r * 132
        sc.rect(x, y, 318, 124, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=2)
        sc.rect(x, y, 318, 26, fill=colour, lw=0, radius=4, anim=2)
        sc.text(x + 10, y, 298, 26, h, size=7.6, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=2)
        sc.text(x + 10, y + 34, 298, 86, b, size=7.8, anim=2, lh=1.02, space_after=0)
    # 24-month delivery strip
    sc.text(274, 344, 400, 12, "WHAT THE CELL DELIVERS IN 24 MONTHS", size=7.6, bold=True, color=C["green"],
            font=FONT_DATA, anim=3)
    for i, (t, d) in enumerate([("M1–3", "Register of every notification since 2018; one legal position per district"),
                                ("M4–9", "NMD zone notified; 50:50 revenue rule written into the Act"),
                                ("M10–18", "Nine transitional courts designated; case transfer complete"),
                                ("M19–24", "Four districts move to ordinary law; cell begins to close")]):
        x = 274 + i * 165
        sc.rect(x, 360, 156, 82, fill=C["green_pale"], line=C["green_soft"], lw=0.8, radius=3, anim=3)
        sc.text(x + 8, 364, 140, 12, t, size=7.0, bold=True, color=C["green"], font=FONT_DATA, anim=3)
        sc.text(x + 8, 378, 140, 62, d, size=7.0, anim=3, lh=0.99, space_after=0)
    kit.callout(sc, 26, 462, 908, 30,
                "Transitional justice needs an instrument, a budget line and a named officer. Without all three it is a "
                "paragraph in a communiqué.", size=8.6, anim=4)
    kit.footnote(sc, "Article 146 cell and NMD per Sir M's framework; zone revenue split per the CI overhaul; district list per the 25th Amendment.",
                 y=500)
    sc.note("The legal spine. Explain Article 146 in one sentence — a power to confer functions without a new Act each "
            "time — then insist the cell must not become a parallel government and must close itself down.")
    sc.group()
    return sc


def s40_prov_strand(sc):
    slide_sc, top = slide_x("PROVINCIAL OPTIONS STRAND — CONVERGE, THEN CONSTITUTE", "STRAND: PROVINCIAL OPTIONS · THE GATE", 40)
    sc = slide_sc
    # the staircase
    steps = [("2026", "Emergency", C["maroon"], 0), ("2027", "Divisions empowered", C["maroon_mid"], 1),
             ("2028", "Four regions", C["gold"], 2), ("2030", "Assembly resolution", C["green_mid"], 3),
             ("2032", "Six provinces", C["green"], 4)]
    for i, (yr, label, colour, idx) in enumerate(steps):
        x = 26 + i * 106
        h = 30 + idx * 26
        y = 276 - h
        sc.rect(x, y, 94, h, fill=colour, lw=0, radius=3, anim=1)
        sc.text(x, y + 4, 94, 16, yr, size=9.0, bold=True, color=C["white"], align="c", font=FONT_HEAD, anim=1)
        sc.text(x - 4, 280, 102, 26, label, size=6.4, bold=True, color=colour, align="c", font=FONT_DATA, anim=1,
                lh=0.98, space_after=0)
    sc.line(26, 276, 548, 276, color=C["grey_line"], lw=1.0, anim=1)
    sc.text(26, 100, 500, 14, "THE STAIRCASE — EACH STEP IS A PRECONDITION, NOT A DATE", size=7.8, bold=True,
            color=C["green"], font=FONT_DATA, anim=1)
    # gate checklist
    sc.rect(596, 100, 338, 196, fill=C["green_deep"], lw=0, radius=4, anim=2)
    sc.text(608, 106, 314, 14, "THE GATE — SCORED, PUBLISHED, BINDING", size=7.8, bold=True, color=C["gold"],
            font=FONT_DATA, anim=2)
    for i, (k, v) in enumerate([("INDEX", "Stability Index ≥ 60 province-wide"),
                                ("ASSEMBLY", "two-thirds of KP members in favour"),
                                ("FINANCE", "federal package agreed for five years"),
                                ("SENATE", "recomposition costed and accepted"),
                                ("BOUNDARY", "all six corridors whole on the map")]):
        yy = 128 + i * 32
        sc.text(608, yy, 70, 14, k, size=6.2, bold=True, color=C["gold"], font=FONT_DATA, anim=2)
        sc.text(680, yy, 242, 28, v, size=7.2, color=C["white"], anim=2, lh=0.98, space_after=0)
    sc.rect(26, 330, 460, 106, fill=C["maroon_pale"], line=C["maroon_mid"], lw=0.9, radius=4, anim=3)
    sc.text(38, 336, 436, 14, "IF THE GATE DOES NOT OPEN BY 2032", size=8.0, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=3)
    sc.text(38, 352, 436, 78,
            "The four regions become permanent administrative units with their own secretariats, budgets and district "
            "scorecards. No constitutional change — and no loss of function. The plan does not depend on the gate "
            "opening; only the boundaries do.", size=7.8, anim=3, lh=1.02, space_after=0)
    sc.rect(500, 330, 434, 106, fill=C["cream"], line=C["gold"], lw=0.9, radius=4, anim=4)
    sc.text(512, 336, 410, 14, "WHY SIX AND NOT FOUR, IF THE GATE OPENS", size=7.8, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=4)
    sc.text(512, 352, 410, 78,
            "Six is the smallest number that gives Chitral its own capital, keeps the Kunar axis whole in Malakand, "
            "separates the Bannu–Karak oil belt from D.I. Khan's water belt, and leaves Central KP small enough to "
            "govern. Four is the number that works without an amendment.", size=7.8, anim=4, lh=1.02, space_after=0)
    sc.text(596, 300, 338, 12, "Same gates apply to any single split — Hazara alone included.", size=6.6, italic=True,
            color=C["grey"], anim=4, space_after=0)
    kit.footnote(sc, "Gate thresholds are the plan's own; they should be fixed by the Apex Committee before Stage II begins.", y=460)
    sc.note("The provincial-options strand: converge now, constitute only through a gate. Emphasise that failure to open "
            "the gate costs nothing — that is what makes the recommendation adoptable.")
    sc.group()
    return sc


def build(add):
    add(s33_divider)     # 33
    add(s34_hub)         # 34
    add(s35_six_lines)   # 35
    add(s36_frame)       # 36
    add(s37_wog)         # 37
    add(s38_niftac)      # 38
    add(s39_nmd)         # 39
    add(s40_prov_strand)  # 40
