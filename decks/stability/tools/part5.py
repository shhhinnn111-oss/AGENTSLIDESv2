"""Part V — six regional campaigns, each linked back to the master plan."""
from __future__ import annotations

import kit
import kpgeo
from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD, poly_badge
from scaffold import back_pill, section_divider, slide as slide_x

SEC = "PART V · SIX REGIONAL CAMPAIGNS"


def _campaign(sc, num, name, sub, districts, pop, lit, tier, headline, left_rows, right_rows,
              map_box, map_fill, foot, note, anim0=1, scorecard=None, risk=None):
    """Standard campaign page: map + profile + four strands + judgement."""
    kit.kp_map(sc, map_box, map_fill, labels=False, province_lines=False, district_lines=True, anim=anim0)
    # profile strip
    for i, (v, l) in enumerate([(pop, "population"), (lit, "literacy"), (tier, "threat tier")]):
        x = map_box[0] + i * (map_box[2] / 3)
        sc.rect(x, map_box[1] + map_box[3] + 6, map_box[2] / 3 - 4, 30, fill=C["white"], line=C["grey_line"],
                lw=0.6, anim=anim0)
        sc.text(x + 2, map_box[1] + map_box[3] + 8, map_box[2] / 3 - 8, 14, v, size=9.4, bold=True,
                color=C["green_deep"], align="c", font=FONT_DATA, anim=anim0)
        sc.text(x + 2, map_box[1] + map_box[3] + 23, map_box[2] / 3 - 8, 10, l, size=5.8, color=C["grey"],
                align="c", anim=anim0)
    sc.rect(26, 104, 900, 0.6, fill=C["grey_line"], lw=0)
    # left: the judgement
    sc.text(250, 100, 320, 14, "WHAT THIS CAMPAIGN IS FOR", size=7.2, bold=True, color=C["green"],
            font=FONT_DATA, anim=anim0)
    sc.text(250, 116, 320, 90, headline, size=9.0, anim=anim0, lh=1.06, space_after=0)
    for i, (h, b) in enumerate(left_rows):
        y = 214 + i * 58
        sc.rect(250, y, 320, 52, fill=C["white"], line=C["grey_line"], lw=0.7, radius=3, anim=anim0 + 1)
        sc.text(260, y + 4, 300, 12, h, size=7.0, bold=True, color=C["maroon"], font=FONT_DATA, anim=anim0 + 1)
        sc.text(260, y + 18, 300, 32, b, size=7.4, anim=anim0 + 1, lh=0.98, space_after=0)
    # right: four strands with owners
    sc.rect(586, 100, 348, 22, fill=C["green_deep"], lw=0, radius=2, anim=anim0 + 2)
    sc.text(596, 100, 200, 22, "STRANDS IN THIS CAMPAIGN", size=6.8, bold=True, color=C["white"],
            font=FONT_DATA, anchor="m", anim=anim0 + 2)
    sc.text(806, 100, 120, 22, "OWNER · 24 MONTHS", size=5.8, color="CBDCC8", anchor="m", align="r",
            font=FONT_DATA, anim=anim0 + 2)
    for i, (h, b, owner) in enumerate(right_rows):
        y = 126 + i * 62
        sc.rect(586, y, 348, 56, fill=C["white"], line=C["grey_line"], lw=0.7, radius=3, anim=anim0 + 2)
        sc.rect(586, y, 3, 56, fill=C["gold"] if i == 0 else C["green"], lw=0, anim=anim0 + 2)
        sc.text(596, y + 4, 330, 12, h, size=7.0, bold=True, color=C["green_deep"], font=FONT_DATA, anim=anim0 + 2)
        sc.text(596, y + 18, 240, 34, b, size=7.0, anim=anim0 + 2, lh=0.97, space_after=0)
        sc.text(836, y + 18, 92, 34, owner, size=6.0, color=C["grey"], align="r", anim=anim0 + 2, lh=0.98,
                space_after=0)
    if scorecard:
        sc.rect(586, 386, 348, 84, fill=C["cream"], line=C["gold"], lw=0.8, radius=3, anim=anim0 + 3)
        sc.text(596, 390, 328, 12, "THE QUARTERLY SCORECARD — THREE NUMBERS THAT DECIDE CONTINUATION", size=6.4,
                bold=True, color=C["maroon"], font=FONT_DATA, anim=anim0 + 3)
        for i, (v, l) in enumerate(scorecard):
            x = 596 + i * 112
            sc.text(x, 406, 106, 22, v, size=12.4, bold=True, color=C["maroon"], font=FONT_HEAD, anim=anim0 + 3)
            sc.text(x, 428, 106, 38, l, size=6.2, color=C["grey"], anim=anim0 + 3, lh=0.98, space_after=0)
    if risk:
        sc.rect(250, 390, 320, 80, fill=C["maroon_pale"], line=C["maroon_mid"], lw=0.8, radius=3, anim=anim0 + 3)
        sc.text(260, 394, 300, 12, "WHAT WOULD MAKE THIS CAMPAIGN FAIL", size=6.6, bold=True, color=C["maroon"],
                font=FONT_DATA, anim=anim0 + 3)
        sc.text(260, 410, 300, 56, risk, size=7.2, anim=anim0 + 3, lh=1.0, space_after=0)
    kit.footnote(sc, foot, y=496, w=908)
    sc.note(note)
    sc.group()
    return sc


