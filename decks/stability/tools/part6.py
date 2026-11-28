"""Part VI — delivery: index, money, justice, police, land, CVE, narrative, risk."""
from __future__ import annotations

import kit
import kpgeo
from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD, poly_badge
from scaffold import back_pill, section_divider, slide as slide_x

SEC = "PART VI · DELIVERY — WHO DOES WHAT, BY WHEN, WITH WHAT MONEY"


def s50_divider(sc):
    section_divider(sc, "PART VI", "DELIVERY",
                    "A plan is a schedule with a budget attached. This part carries the index, the money, the courts, "
                    "the police, the land records, the schools, the narrative, the force design, and the honest list of "
                    "ways this fails.",
                    [("The Index", "94 points, federal to district"),
                     ("The money", "Where the rupees come from"),
                     ("The instruments", "Courts, police, land, schools"),
                     ("The risks", "How this plan dies")])
    sc.page = 50
    poly_badge(sc, 892, 8, 52, 50, "50", fill=C["gold"])
    sc.note("Optical break. Delivery is where most plans of this kind collapse, so give it a third of the deck.")
    sc.group()
    return sc


def s51_index(sc):
    slide_sc, top = slide_x("THE KP STABILITY INDEX — 94 POINTS, FEDERAL TO DISTRICT",
                            "PART VI · DELIVERY · THE MEASUREMENT SYSTEM", 51)
    sc = slide_sc
    sc.rect(26, 100, 908, 26, fill=C["green_deep"], lw=0, radius=2, anim=1)
    sc.text(38, 100, 884, 26, "SIX DOMAINS · 94 INDICATORS · ONE SCORECARD · PUBLISHED QUARTERLY", size=7.8,
            bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=1)
    domains = [("SECURITY", 22, C["maroon"], "attacks, IEDs, extortion, clearance-to-civil days"),
               ("GOVERNANCE", 18, C["green"], "posts filled, files cleared, cases disposed"),
               ("JUSTICE", 16, C["navy"], "conviction rate, days to charge, land cases"),
               ("ECONOMY", 16, C["gold"], "jobs, own revenue, minerals leased, credit"),
               ("SOCIETY", 12, C["slate"], "literacy, out-of-school children, health access"),
               ("PERCEPTION", 10, C["green_mid"], "survey: safety, confidence, intent to stay")]
    for i, (name, pts, colour, desc) in enumerate(domains):
        r, c = divmod(i, 3)
        x = 26 + c * 306
        y = 136 + r * 106
        sc.rect(x, y, 294, 96, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=2)
        sc.rect(x, y, 294, 24, fill=colour, lw=0, radius=3, anim=2)
        sc.text(x + 8, y, 200, 24, name, size=7.6, bold=True, color=C["white"], font=FONT_DATA, anchor="m", anim=2)
        sc.text(x + 240, y, 46, 24, f"{pts} pts", size=7.6, bold=True, color=C["white"], align="r", anchor="m",
                font=FONT_DATA, anim=2)
        sc.text(x + 8, y + 32, 278, 24, desc, size=7.2, anim=2, lh=0.98, space_after=0)
        # mini distribution bar
        sc.rect(x + 8, y + 62, 278, 5, fill=C["grey_pale"], lw=0, anim=2)
        sc.rect(x + 8, y + 62, 278 * pts / 22, 5, fill=colour, lw=0, anim=2)
        sc.text(x + 8, y + 72, 278, 18, f"{pts} of 94 indicators" if pts != 22 else "the heaviest domain — and the one "
                "that can improve fastest", size=6.2, italic=True, color=C["grey"], anim=2, space_after=0)
    # thresholds
    sc.rect(26, 356, 448, 96, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=3)
    sc.text(38, 362, 424, 14, "WHAT THE SCORE MEANS", size=7.6, bold=True, color=C["maroon"], font=FONT_DATA, anim=3)
    for i, (band, meaning) in enumerate([("0–39", "emergency administration continues; no handover"),
                                        ("40–59", "police lead inside the district; army in support"),
                                        ("60–79", "civil administration lead; army withdrawn to the border"),
                                        ("80–100", "ordinary district; campaign closed")]):
        yy = 380 + i * 17
        sc.text(38, yy, 40, 16, band, size=7.0, bold=True, color=C["maroon"], font=FONT_DATA, anim=3)
        sc.text(84, yy, 378, 16, meaning, size=7.0, anim=3, space_after=0)
    sc.rect(490, 356, 444, 96, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=4)
    sc.text(502, 362, 420, 14, "WHY DISTRICT LEVEL AND NOT PROVINCIAL", size=7.6, bold=True, color=C["green"],
            font=FONT_DATA, anim=4)
    sc.text(502, 380, 420, 64,
            "A provincial average can hide eleven failing districts behind three good ones. The CI's instruction is "
            "explicit: the index runs federal to district, so the plan can be judged where it is delivered. Every "
            "campaign in Part V is scored this way.", size=7.8, anim=4, lh=1.04, space_after=0)
    kit.callout(sc, 26, 462, 908, 30,
                "One number per district, one dashboard per region, one page per quarter — published, not circulated.",
                size=8.4, anim=5)
    kit.footnote(sc, "Domain weights and thresholds are this plan's proposal, to be fixed by the Apex Committee and audited by an independent panel.", y=502)
    sc.note("The index is the plan's spine: it decides who leads in a district, when the emergency ends, and whether the "
            "gate in Part III opens.")
    sc.group()
    return sc