def s41_divider(sc):
    section_divider(sc, "PART V", "SIX REGIONAL CAMPAIGNS",
                    "One province, six problems — so six campaigns, each with its own objective, its own civil lead and "
                    "its own first 24 months. The regional campaign is the unit of execution; the province is only the "
                    "unit of budget.",
                    [("Chitral", "Distance, not militancy"),
                     ("Malakand", "The largest mineral base, the oldest grievance"),
                     ("Hazara", "Stable, and the test of the constitutional route"),
                     ("Central · Bannu · D.I. Khan", "Three campaigns on one corridor system")])
    sc.page = 41
    poly_badge(sc, 892, 8, 52, 50, "41", fill=C["gold"])
    sc.note("Optical break. Say: from here on, every slide is a campaign with a civil lead, not a sector with a budget.")
    sc.group()
    return sc


def s42_anatomy(sc):
    slide_sc, top = slide_x("THE ANATOMY OF A REGIONAL CAMPAIGN", "PART V · THE TEMPLATE USED ON THE NEXT SIX PAGES", 42)
    sc = slide_sc
    sc.rect(26, 100, 908, 34, fill=C["green_deep"], lw=0, radius=3, anim=1)
    sc.text(38, 100, 884, 34, "ONE OBJECTIVE · ONE CIVIL LEAD · FOUR STRANDS · ONE DISTRICTS-LEVEL SCORECARD",
            size=9.0, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=1)
    parts = [("OBJECTIVE", "A single sentence in civil terms, with a date. Not a mission statement — a destination.",
              C["green"]),
             ("CIVIL LEAD", "A named officer of the provincial service, with budget authority, answering to the Apex "
                            "Committee.", C["navy"]),
             ("FOUR STRANDS", "Drawn from the six lines of effort — never all six, because a campaign that does "
                              "everything does nothing.", C["gold"]),
             ("SCORECARD", "Six to eight district indicators, published quarterly, with a red line for re-tasking.",
              C["maroon"]),
             ("EXIT", "The condition under which the campaign closes and the district returns to ordinary "
                      "administration.", C["slate"])]
    for i, (h, b, colour) in enumerate(parts):
        x = 26 + i * 184
        sc.rect(x, 148, 172, 108, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=2)
        sc.rect(x, 148, 172, 26, fill=colour, lw=0, radius=3, anim=2)
        sc.text(x + 8, 148, 156, 26, h, size=7.2, bold=True, color=C["white"], font=FONT_DATA, anchor="m", anim=2)
        sc.text(x + 8, 182, 156, 66, b, size=7.2, anim=2, lh=1.02, space_after=0)
    # sequencing rule
    sc.rect(26, 268, 448, 100, fill=C["cream"], line=C["gold"], lw=0.9, radius=3, anim=3)
    sc.text(38, 274, 424, 14, "WHY FOUR STRANDS AND NOT SIX", size=7.8, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=3)
    sc.text(38, 292, 424, 68,
            "Each campaign carries only the strands that move its own binding constraint. Chitral's constraint is "
            "distance, so it carries consolidation, growth and governance; D.I. Khan's is water and authority, so it "
            "carries security, water, justice and revenue.", size=8.0, anim=3, lh=1.04, space_after=0)
    sc.rect(490, 268, 444, 100, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=3)
    sc.text(502, 274, 420, 14, "WHAT EVERY CAMPAIGN OWES THE MASTER SLIDE", size=7.8, bold=True, color=C["green"],
            font=FONT_DATA, anim=3)
    sc.text(502, 292, 420, 68,
            "Three numbers a quarter: districts moved up a tier, days from clearance to civil presence, and rupees "
            "spent against rupees released. The third is the one that exposes the system.", size=8.0, anim=3,
            lh=1.04, space_after=0)
    # the six at a glance
    sc.text(26, 380, 400, 12, "THE SIX CAMPAIGNS AT A GLANCE", size=7.6, bold=True, color=C["green"],
            font=FONT_DATA, anim=4)
    labels = ["CHITRAL", "MALAKAND", "HAZARA", "CENTRAL", "BANNU+K", "D.I. KHAN"]
    for i, lab in enumerate(labels):
        x = 26 + i * 152
        colour = kpgeo.PROVINCE_COLOURS[kpgeo.PROVINCES[i][0]].lstrip("#")
        sc.rect(x, 396, 142, 26, fill=colour, lw=0, radius=2, anim=4)
        sc.text(x, 396, 142, 26, lab, size=7.0, bold=True, color=C["white"], align="c", anchor="m",
                font=FONT_DATA, anim=4)
    sc.text(26, 428, 908, 30,
            "The regional boundary used here is the six-province design from Part III — the only map in the deck that "
            "gives every district a capital within reach and keeps every corridor in one pair of hands. It is used for "
            "planning now and for constitution later.", size=7.8, italic=True, color=C["grey"], anim=5, lh=1.02,
            space_after=0)
    sc.note("Set the template once. The next six pages all use it, so the audience learns to read them in ten seconds.")
    sc.group()
    return sc


def s43_chitral(sc):
    slide_sc, top = slide_x("CAMPAIGN 1 · CHITRAL — CONNECTIVITY, NOT CLEARANCE",
                            "PART V · SIX REGIONAL CAMPAIGNS · CHITRAL", 43)
    sc = slide_sc
    _campaign(
        sc, 1, "CHITRAL", "0.5 Mn · Khowar belt", ["Chitral"], "0.5 Mn", "69%", "Fragile",
        "One road, one pass and one district capital. Chitral's binding constraint is distance; treating it as a "
        "security problem spends money on the wrong variable.",
        [("THE BINDING CONSTRAINT", "A single all-weather link to Dir, closed by snow and by landslide for weeks. Every "
                                    "supply chain, including the militant one, uses the same road."),
         ("THE FIRST 24 MONTHS", "Lowari tunnel management, Chitral–Mastuj road, two hydel units, one district "
                                 "delivery unit with delegated procurement."),
         ("THE MEASURE", "Days of road closure a year; cost of a 50 kg bag in Buni versus Chitral town; hydel "
                         "megawatts connected.")],
        [("Consolidation", "Civil presence and a district delivery unit", "DC Chitral"),
         ("Growth", "Hydel, tourism and gemstone value chains", "P&D / Mines"),
         ("Governance", "Sub-divisional courts and a land record digitised", "PHC / BoR"),
         ("Security", "Chitral Scouts as the only formation; no new deployment", "Corps / FCNA")],
        (26, 104, 212, 250), kit.fill_one("#9B72AA", highlight={"Chitral"}),
        "Population and literacy per PBS Census 2023 (Chitral U+L combined); road status per NHA; hydel potential per KP "
        "Hydel Development Organisation.",
        "Chitral is the campaign that proves the plan is not a security plan. If the province cannot fix a road, no "
        "boundary change will help it.", anim0=1,
        scorecard=[("≤ 20", "days of road closure\na year, from 90"), ("−30%", "cost of a bag in Buni\nversus Chitral town"),
                   ("2", "hydel units connected\nwithin 24 months")],
        risk="Procurement routed through the provincial capital rather than the district, so the road is rebuilt and the district learns nothing about delivery.")
    return sc