def s52_exit(sc):
    slide_sc, top = slide_x("THE EXIT — TWELVE DISTRICTS, ONE BENCHMARK EACH", "PART VI · DELIVERY · ENDING THE EMERGENCY", 52)
    sc = slide_sc
    kit.kp_map(sc, (26, 100, 260, 300), kit.fill_one(C["maroon"], highlight={"Peshawar", "Nowshera", "Charsadda",
                                                                            "Mardan", "Swabi", "Kohat", "Hangu",
                                                                            "Karak", "Bannu", "Lakki Marwat",
                                                                            "Tank", "Dera Ismail Khan"},
                                                     stroke=C["white"]),
               labels=False, province_lines=False, district_lines=True, anim=1)
    sc.text(26, 404, 260, 40, "The twelve districts under emergency provisions, 11 Oct 2026.", size=6.6,
            italic=True, color=C["grey"], anim=1, lh=1.0, space_after=0)
    rows = [("PESHAWAR", "conviction rate ≥ 10%", "Q3 2027"),
            ("MARDAN", "no Tier-1 incident for 6 months", "Q4 2027"),
            ("NOWSHERA", "police stations fully staffed", "Q4 2027"),
            ("CHARSADDA", "civil cases disposed in 12 months", "Q1 2028"),
            ("SWABI", "extortion reports closed within 30 days", "Q1 2028"),
            ("KOHAT", "corridor board operating 6 months", "Q2 2027"),
            ("HANGU", "district delivery unit budget executed", "Q2 2027"),
            ("KARAK", "oil-belt police unit stood up", "Q3 2027"),
            ("BANNU", "civil officer in every tehsil", "Q1 2028"),
            ("LAKKI MARWAT", "IED incidents below 2025 baseline", "Q2 2028"),
            ("TANK", "Gomal corridor posts + civil officer", "Q2 2028"),
            ("D.I. KHAN", "CRBC phase 1 physical progress ≥ 40%", "Q4 2028")]
    for i, (d, b, when) in enumerate(rows):
        r, c = divmod(i, 2)
        x = 300 + c * 322
        y = 100 + r * 34
        sc.rect(x, y, 310, 30, fill=C["white"] if (i // 2) % 2 == 0 else C["grey_pale"], line=C["grey_line"], lw=0.5,
                anim=2)
        sc.text(x + 6, y, 96, 30, d, size=6.4, bold=True, color=C["green_deep"], anchor="m", anim=2)
        sc.text(x + 104, y, 150, 30, b, size=6.4, anchor="m", anim=2, lh=0.96, space_after=0)
        sc.text(x + 258, y, 48, 30, when, size=6.4, bold=True, color=C["maroon"], anchor="m", font=FONT_DATA, anim=2)
    sc.rect(300, 316, 632, 92, fill=C["green_deep"], lw=0, radius=3, anim=3)
    sc.text(312, 320, 608, 14, "THE MECHANISM", size=7.4, bold=True, color=C["gold"], font=FONT_DATA, anim=3)
    for i, t in enumerate(["Apex Committee reviews the twelve benchmarks monthly; a miss is published, not explained",
                           "Each benchmark met removes one district from the notification within 30 days",
                           "The emergency lapses on 11 Apr 2027 by operation of law — this schedule must beat it",
                           "No extension is requested for a district that has met its benchmark"]):
        sc.text(312, 338 + i * 17, 608, 16, "·  " + t, size=7.2, color=C["white"], anim=3, space_after=0)
    kit.callout(sc, 26, 404, 260, 52,
                "The emergency ends district by district, on evidence, not at once by decree.", size=7.8, anim=4)
    kit.footnote(sc, "Twelve districts per the 11 Oct 2026 notification; the April 2027 lapse date is statutory, not a policy choice.", y=470, w=908)
    sc.note("This is the slide that answers 'what replaces the emergency'. Twelve districts, twelve benchmarks, twelve "
            "exit dates — and the statutory lapse in April 2027 as the forcing function.")
    sc.group()
    return sc


def s53_money(sc):
    slide_sc, top = slide_x("THE MONEY — Rs 1,049 Bn OVER FIVE YEARS, AND WHERE IT COMES FROM",
                            "PART VI · DELIVERY · FINANCING", 53)
    sc = slide_sc
    stack = [("FEDERAL PACKAGE", "Rs 490 Bn", "unlocked against milestone; Rs 160 Bn KP package re-based by domain",
              C["green"], 0.47),
             ("PROVINCIAL ADP", "Rs 310 Bn", "tied 3% released quarterly against the district scorecard", C["navy"], 0.29),
             ("OWN REVENUE", "Rs 150 Bn", "minerals, property tax, hydel, tourism — from 7% to 12% of the budget", C["gold"], 0.14),
             ("DONOR / IFI", "Rs 99 Bn", "WB, ADB, AIIB — conditional on a published index", C["slate"], 0.10)]
    for i, (name, amount, note, colour, share) in enumerate(stack):
        y = 104 + i * 58
        sc.rect(26, y, 420, 50, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1)
        sc.rect(26, y, 6, 50, fill=colour, lw=0, anim=1)
        sc.text(40, y + 4, 130, 14, name, size=6.8, bold=True, color=colour, font=FONT_DATA, anim=1)
        sc.text(40, y + 18, 120, 24, amount, size=11.4, bold=True, color=C["green_deep"], font=FONT_HEAD, anim=1)
        sc.text(166, y + 8, 272, 38, note, size=7.0, anim=1, lh=0.98, space_after=0)
        sc.rect(456, y + 18, 320 * share / 0.47, 12, fill=colour, lw=0, anim=1)
        sc.text(456 + 320 * share / 0.47 + 6, y + 16, 60, 16, f"{share * 100:.0f}%", size=7.0, bold=True,
                color=colour, font=FONT_DATA, anim=1)
    sc.rect(26, 344, 908, 48, fill=C["green_deep"], lw=0, radius=3, anim=2)
    sc.text(38, 344, 240, 48, "TOTAL · Rs 1,049 Bn", size=13.0, bold=True, color=C["white"], font=FONT_HEAD,
            anchor="m", anim=2)
    sc.text(286, 344, 636, 48, "Rs 210 Bn a year against a Rs 2.18 trn provincial budget — 9.6% of the budget for the "
                               "one problem that determines whether the other 90% is spendable.", size=8.0,
            color="CBDCC8", anchor="m", anim=2, lh=1.04, space_after=0)
    # what is already unlocked
    for i, (v, l, colour) in enumerate([("Rs 169 Bn", "unlocked by reaching milestones", C["green"]),
                                        ("Rs 150 Bn", "untied and currently unspent", C["gold"]),
                                        ("Rs 0.5 Bn", "extortion flow per month that the plan must displace", C["maroon"])]):
        kit.stat(sc, 26 + i * 306, 404, 294, 52, v, l, accent=colour, value_size=12.6, value_color=colour, anim=3)
    kit.callout(sc, 26, 466, 908, 26,
                "The money is not the constraint. The constraint is that no rupee is currently tied to a district "
                "milestone — which is what the tied 3% exists to fix.", size=8.2, anim=4)
    kit.footnote(sc, "Package figures per the NSP deck's fiscal chapter; donor envelope indicative; all figures to be "
                     "vetted by the KP Finance Department before publication.", y=502)
    sc.note("The money slide answers 'how much' before anyone asks. Emphasise the tied 3%: it is the only mechanism in "
            "the plan that forces a department to accept a district scorecard.")
    sc.group()
    return sc


def s54_justice(sc):
    slide_sc, top = slide_x("JUSTICE FIRST — BECAUSE EVERY OTHER REFORM DEPENDS ON IT", "PART VI · INSTRUMENTS · COURTS",
                            54)
    sc = slide_sc
    sc.rect(26, 100, 908, 26, fill=C["maroon"], lw=0, radius=2, anim=1)
    sc.text(38, 100, 884, 26, "THE SEQUENCE IS NOT NEGOTIABLE: A COURT THAT CONVICTS IS THE PRECONDITION FOR A POLICE "
                              "THAT LEADS", size=7.8, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=1)
    blocks = [("THE CASELOAD", ["3,057 pending in Khyber with 8 judges — 3,062 a judge",
                                "1,592 pending in Bajaur with 7 judges",
                                "No forensic laboratory in the province",
                                "Conviction rate 4%; charges rest on confession"], C["maroon"]),
              ("THE FIX — 24 MONTHS", ["Nine transitional courts designated in the merged districts",
                                       "A provincial forensic laboratory at Peshawar with two mobile units",
                                       "ADR Act 2020 made binding with a cost schedule",
                                       "Judicial secretariat with power to transfer and to publish delay"], C["navy"]),
              ("TRANSITIONAL JUSTICE", ["A statutory commission with subpoena power and a two-year mandate",
                                        "Case prioritisation: enforced disappearance, land, detention",
                                        "Restorative track for low-level combatants, with a public register",
                                        "No amnesty for the organisers of the 2014–26 campaign"], C["green"])]
    for i, (head, items, colour) in enumerate(blocks):
        x = 26 + i * 306
        sc.rect(x, 136, 294, 190, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, shadow=True, anim=2)
        sc.rect(x, 136, 294, 28, fill=colour, lw=0, radius=4, anim=2)
        sc.text(x + 10, 136, 274, 28, head, size=7.8, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=2)
        for j, item in enumerate(items):
            sc.text(x + 10, 174 + j * 38, 274, 36, "—  " + item, size=7.4, anim=2, lh=0.99, space_after=0)
    # the 4% argument
    sc.rect(26, 340, 448, 112, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=3)
    sc.text(38, 346, 424, 14, "WHY 4% IS A STABILITY FACT, NOT A LEGAL ONE", size=7.6, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=3)
    sc.text(38, 364, 424, 80,
            "A militant released on a weak file returns to the same village with proof that the state's courts do not "
            "work. Every acquittal is a recruiting poster. Raising the conviction rate is the cheapest counter-"
            "insurgency measure available to the province — and the slowest.", size=7.8, anim=3, lh=1.04, space_after=0)
    sc.rect(490, 340, 444, 112, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=4)
    sc.text(502, 346, 420, 14, "THE THREE MEASURES", size=7.6, bold=True, color=C["green"], font=FONT_DATA, anim=4)
    for i, (v, l, colour) in enumerate([("12%", "conviction rate by 2029", C["maroon"]),
                                        ("6 mo", "arrest to charge", C["navy"]),
                                        ("90%", "land cases decided in 18 months", C["green"])]):
        x = 502 + i * 144
        sc.text(x, 366, 136, 30, v, size=16.0, bold=True, color=colour, font=FONT_HEAD, anim=4)
        sc.text(x, 398, 136, 44, l, size=7.0, color=C["grey"], anim=4, lh=1.0, space_after=0)
    kit.callout(sc, 26, 464, 908, 26,
                "Judiciary first — before police reform, before local government, before any boundary change. A court "
                "that cannot convict makes every other institution a rumour.", size=8.2, anim=5)
    kit.footnote(sc, "Caseload per the Peshawar High Court registrar; conviction rate per the prosecution service; both as "
                     "cited in the NSP deck.", y=500)
    sc.note("Justice first is the CI's own instruction and it is also the sequencing logic: without conviction, police "
            "reform is a uniform change and CVE is a leaflet.")
    sc.group()
    return sc


def s55_police(sc):
    slide_sc, top = slide_x("POLICE REFORM — THE FORCE THAT MUST LEAD ONCE THE ARMY STEPS BACK",
                            "PART VI · INSTRUMENTS · KP POLICE", 55)
    sc = slide_sc
    sc.text(26, 100, 448, 12, "FROM A FORCE THAT HOLDS GROUND TO A FORCE THAT HOLDS A DISTRICT", size=7.2, bold=True,
            color=C["green"], font=FONT_DATA, anim=1)
    for i, (v, l, colour) in enumerate([("17,000", "posts vacant", C["maroon"]), ("2,000", "of them in CTD", C["maroon_mid"]),
                                        ("1 : 1,100", "police to population", C["navy"])]):
        kit.stat(sc, 26 + i * 150, 118, 142, 56, v, l, accent=colour, value_size=12.4, value_color=colour, anim=1)
    pillars = [("PEOPLE", ["Fill 17,000 posts in 24 months, CTD first",
                           "Pay parity with the Army at equal rank, including shuhada package",
                           "Recruit 30% from the merged districts, by district quota"], C["green"]),
               ("STRUCTURE", ["Elite Force released from VIP protocol to a provincial reserve",
                              "Levies integrated into the police as a border wing",
                              "One CTD wing per region, reporting to the regional campaign lead"], C["navy"]),
               ("ACCOUNTABILITY", ["PSRP and ADS applied with published disposal times",
                                   "Body cameras on every CTD raid; a public complaint register",
                                   "Quarterly public report: cases, convictions, complaints, discipline"], C["maroon"])]
    for i, (head, items, colour) in enumerate(pillars):
        x = 26 + i * 306
        sc.rect(x, 190, 294, 158, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, shadow=True, anim=2)
        sc.rect(x, 190, 294, 26, fill=colour, lw=0, radius=4, anim=2)
        sc.text(x + 10, 190, 274, 26, head, size=7.8, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=2)
        for j, item in enumerate(items):
            sc.text(x + 10, 226 + j * 40, 274, 38, "—  " + item, size=7.4, anim=2, lh=0.99, space_after=0)
    sc.rect(26, 362, 448, 96, fill=C["green_deep"], lw=0, radius=3, anim=3)
    sc.text(38, 368, 424, 14, "THE HANDOVER RULE — 100:0 TO 0:100", size=7.6, bold=True, color=C["gold"],
            font=FONT_DATA, anim=3)
    sc.text(38, 386, 424, 66,
            "At the start of a campaign the army holds 100% of the lead and police 0%. By exit the ratio is reversed, "
            "and the reversal is evidenced by the index — not by a ceremony. Every quarter the ratio is published for "
            "every district.", size=7.8, color=C["white"], anim=3, lh=1.04, space_after=0)
    sc.rect(490, 362, 444, 96, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=4)
    sc.text(502, 368, 420, 14, "WHAT POLICE REFORM IS NOT", size=7.6, bold=True, color=C["maroon"], font=FONT_DATA,
            anim=4)
    sc.text(502, 386, 420, 66,
            "It is not a new force, a new uniform or a new acronym. KP already has the legal framework — PSRP, ADS, "
            "the Police Act 2017. What it does not have is a conviction rate, forensic capacity or a posting system "
            "that rewards a district officer for staying.", size=7.8, anim=4, lh=1.04, space_after=0)
    kit.callout(sc, 26, 468, 908, 26,
                "The army can clear a district in weeks. Only the police can hold it for years — and only if the courts "
                "convict.", size=8.2, anim=5)
    kit.footnote(sc, "Vacancies and ratios per KP Police; PSRP and ADS per the Police Act 2017; levies integration per the CI overhaul.", y=502)
    sc.note("Police reform is the hinge between the military phase and civil lead. The 100:0 to 0:100 rule is the "
            "clearest thing in the plan to put on a wall.")
    sc.group()
    return sc


def s56_land(sc):
    slide_sc, top = slide_x("LAND, PROPERTY AND CREDIT — THE QUIETEST INSTRUMENT IN THE PLAN",
                            "PART VI · INSTRUMENTS · LAND AND CAPITAL", 56)
    sc = slide_sc
    # left: the chain
    sc.text(26, 100, 300, 12, "THE CHAIN FROM A FIELD TO A LOAN", size=7.2, bold=True, color=C["green"],
            font=FONT_DATA, anim=1)
    chain = [("SETTLEMENT", "Record every parcel in the merged districts for the first time"),
             ("TITLE", "Issue a tamper-proof title linked to Nadra and the land record"),
             ("VALUE", "Assess and publish market value; capture it on the CRBC command area"),
             ("CREDIT", "Accept the title as collateral; mandate banks to lend against it"),
             ("TAX", "A property tax the district keeps a share of")]
    for i, (h, b) in enumerate(chain):
        y = 118 + i * 58
        sc.rect(26, y, 300, 50, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1)
        sc.rect(26, y, 3, 50, fill=C["green"], lw=0, anim=1)
        sc.text(38, y + 4, 280, 12, h, size=7.0, bold=True, color=C["green"], font=FONT_DATA, anim=1)
        sc.text(38, y + 18, 280, 30, b, size=7.2, anim=1, lh=0.98, space_after=0)
        if i < len(chain) - 1:
            sc.line(46, y + 50, 46, y + 58, color=C["green"], lw=1.0, arrow=True, anim=1)
    # right: why it matters
    sc.rect(346, 100, 588, 96, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=2)
    sc.text(358, 106, 564, 14, "WHY LAND IS A SECURITY INSTRUMENT", size=7.6, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=2)
    sc.text(358, 124, 564, 66,
            "Land disputes are the most reliable precursor to local violence in the merged districts, and the most "
            "common grievance a militant can speak to. A recorded title is the cheapest way to remove an argument from "
            "the armed space.", size=8.0, anim=2, lh=1.04, space_after=0)
    facts = [("THE GAP", "No cadastral record in most merged districts; the 2018 merger did not create one.", C["maroon"]),
             ("THE COST", "A dispute that reaches court takes 6–9 years; most never reach a court.", C["navy"]),
             ("THE PRIZE", "Land value on the CRBC command area alone rises 4–7× once water is delivered.", C["green"]),
             ("THE RISK", "Digitisation without adjudication transfers land to the connected and calls it modernisation.", C["gold"])]
    for i, (h, b, colour) in enumerate(facts):
        r, c = divmod(i, 2)
        x = 346 + c * 298
        y = 208 + r * 78
        sc.rect(x, y, 286, 70, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=3)
        sc.text(x + 8, y + 5, 270, 12, h, size=7.0, bold=True, color=colour, font=FONT_DATA, anim=3)
        sc.text(x + 8, y + 19, 270, 46, b, size=7.4, anim=3, lh=1.0, space_after=0)
    sc.rect(346, 368, 588, 90, fill=C["green_deep"], lw=0, radius=3, anim=4)
    sc.text(358, 374, 564, 14, "THE FOUR-POINT PROPERTY PROGRAMME (24 MONTHS)", size=7.6, bold=True, color=C["gold"],
            font=FONT_DATA, anim=4)
    for i, t in enumerate(["Adjudicate and record 2.4 million parcels in nine districts",
                           "Tie every title to Nadra and to the provincial land record system",
                           "Mandate collateral acceptance; publish each bank's lending against titled land",
                           "Capture CRBC land value for the district, not the treasury alone"]):
        sc.text(358, 392 + i * 16, 564, 15, "·  " + t, size=7.2, color=C["white"], anim=4, space_after=0)
    kit.footnote(sc, "Land record status per the Board of Revenue; CRBC value uplift per the Irrigation Department's own "
                     "project appraisal.", y=472)
    sc.note("The quietest instrument: a land record. Say plainly that digitising without adjudicating is a land grab "
            "with a spreadsheet.")
    sc.group()
    return sc


def s57_economy(sc):
    slide_sc, top = slide_x("THE ILLEGAL ECONOMY — SEVEN ACTIONS THAT MOVE MONEY OUT OF THE ARMED SPACE",
                            "PART VI · INSTRUMENTS · ILLICIT FINANCE AND SUPPLY CHAINS", 57)
    sc = slide_sc
    acts = [("1", "BULK CASH", "Lower the reporting threshold and mandate quarterly bank reporting to the FMU; publish "
                               "freezes within 48 hours", C["maroon"]),
            ("2", "HAWALA", "Licence and register the hundi network rather than deny it; criminalise only unlicensed "
                            "transfers above Rs 5 Mn", C["maroon_mid"]),
            ("3", "USDT / VASP", "Bring virtual-asset providers under SBP registration; require wallet attribution above "
                                 "a threshold", C["navy"]),
            ("4", "EXPLOSIVES", "One transit tracker from mine to magazine; merge the 1884 and 2013 Acts into one KP "
                                "regime with a serial register", C["amber"]),
            ("5", "NARCOTICS", "Seize and destroy with a public tally; treat the corridor as a public-health and finance "
                               "problem, not a police one", C["slate"]),
            ("6", "SUPPLY CHAINS", "Screen contractors on public works for ownership linkage; audit AliExpress and "
                                   "cross-border e-commerce imports of drone parts", C["green"]),
            ("7", "PROCUREMENT", "Publish every contract above Rs 50 Mn; a beneficial-ownership register for any firm "
                                 "bidding for a security contract", C["green_deep"])]
    for i, (n, h, b, colour) in enumerate(acts):
        r, c = divmod(i, 2)
        x = 26 + c * 456
        y = 100 + r * 62
        sc.rect(x, y, 444, 54, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1 + r)
        sc.rect(x, y, 26, 54, fill=colour, lw=0, radius=3, anim=1 + r)
        sc.text(x, y, 26, 54, n, size=10.4, bold=True, color=C["white"], align="c", anchor="m", font=FONT_HEAD,
                anim=1 + r)
        sc.text(x + 34, y + 4, 180, 12, h, size=7.0, bold=True, color=colour, font=FONT_DATA, anim=1 + r)
        sc.text(x + 34, y + 18, 402, 32, b, size=7.0, anim=1 + r, lh=0.98, space_after=0)
    sc.rect(26, 288, 908, 84, fill=C["green_deep"], lw=0, radius=3, anim=3)
    sc.text(38, 292, 884, 14, "THE PRINCIPLE — DISPLACE THE FLOW, DO NOT JUST CHASE THE COURIER", size=7.8, bold=True,
            color=C["gold"], font=FONT_DATA, anim=3)
    sc.text(38, 310, 884, 56,
            "Every action above changes the cost of moving money or materiel, not the number of arrests. A registered "
            "hawala network can be audited; a denied one cannot. A serial-numbered explosives register can be traced; a "
            "split statute cannot. The objective is to make the illegal economy expensive enough that the legal one "
            "wins on margin — because that is the only contest the state can actually win.", size=8.0,
            color=C["white"], anim=3, lh=1.06, space_after=0)
    # what it displaces
    for i, (v, l, colour) in enumerate([("Rs 0.5 Bn", "monthly extortion flow the plan must displace", C["maroon"]),
                                        ("Rs 6 Bn", "annual illegal mineral extraction, low estimate", C["gold"]),
                                        ("170", "drones recovered or intercepted in 2026", C["navy"])]):
        kit.stat(sc, 26 + i * 306, 388, 294, 52, v, l, accent=colour, value_size=12.6, value_color=colour, anim=4)
    kit.callout(sc, 26, 452, 908, 30,
                "Crime funds the militant and supplies his explosives. Treat the money and the materiel as one target, "
                "because they are.", size=8.4, anim=5)
    kit.footnote(sc, "Thresholds and actions per the CI overhaul's illegal-economy annex; flows are estimates and are labelled as such.", y=490)
    sc.note("Seven actions, each one a cost imposed on the flow rather than an arrest count. The registered-hawala "
            "argument is the one that surprises rooms — explain it slowly.")
    sc.group()
    return sc


def s58_cve(sc):
    slide_sc, top = slide_x("EDUCATION AND CVE — THE ONLY INSTRUMENT THAT WORKS IN TWENTY YEARS",
                            "PART VI · INSTRUMENTS · SOCIETY AND PREVENTION", 58)
    sc = slide_sc
    sc.text(26, 100, 440, 12, "THE GAP THE PLAN MUST CLOSE BY 2032", size=7.2, bold=True, color=C["green"],
            font=FONT_DATA, anim=1)
    for i, (nm, v) in enumerate([("Abbottabad", 77), ("Peshawar", 55), ("Malakand", 46), ("Kohistan", 23),
                                 ("Kolai Palas", 19)]):
        y = 120 + i * 24
        sc.text(26, y, 84, 20, nm, size=6.6, anchor="m", font=FONT_DATA, anim=1)
        sc.rect(114, y + 5, 290, 9, fill=C["grey_pale"], lw=0, anim=1)
        sc.rect(114, y + 5, 290 * v / 85, 9, fill=C["green"] if v > 40 else C["maroon_mid"], lw=0, anim=1)
        sc.text(410, y, 40, 20, f"{v}%", size=6.8, bold=True, color=C["green_deep"], anchor="m",
                font=FONT_DATA, anim=1)
    sc.text(26, 244, 430, 22, "Literacy, per cent — the same province, a 58-point spread.", size=6.8, italic=True,
            color=C["grey"], anim=1, space_after=0)
    blocks = [("SCHOOLS, NOT SLOGANS", ["12,400 out-of-school children in the four Kohistan and Chitral districts",
                                       "2,100 teacher posts in the merged districts, 38% absentee",
                                       "Curriculum reform is a federal question; attendance is a district one"], C["green"]),
              ("CVE THAT IS NOT A POLICE PROGRAMME", ["District CVE boards chaired by the DC, not the CTD",
                                                      "Reintegration panels for returnees and released detainees",
                                                      "Family and community referral before a criminal referral"], C["navy"]),
              ("WHAT DOES NOT WORK", ["Poster campaigns with no service behind them",
                                      "Cash for attendance without a school within 3 km",
                                      "De-radicalisation centres that are, in practice, detention"], C["maroon"])]
    for i, (head, items, colour) in enumerate(blocks):
        x = 480 + (i % 2) * 232 if i < 2 else 480
        y = 100 if i < 2 else 262
        w = 220 if i < 2 else 452
        sc.rect(x, y, w, 154, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=2)
        sc.rect(x, y, w, 24, fill=colour, lw=0, radius=3, anim=2)
        sc.text(x + 8, y, w - 16, 24, head, size=6.8, bold=True, color=C["white"], font=FONT_DATA, anchor="m", anim=2)
        for j, item in enumerate(items):
            sc.text(x + 8, y + 32 + j * 38, w - 16, 36, "—  " + item, size=7.0, anim=2, lh=0.97, space_after=0)
    sc.rect(480, 424, 452, 52, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=3)
    sc.text(492, 428, 428, 44,
            "The twenty-year test: a child in Kolai Palas who finishes matric in 2044 is the first person in that "
            "district the militants cannot recruit. That is the plan's real horizon.", size=7.8, anim=3, lh=1.02,
            space_after=0)
    kit.callout(sc, 26, 288, 430, 66,
                "CVE fails when it is a police programme with an education budget. It works when the district officer "
                "owns the school and the police own the file.", size=8.2, anim=4)
    sc.rect(26, 366, 430, 48, fill=C["cream"], line=C["gold"], lw=0.8, radius=3, anim=4)
    sc.text(38, 366, 90, 48, "38%", size=16.0, bold=True, color=C["maroon"], anchor="m", font=FONT_HEAD, anim=4)
    sc.text(134, 366, 312, 48, "teacher absenteeism in the merged districts — the gap between a post and a classroom",
            size=7.2, anchor="m", anim=4, lh=1.0, space_after=0)
    kit.footnote(sc, "Literacy per PBS Census 2023; out-of-school and absentee figures per the KP Education Department as "
                     "cited in the NSP deck.", y=496)
    sc.note("CVE slide without a single security statistic on it, on purpose: the argument is that prevention is a "
            "school-attendance problem with a twenty-year payoff.")
    sc.group()
    return sc


def s59_narrative(sc):
    slide_sc, top = slide_x("THE NARRATIVE — HONEST INFORMATION OPERATIONS AND THE PASHTUNISTAN FLIP",
                            "PART VI · INSTRUMENTS · INFORMATION AND THE DIASPORA", 59)
    sc = slide_sc
    sc.rect(26, 100, 908, 26, fill=C["maroon"], lw=0, radius=2, anim=1)
    sc.text(38, 100, 884, 26, "HONEST INFORMATION OPERATIONS — NO CLAIM THE STATE CANNOT EVIDENCE IN 48 HOURS", size=7.6, bold=True, color=C["white"], anchor="m",
            font=FONT_DATA, anim=1)
    rules = [("CLAIM DISCIPLINE", "Every operational claim carries a date, a place and a source the province can publish. "
                                  "A false claim is a recruitment gift."),
             ("ONE NARRATIVE", "One approval chain in the NIFTAC information sub-board. No formation, department or "
                               "minister speaks with a separate script."),
             ("THE AFGHAN AUDIENCE", "Speak to Afghans as people, not as a state. The FAK's cost to Afghan households is "
                                     "the story we have never told."),
             ("THE DIASPORA", "715,400 returnees and 733,734 PoR holders: a constituency inside Afghanistan that knows "
                              "what Pakistan actually did for it.")]
    for i, (h, b) in enumerate(rules):
        y = 136 + i * 62
        sc.rect(26, y, 448, 54, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=2)
        sc.rect(26, y, 3, 54, fill=C["maroon"], lw=0, anim=2)
        sc.text(38, y + 4, 428, 12, h, size=7.2, bold=True, color=C["maroon"], font=FONT_DATA, anim=2)
        sc.text(38, y + 18, 428, 32, b, size=7.2, anim=2, lh=0.98, space_after=0)
    # pashtunistan flip
    sc.rect(496, 104, 438, 128, fill=C["green_deep"], lw=0, radius=4, anim=3)
    sc.text(508, 110, 414, 14, "THE PASHTUNISTAN FLIP", size=8.0, bold=True, color=C["gold"], font=FONT_DATA, anim=3)
    sc.text(508, 128, 414, 98,
            "Kabul has used the Durand Line and the Pashtun question as a lever for seventy years. The counter is not to "
            "deny the lever but to remove its hinge: visible Pashtun inclusion in the KP plan itself — language, "
            "district quotas, cultural funding, and a settlement that offers the border communities what the lever only "
            "promises.", size=8.0, color=C["white"], anim=3, lh=1.04, space_after=0)
    sc.rect(496, 242, 438, 96, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=4)
    sc.text(508, 248, 414, 14, "WHAT HONEST IO LOOKS LIKE IN PRACTICE", size=7.6, bold=True, color=C["green"],
            font=FONT_DATA, anim=4)
    for i, t in enumerate(["A weekly published incident ledger, including our own losses and mistakes",
                           "Correction within 24 hours, on the same channel, with the same prominence",
                           "No claim of a 'cleared area' without a named civil officer in post"]):
        sc.text(508, 268 + i * 22, 414, 20, "·  " + t, size=7.2, anim=4, space_after=0)
    sc.rect(496, 348, 438, 92, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=5)
    sc.text(508, 354, 414, 14, "THE ASYMMETRY WE CAN EXPLOIT", size=7.6, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=5)
    sc.text(508, 372, 414, 62,
            "The FAK must lie to its own population about who is dying and why. We do not have to. Honesty is the one "
            "asymmetric advantage that costs nothing and cannot be imitated.", size=7.8, anim=5, lh=1.04, space_after=0)
    kit.callout(sc, 26, 386, 448, 66,
                "Information operations are not a support function. In a war where the insurgent recruits on grievance, "
                "the narrative is the main effort in the districts we are not fighting in.", size=8.2, anim=6)
    kit.footnote(sc, "UNHCR and IOM return data to 3 Oct 2026; narrative rules per CI guidance on honest IO and the Afghan diaspora.", y=470)
    sc.note("Two ideas: honest IO as an asymmetric advantage, and the Pashtunistan flip — remove the hinge by including "
            "the border communities in the plan rather than arguing about the line.")
    sc.group()
    return sc


def s60_force(sc):
    slide_sc, top = slide_x("FORCE REDESIGN — SUB-PROVINCIAL FORMATIONS AND THE TWELVE MoPs",
                            "PART VI · INSTRUMENTS · MILITARY AND CT", 60)
    sc = slide_sc
    kit.kp_map(sc, (26, 104, 250, 300), kit.fill_provinces(), labels=False, district_lines=True, anim=1)
    # sub-provincial formation markers
    for i, (pid, name, _sub) in enumerate(kpgeo.PROVINCES):
        lon, lat = kpgeo.centre(kpgeo.province_geom(pid))
        px, py, _ = kit._to_pt(lon, lat, (26, 104, 250, 300))
        sc.rect(px - 5, py - 5, 10, 10, fill=C["maroon"], line="FFFFFF", lw=0.8, anim=1)
    sc.text(26, 410, 250, 44, "One sub-provincial formation per campaign region — commanded at brigade level, "
                              "accountable to the campaign lead, not to a distant division.", size=6.8, italic=True,
            color=C["grey"], anim=1, lh=1.0, space_after=0)
    blocks = [("THE REDESIGN", ["Six sub-provincial formations, one per campaign region",
                                "CTD wings co-located with each formation — one intelligence picture",
                                "Border posts on the six corridors under a single corridor commander",
                                "Elite Force as a provincial reserve, not a VIP escort"], C["maroon"]),
              ("THE TWELVE MoPs", ["Corridor control · border management · CTD fusion · police handover",
                                   "Explosives tracking · drone defence · information · civil liaison",
                                   "Each MoP has a named formation, a budget line and a district measure"], C["navy"]),
              ("WHAT THE ARMY DOES NOT DO", ["Run a district's administration",
                                             "Choose a DC or a police officer",
                                             "Deliver a school, a road or a canal",
                                             "Certify its own success"], C["green"])]
    for i, (head, items, colour) in enumerate(blocks):
        y = 104 + i * 106
        sc.rect(296, y, 638, 96, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=2)
        sc.rect(296, y, 638, 24, fill=colour, lw=0, radius=3, anim=2)
        sc.text(306, y, 618, 24, head, size=7.6, bold=True, color=C["white"], font=FONT_DATA, anchor="m", anim=2)
        for j, item in enumerate(items):
            sc.text(306, y + 30 + j * 17, 618, 16, "—  " + item, size=7.2, anim=2, space_after=0)
    kit.callout(sc, 26, 462, 908, 28,
                "The force design follows the corridor, not the district: a formation that owns half a corridor owns "
                "nothing.", size=8.4, anim=3)
    kit.footnote(sc, "Formations and MoPs per Sir M's military redesign and the CI overhaul's CT chapter; boundaries per the six-province map.", y=500)
    sc.note("Force design: six formations that match six campaign regions, and twelve MoPs with named owners. The "
            "negative list is what makes the handover real.")
    sc.group()
    return sc


def s61_afghan(sc):
    slide_sc, top = slide_x("AFGHANISTAN — FROM COMPLIANCE TO A COOPERATIVE RELATIONSHIP",
                            "PART VI · INSTRUMENTS · THE WESTERN NEIGHBOUR", 61)
    sc = slide_sc
    sc.text(26, 100, 440, 12, "FOUR TRACKS, RUN IN PARALLEL", size=7.2, bold=True, color=C["green"],
            font=FONT_DATA, anim=1)
    tracks = [("SECURITY", "Sanctuary is non-negotiable: evidence packages, named formations and a public tally of "
                           "cross-border incidents. Coercion stays available and stays credible.", C["maroon"]),
              ("TRADE", "Transit, electricity and fruit in exchange for verified action on sanctuaries. Leverage spent "
                        "on a schedule, not on a temper.", C["gold"]),
              ("PEOPLE", "Consular access, family visits, medical referrals and the return process handled with dignity "
                         "— the cheapest influence Pakistan can buy.", C["green"]),
              ("NARRATIVE", "Speak to Afghans about the cost of hosting the FAK, not to Kabul about the Durand Line.",
               C["navy"])]
    for i, (h, b, colour) in enumerate(tracks):
        y = 118 + i * 84
        sc.rect(26, y, 448, 74, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1)
        sc.rect(26, y, 448, 3, fill=colour, lw=0, anim=1)
        sc.text(38, y + 8, 424, 12, h, size=7.4, bold=True, color=colour, font=FONT_DATA, anim=1)
        sc.text(38, y + 24, 424, 44, b, size=7.4, anim=1, lh=1.0, space_after=0)
    # right: the ask and the give
    sc.rect(496, 100, 438, 150, fill=C["green_deep"], lw=0, radius=4, anim=2)
    sc.text(508, 106, 414, 14, "WHAT WE ASK", size=8.0, bold=True, color=C["gold"], font=FONT_DATA, anim=2)
    for i, t in enumerate(["Verified closure of FAK camps and command nodes",
                           "A joint incident-investigation channel with published findings",
                           "An end to cross-border firing from populated areas",
                           "Acceptance of the border as a working line, pending a political settlement"]):
        sc.text(508, 128 + i * 28, 414, 26, "·  " + t, size=7.4, color=C["white"], anim=2, lh=0.98, space_after=0)
    sc.rect(496, 262, 438, 150, fill=C["cream"], line=C["gold"], lw=0.9, radius=4, anim=3)
    sc.text(508, 268, 414, 14, "WHAT WE GIVE", size=8.0, bold=True, color=C["maroon"], font=FONT_DATA, anim=3)
    for i, t in enumerate(["Transit and trade facilitation on a published schedule",
                           "Electricity and health referrals for border provinces",
                           "Dignified, orderly return — no collective punishment",
                           "A quiet channel on water and on the Torkham–Chaman regimes"]):
        sc.text(508, 290 + i * 28, 414, 26, "·  " + t, size=7.4, anim=3, lh=0.98, space_after=0)
    kit.callout(sc, 26, 452, 908, 34,
                "Coercion without contact produces compliance at best. The plan keeps the coercion and adds the "
                "contact — because a compliant Afghanistan is not a cooperative one.", size=8.6, anim=4)
    kit.footnote(sc, "Tracks synthesised from the CI guidance on the Afghan dimension, Sir M's Afghanistan actions and the NSP deck's border chapter.",
                 y=496)
    sc.note("The Afghanistan slide the CI asked for: same hard security ask, plus trade, people and narrative. Nothing "
            "here softens the sanctuary demand — it adds leverage, not concessions.")
    sc.group()
    return sc


def s62_risk(sc):
    slide_sc, top = slide_x("HOW THIS PLAN DIES — AND THE FOUR THINGS THAT PREVENT IT",
                            "PART VI · DELIVERY · HONEST RISK REGISTER", 62)
    sc = slide_sc
    rows = [("POLITICAL", "The emergency is extended again because no party will own the exit", "High", "High",
             "Publish the exit benchmarks; make the Apex Committee own them", C["maroon"]),
            ("FISCAL", "The federal package is released against inputs, not district milestones", "High", "Medium",
             "The tied 3% and the published index", C["gold"]),
            ("INSTITUTIONAL", "A new coordination body is created and the plan becomes its secretariat", "Medium", "High",
             "The dissolution test in the NIFTAC terms of reference", C["navy"]),
            ("SECURITY", "A mass-casualty attack in Peshawar resets the plan to kinetic-only", "Medium", "High",
             "Pre-agreed re-tasking; the civil lead survives the response", C["maroon_mid"]),
            ("CONSTITUTIONAL", "A province is granted early to relieve political pressure", "Medium", "Medium",
             "The gate, scored and published", C["green"]),
            ("DELIVERY", "The district delivery units are staffed by officers who never leave the capital", "High",
             "Medium", "Posting linked to the district scorecard and to promotion", C["slate"])]
    sc.rect(26, 100, 908, 22, fill=C["green"], lw=0, radius=2, anim=1)
    for h, x, w in [("RISK", 38, 100), ("DESCRIPTION", 146, 400), ("LIKELIHOOD", 556, 70), ("IMPACT", 632, 60),
                    ("CONTROL", 700, 226)]:
        sc.text(x, 100, w, 22, h, size=6.4, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=1)
    for j, (cat, desc, lik, imp, ctl, colour) in enumerate(rows):
        y = 126 + j * 44
        sc.rect(26, y, 908, 40, fill=C["white"] if j % 2 == 0 else C["grey_pale"], line=C["grey_line"], lw=0.5,
                anim=1)
        sc.rect(26, y, 3, 40, fill=colour, lw=0, anim=1)
        sc.text(38, y, 100, 40, cat, size=6.8, bold=True, color=colour, anchor="m", font=FONT_DATA, anim=1)
        sc.text(146, y, 400, 40, desc, size=7.0, anchor="m", anim=1, lh=0.98, space_after=0)
        sc.text(556, y, 70, 40, lik, size=6.8, bold=True, anchor="m",
                color=C["maroon"] if lik == "High" else C["gold"], anim=1)
        sc.text(632, y, 60, 40, imp, size=6.8, bold=True, anchor="m",
                color=C["maroon"] if imp == "High" else C["gold"], anim=1)
        sc.text(700, y, 226, 40, ctl, size=6.8, anchor="m", anim=1, lh=0.97, space_after=0)
    kit.callout(sc, 26, 398, 908, 54,
                "The plan is not fragile because the analysis is weak. It is fragile because every actor who must "
                "change behaviour is rewarded by the current arrangement. The controls above are the only things that "
                "change the incentives.", size=8.4, anim=2)
    kit.footnote(sc, "Risk register is the author's; likelihood and impact are qualitative judgements to be re-scored by the Apex Committee quarterly.", y=466)
    sc.note("Risk slide, honestly written. Naming the risk that the plan becomes a secretariat is what buys credibility "
            "with a military audience.")
    sc.group()
    return sc


def s63_100days(sc):
    slide_sc, top = slide_x("THE FIRST 100 DAYS — WHAT CAN BE DONE WITHOUT A SINGLE AMENDMENT",
                            "PART VI · DELIVERY · IMMEDIATE ACTION", 63)
    sc = slide_sc
    phases = [("DAYS 1–30", C["maroon"], ["Notify NIFTAC under CDF HQ with the four sub-boards",
                                          "Appoint twelve district exit benchmark owners",
                                          "Publish the baseline Stability Index for all 34 districts",
                                          "Release the untouched Rs 150 Bn against named milestones"]),
              ("DAYS 31–60", C["gold"], ["Stand up district delivery units in the six campaign regions",
                                         "Award CRBC phase 1 with a monthly public return",
                                         "Designate nine transitional courts; publish the case transfer plan",
                                         "Launch the explosives serial register"]),
              ("DAYS 61–100", C["green"], ["First quarterly scorecard published, district by district",
                                           "First 2,000 CTD vacancies advertised and filled",
                                           "Mineral lease round opened with the 50:50 rule",
                                           "First information ledger published, including our own losses"])]
    for i, (head, colour, items) in enumerate(phases):
        x = 26 + i * 306
        sc.rect(x, 100, 294, 30, fill=colour, lw=0, radius=3, anim=1)
        sc.text(x + 10, 100, 274, 30, head, size=8.6, bold=True, color=C["white"], font=FONT_DATA, anchor="m", anim=1)
        for j, item in enumerate(items):
            y = 138 + j * 56
            sc.rect(x, y, 294, 50, fill=C["white"], line=C["grey_line"], lw=0.7, radius=3, anim=2 + i)
            sc.text(x + 10, y + 4, 16, 12, f"{j + 1}", size=7.0, bold=True, color=colour, font=FONT_DATA,
                    anim=2 + i)
            sc.text(x + 26, y + 4, 258, 42, item, size=7.4, anim=2 + i, lh=0.99, space_after=0)
    sc.rect(26, 370, 448, 92, fill=C["green_deep"], lw=0, radius=3, anim=4)
    sc.text(38, 376, 424, 14, "NONE OF THIS NEEDS", size=7.6, bold=True, color=C["gold"], font=FONT_DATA, anim=4)
    sc.text(38, 394, 424, 62,
            "An amendment · a new province · a new law · a federal budget revision · a coalition agreement. Every "
            "item on this page runs on existing authority and existing money — which is why it can start before any "
            "of the harder questions are settled.", size=7.8, color=C["white"], anim=4, lh=1.04, space_after=0)
    sc.rect(490, 370, 444, 92, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=5)
    sc.text(502, 376, 420, 14, "AND ALL OF IT NEEDS", size=7.6, bold=True, color=C["maroon"], font=FONT_DATA, anim=5)
    sc.text(502, 394, 420, 62,
            "One signature: the Chief Minister's and the Corps Commander's, on the same page, naming the same civil "
            "leads. That is the whole precondition. Nothing else in this deck is blocked on a document that has not "
            "already been drafted somewhere in the province.", size=7.8, anim=5, lh=1.04, space_after=0)
    kit.callout(sc, 26, 474, 908, 26,
                "The plan starts with a signature and a published number, not with a strategy review.", size=8.6, anim=6)
    sc.note("The 100-day page is the closing argument to a military audience: it shows the plan can begin on Monday "
            "with authority that already exists.")
    sc.group()
    return sc


def s64_2032(sc):
    slide_sc, top = slide_x("KP IN 2032 — WHAT THE PLAN LOOKS LIKE WHEN IT HAS WORKED",
                            "PART VI · DELIVERY · THE END STATE", 64)
    sc = slide_sc
    outs = [("34 / 34", "DISTRICTS", "above 60 on the index — civil administration in the lead", C["green"]),
            ("0", "UNDER EMERGENCY", "the April 2027 notification is not renewed anywhere", C["maroon"]),
            ("6", "CORRIDORS", "each under one authority, each with a named civil lead", C["navy"]),
            ("1.2 Mn", "MORE JOBS", "against a population of 54.2 million, with 25,000 acres newly irrigated", C["gold"]),
            ("12%", "CONVICTION RATE", "a forensic laboratory, and cases decided in months not years", C["slate"]),
            ("12%", "OWN REVENUE", "share of the budget, with minerals paying the districts that host them", C["green_mid"]),
            ("100,000", "TITLES ISSUED", "and credit flowing against them at market rates", C["maroon_mid"]),
            ("SIX", "REGIONS OR PROVINCES", "decided by the gate, not by a deadline", C["green_deep"])]
    for i, (v, lab, body, colour) in enumerate(outs):
        r, c = divmod(i, 2)
        x = 26 + c * 456
        y = 100 + r * 82
        sc.rect(x, y, 444, 72, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=1 + r)
        sc.rect(x, y, 4, 72, fill=colour, lw=0, anim=1 + r)
        sc.text(x + 14, y + 4, 130, 30, v, size=17.0, bold=True, color=colour, font=FONT_HEAD, anim=1 + r)
        sc.text(x + 14, y + 36, 130, 12, lab, size=6.0, bold=True, color=C["grey"], font=FONT_DATA, anim=1 + r)
        sc.text(x + 150, y + 6, 284, 60, body, size=8.0, anim=1 + r, lh=1.02, space_after=0, anchor="m")
    sc.rect(26, 434, 908, 44, fill=C["green_deep"], lw=0, radius=3, anim=4)
    sc.text(38, 434, 884, 44,
            "And the thing that cannot be counted: a district officer in Upper Chitral who can reach his capital in a "
            "day, a court in Bannu that convicts, and a family in Tank that does not have to choose between the state "
            "and the canal.", size=8.4, color=C["white"], anchor="m", anim=4, lh=1.06, space_after=0)
    kit.footnote(sc, "Targets are the plan's own, derived from Part I baselines and Part VI instruments; none requires an "
                     "assumption of above-trend growth.", y=490)
    sc.note("The end state, in numbers a cabinet can audit and one sentence a soldier will remember.")
    sc.group()
    return sc


def build(add):
    add(s50_divider)   # 50
    add(s51_index)     # 51
    add(s52_exit)      # 52
    add(s53_money)     # 53
    add(s54_justice)   # 54
    add(s55_police)    # 55
    add(s56_land)      # 56
    add(s57_economy)   # 57
    add(s58_cve)       # 58
    add(s59_narrative)  # 59
    add(s60_force)     # 60
    add(s61_afghan)    # 61
    add(s62_risk)      # 62
    add(s63_100days)   # 63
    add(s64_2032)      # 64