def s44_malakand(sc):
    slide_sc, top = slide_x("CAMPAIGN 2 · MALAKAND — THE LARGEST MINERAL BASE AND THE OLDEST GRIEVANCE",
                            "PART V · SIX REGIONAL CAMPAIGNS · MALAKAND", 44)
    sc = slide_sc
    _campaign(
        sc, 2, "MALAKAND", "9.4 Mn · ex-state", ["Upper Dir", "Lower Dir", "Swat", "Shangla", "Buner", "Malakand PA",
                                                "Bajaur", "Mohmand"], "9.4 Mn", "46%", "Fragile",
        "The richest mineral endowment in the province sits under the districts with the oldest grievance. The "
        "campaign's whole purpose is to convert an endowment into a visible payroll.",
        [("THE BINDING CONSTRAINT", "An extraction regime that pays royalties to the treasury and nothing to the "
                                    "village, plus a Swat tourism economy that is seasonal and unbanked."),
         ("THE FIRST 24 MONTHS", "Two mineral blocks competitively leased with a 50:50 district share; Swat tourism "
                                 "authority with a Galiyat-style regulatory model; Bajaur and Mohmand corridor posts."),
         ("THE MEASURE", "Local hires per lease; household income in Buner and Shangla; tourist nights outside season.")],
        [("Growth", "Mineral leasing with a district revenue share", "Mines / P&D"),
         ("Security", "Kunar axis: Bajaur–Dir posts and one corridor owner", "Corps 11"),
         ("Settlement", "Land records in Swat and Dir; ex-state land titles", "BoR / PHC"),
         ("Narrative", "De-radicalisation and education in the Swat fringe", "Education / CVE")],
        (26, 104, 212, 250), kit.fill_one("#5B8C5A", highlight={"Upper Dir", "Lower Dir", "Swat", "Shangla", "Buner",
                                                               "Malakand PA", "Bajaur", "Mohmand"}),
        "Mineral value per the NSP deck's provincial table (Malakand US$305 Bn of the KP total); lease design per the CI "
        "overhaul; tourism model per the Galiyat Development Authority.",
        "Malakand is where the plan either produces a payroll or is revealed as a security plan with a development "
        "paragraph.", anim0=1,
        scorecard=[("50 : 50", "royalty split,\ndistrict to treasury"), ("2,000", "local hires across\ntwo mineral leases"),
                   ("+40%", "tourist nights\noutside season")],
        risk="A lease awarded to a Karachi consortium with a Sindh-registered payroll, which turns the endowment into "
             "another grievance inside a year.")
    return sc


def s45_hazara(sc):
    slide_sc, top = slide_x("CAMPAIGN 3 · HAZARA — STABLE, AND THE TEST OF THE CONSTITUTIONAL ROUTE",
                            "PART V · SIX REGIONAL CAMPAIGNS · HAZARA", 45)
    sc = slide_sc
    _campaign(
        sc, 3, "HAZARA", "6.2 Mn · Hindko belt", ["Abbottabad", "Haripur", "Mansehra", "Batagram", "Tor Ghar", "Kohistan"],
        "6.2 Mn", "58%", "Stable",
        "Hazara is the province's most governable region and its most vocal constitutional claim. It is the place where "
        "the plan must show that a boundary change is a reward for performance, not a response to pressure.",
        [("THE BINDING CONSTRAINT", "Not insecurity but administrability: five districts of the Hazara division plus "
                                    "Kohistan's four, with the KKH and CPEC spine running through all of them."),
         ("THE FIRST 24 MONTHS", "Hazara Development Authority with provincial statutory cover; KKH industrial plots at "
                                 "Hattar II; Kohistan's Upper and Lower districts given full sub-divisional courts."),
         ("THE MEASURE", "Industrial employment; CPEC cargo clearance time; Kohistan's literacy from 23% upward.")],
        [("Growth", "CPEC, KKH and Hattar II industrial estate", "P&D / BOI"),
         ("Governance", "A Hazara secretariat under the Stage-II design", "CS / Hazara"),
         ("Settlement", "Land records and the Batagram–Tor Ghar boundary cases", "BoR"),
         ("Security", "KKH corridor protection, not population control", "Corps / police")],
        (26, 104, 212, 250), kit.fill_one("#7FA88B", highlight={"Abbottabad", "Haripur", "Mansehra", "Batagram",
                                                               "Tor Ghar", "Kohistan"}),
        "Literacy per PBS Census 2023 (Kohistan districts combined at ~23%); CPEC and Hattar II per CPEC Authority and "
        "KP Economic Zones Development Board.",
        "Hazara is the honest test of the constitutional route: if a province is granted here without a gate, every "
        "other claim becomes a bargaining position.", anim0=1,
        scorecard=[("+18,000", "industrial jobs in\nHattar II and KKH"), ("48 hrs", "CPEC cargo\nclearance time"),
                   ("≥ 35%", "Kohistan literacy,\nfrom 23%")],
        risk="Granting Hazara a province early to relieve political pressure, which converts every other region's "
             "grievance into a price.")
    return sc


def s46_central(sc):
    slide_sc, top = slide_x("CAMPAIGN 4 · CENTRAL KP — THE RIM MUST HOLD", "PART V · SIX REGIONAL CAMPAIGNS · CENTRAL KP", 46)
    sc = slide_sc
    _campaign(
        sc, 4, "CENTRAL KP", "17.6 Mn · Peshawar + Kohat", ["Peshawar", "Charsadda", "Nowshera", "Mardan", "Swabi",
                                                            "Khyber", "Kohat", "Hangu", "Orakzai", "Kurram"],
        "17.6 Mn", "52%", "Fragile",
        "Half the province lives here. The campaign is not about clearing ground — it is about making the provincial "
        "capital capable of commanding a province while its own rim is under pressure.",
        [("THE BINDING CONSTRAINT", "A capital that is simultaneously the seat of government, the target and the "
                                    "logistics hub — served by a police force with a 4% conviction rate."),
         ("THE FIRST 24 MONTHS", "Kohat–Hangu–Orakzai–Kurram working board; Peshawar's ring road policing; the "
                                 "provincial forensic laboratory; 2,000 CTD vacancies filled."),
         ("THE MEASURE", "Conviction rate; cases disposed per judge; days from arrest to charge; incidents inside the "
                         "ring road.")],
        [("Security", "Tirah and Kurram corridors under one authority", "Corps 11 / CTD"),
         ("Settlement", "Judiciary first: 3,057 pending cases in Khyber", "PHC / Home"),
         ("Governance", "Peshawar as a metropolitan authority, not a district", "LG / CS"),
         ("Growth", "Industrial estates and the dry port at Torkham road", "P&D / Customs")],
        (26, 104, 212, 250), kit.fill_one("#D9A441", highlight={"Peshawar", "Charsadda", "Nowshera", "Mardan", "Swabi",
                                                               "Khyber", "Kohat", "Hangu", "Orakzai", "Kurram"}),
        "Pending-case data per the Peshawar High Court registrar as cited in the NSP deck; CTD vacancies per KP Police; "
        "conviction rate per prosecution service data.",
        "Central KP is the campaign that decides whether 'civil lead' is a real doctrine or a caption. Everything the "
        "plan promises is delivered or lost in these ten districts.", anim0=1,
        scorecard=[("12%", "conviction rate,\nfrom 4%"), ("6 months", "arrest to charge,\nfrom 22"),
                   ("2,000", "CTD vacancies\nfilled")],
        risk="Peshawar absorbed by protocol duty, so the one force that could carry civil lead in the capital is "
             "standing outside a governor's house.")
    return sc


def s47_bannu(sc):
    slide_sc, top = slide_x("CAMPAIGN 5 · BANNU + KARAK — THE TUMOUR BELT, WITH GOLD, GAS AND CORRIDORS",
                            "PART V · SIX REGIONAL CAMPAIGNS · BANNU + KARAK", 47)
    sc = slide_sc
    _campaign(
        sc, 5, "BANNU + KARAK", "4.3 Mn · Wazir belt", ["Bannu", "Lakki Marwat", "Karak", "North Waziristan"],
        "4.3 Mn", "47%", "Hostile",
        "The densest concentration of Tier 1 districts in the province, sitting on gold, gas and two border corridors. "
        "This is the campaign with the shortest fuse and the largest prize.",
        [("THE BINDING CONSTRAINT", "Violence that is financed locally and supplied from across the border, in "
                                    "districts where the state's presence is a checkpoint on a road."),
         ("THE FIRST 24 MONTHS", "NWD–Bannu corridor under a single formation and a single DC; gold and gas revenue "
                                 "sharing; Bannu's ring of posts replaced by mobile policing; Karak's oil belt guarded "
                                 "by a dedicated police unit, not the army."),
         ("THE MEASURE", "Extortion incidents; IED attacks on the Bannu–Miranshah road; days from clearance to a "
                         "civil officer in post.")],
        [("Security", "NWD–Bannu corridor: one owner, one plan", "Corps 11 / CTD"),
         ("Growth", "Gold, gas and a district revenue share", "Mines / OGDCL"),
         ("Consolidation", "Civil presence inside 90 days of clearance", "CS / DCs"),
         ("Settlement", "Transitional justice and land disputes in NWD", "PHC / FATA cell")],
        (26, 104, 212, 250), kit.fill_one("#8FA9C4", highlight={"Bannu", "Lakki Marwat", "Karak", "North Waziristan"}),
        "Poverty and literacy per World Bank 2019–20 and PBS Census 2023; gold and gas per the NSP deck's mineral and "
        "hydrocarbon tables.",
        "If the plan fails here it fails everywhere — this is where both the insurgency and the mineral prize are "
        "concentrated.", anim0=1,
        scorecard=[("50%", "reduction in IEDs\non the Bannu road"), ("90 days", "clearance to civil\nofficer in post"),
                   ("Rs 6 Bn", "district share of\ngold and gas")],
        risk="A clearance operation with no civil successor named, which is precisely the 2014–16 cycle repeated under a "
             "new emergency notification.")
    return sc


def s48_dik(sc):
    slide_sc, top = slide_x("CAMPAIGN 6 · D.I. KHAN — THE WATER THAT WAS APPROVED THREE TIMES",
                            "PART V · SIX REGIONAL CAMPAIGNS · D.I. KHAN", 48)
    sc = slide_sc
    _campaign(
        sc, 6, "D.I. KHAN", "3.2 Mn · Saraiki–Pashto", ["Dera Ismail Khan", "Tank", "South Waziristan"],
        "3.2 Mn", "42%", "Hostile",
        "The hardest phase: a southern belt where a canal approved in 2016, re-approved in 2020 and cleared in 2022 has "
        "not broken ground, and where the state's credibility is measured in acres irrigated.",
        [("THE BINDING CONSTRAINT", "A delivery mechanism, not a design. CRBC is sanctioned, financed and unbuilt; the "
                                    "Gomal corridor runs through Tank and SWD with no civil presence behind it."),
         ("THE FIRST 24 MONTHS", "CRBC phase 1 awarded with a published monthly progress return; Gomal corridor posts "
                                 "with a civil officer at each; SWD's two districts given one development authority."),
         ("THE MEASURE", "Acres irrigated against the 286,140 target; canal kilometres dug; jobs in the command area.")],
        [("Growth", "CRBC phase 1 and Rs 38 Bn annual benefit", "Irrigation / P&D"),
         ("Security", "Gomal corridor: SWD–Tank–D.I. Khan", "Corps 11 / FC"),
         ("Governance", "One authority for tank–SWD, not two DCs", "CS / DCs"),
         ("Revenue", "Land value capture on the command area", "BoR / Finance")],
        (26, 104, 212, 250), kit.fill_one("#C57B7B", highlight={"Dera Ismail Khan", "Tank", "South Waziristan"}),
        "CRBC chronology and costs per the NSP deck (CCI 2016, PC-II 2020, ECNEC Rs 189.6 Bn Oct 2022); area and benefit "
        "figures per the Irrigation Department.",
        "D.I. Khan is where the plan proves it can deliver a physical object. One canal, published monthly, does more for "
        "credibility than any communiqué.", anim0=1,
        scorecard=[("25,000", "acres irrigated in\nphase 1"), ("60 km", "canal excavated\nand lined"),
                   ("Rs 38 Bn", "annual benefit\nrealised")],
        risk="A fourth approval. CRBC has been sanctioned three times; another re-design would end the province's belief "
             "that the state can build anything south of Kohat.")
    return sc


def s49_corridors(sc):
    slide_sc, top = slide_x("SIX CAMPAIGNS, ONE CORRIDOR SYSTEM — AND THE ORDER THEY RUN IN",
                            "PART V · SEQUENCING ACROSS REGIONS", 49)
    sc = slide_sc
    kit.kp_map(sc, (26, 104, 300, 330), kit.fill_provinces(),
               corridor=[(n, d, c) for n, d, c in kpgeo.CORRIDORS], labels=False, district_lines=True, anim=1)
    for i, (pid, name, _s) in enumerate(kpgeo.PROVINCES):
        lon, lat = kpgeo.centre(kpgeo.province_geom(pid))
        px, py, _ = kit._to_pt(lon, lat, (26, 104, 300, 330))
        sc.ellipse(px - 8, py - 8, 16, 16, fill=C["green_deep"], line="FFFFFF", lw=1.0, anim=1)
        sc.text(px - 8, py - 8, 16, 16, str(i + 1), size=7.6, bold=True, color=C["white"], align="c", anchor="m",
                font=FONT_DATA, anim=1)
    sc.text(26, 440, 300, 40, "Corridor lines join district centres. Colour: red = threat corridor, blue = economic "
                              "spine.", size=6.8, italic=True, color=C["grey"], anim=1, lh=1.0, space_after=0)
    # sequence table
    rows = [("2026–27", "CENTRAL + BANNU", "Both corridors hot, both corridors with the state's densest presence",
             C["maroon"]),
            ("2027–28", "D.I. KHAN", "Water first: CRBC award creates the credibility the south needs", C["maroon_mid"]),
            ("2028–29", "MALAKAND", "Mineral leasing once the corridor posts hold", C["gold"]),
            ("2029–30", "CHITRAL + HAZARA", "Connectivity and CPEC once the south is stable", C["green_mid"])]
    sc.rect(346, 104, 588, 26, fill=C["green"], lw=0, radius=2, anim=2)
    for h, x, w in [("WINDOW", 356, 78), ("CAMPAIGN", 440, 150), ("WHY NOW", 596, 330)]:
        sc.text(x, 104, w, 26, h, size=6.6, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=2)
    for j, (win, camp, why, colour) in enumerate(rows):
        y = 134 + j * 52
        sc.rect(346, y, 588, 46, fill=C["white"] if j % 2 == 0 else C["grey_pale"], line=C["grey_line"], lw=0.5,
                anim=2)
        sc.rect(346, y, 4, 46, fill=colour, lw=0, anim=2)
        sc.text(356, y, 78, 46, win, size=7.4, bold=True, color=colour, anchor="m", font=FONT_DATA, anim=2)
        sc.text(440, y, 150, 46, camp, size=7.4, bold=True, color=C["green_deep"], anchor="m", anim=2)
        sc.text(596, y, 330, 46, why, size=7.2, anchor="m", anim=2, lh=0.98, space_after=0)
    sc.rect(346, 348, 588, 96, fill=C["green_deep"], lw=0, radius=4, anim=3)
    sc.text(358, 354, 564, 14, "THE SEQUENCING RULE", size=7.8, bold=True, color=C["gold"], font=FONT_DATA, anim=3)
    sc.text(358, 372, 564, 66,
            "Sequence by fuse, not by symmetry. The two campaigns with the shortest fuse and the densest state presence "
            "run first because they can show a result inside a year; the two easiest campaigns run last because they "
            "can wait.", size=8.2, color=C["white"], anim=3, lh=1.04, space_after=0)
    kit.callout(sc, 26, 456, 300, 40, "All six campaigns run continuously at some level — the sequence is about where "
                                      "the first money and the first attention go.", size=7.4, anim=4)
    kit.footnote(sc, "Corridor definitions per the Three-Lens paper; sequencing is this plan's own judgement, to be "
                     "ratified by the Apex Committee.", y=506, w=908)
    sc.note("The sequencing argument: run the campaigns with the shortest fuse and strongest state presence first, "
            "because they can show a result within the emergency's time limit.")
    sc.group()
    return sc


def build(add):
    add(s41_divider)     # 41
    add(s42_anatomy)     # 42
    add(s43_chitral)     # 43
    add(s44_malakand)    # 44
    add(s45_hazara)      # 45
    add(s46_central)     # 46
    add(s47_bannu)       # 47
    add(s48_dik)         # 48
    add(s49_corridors)   # 49
