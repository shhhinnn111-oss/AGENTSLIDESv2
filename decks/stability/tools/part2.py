"""Part II — why it persists. Diagnosis of the tumour, then the options framing."""
from __future__ import annotations

import kit
import kpgeo
from part1 import SEC as _SEC1
from scene import C, FONT_BODY, FONT_DATA, FONT_HEAD
from scaffold import back_pill, section_divider, slide as slide_x

SEC = "PART II · WHY IT PERSISTS — THE TUMOUR, NOT THE FEVER"


def s13_divider(sc):
    section_divider(sc, "PART II", "WHY IT PERSISTS",
                    "If diagnosis and prescription are mixed, neither is credible. This part contains no "
                    "recommendation: it takes the tumour apart and leaves it on the table.",
                    [("The consolidation void", "Clearance without civil presence"),
                     ("Threat and illicit spectrum", "What has changed in eighteen months"),
                     ("Institutional and fiscal deficits", "The instrument is thin"),
                     ("The scale of the choice", "KP 2035 on current trends")])
    sc.page = 13
    from scene import poly_badge
    poly_badge(sc, 892, 8, 52, 50, "13", fill=C["gold"])
    sc.note("Optical break. Say plainly: no recommendation has been made yet, and none will be made until Part IV.")
    sc.group()
    return sc


def s14_four_pathologies(sc):
    slide_sc, top = slide_x("FOUR PATHOLOGIES, ONE TUMOUR: THE VOID BETWEEN CLEARANCE AND CIVIL PRESENCE",
                            SEC, 14, title_w=820)
    sc = slide_sc
    paths = [
        ("1", "THE VOID", "Kinetic clearance, then an administrative vacuum, then militant resurgence. Past campaigns "
                          "did not fail; they were not followed through.", C["maroon"]),
        ("2", "POLICY FOLLOWS THE COMMAND", "Strategy resets with every change of government or command. The emergency "
                                            "district is treated as a normal district on the same line of effort.", C["navy"]),
        ("3", "NO POLITICAL OWNERSHIP", "Articles 232 and 234 have been invoked without an all-party settlement. "
                                        "Governor's rule weakened CT precisely when the province lacked ownership of the measures.", C["slate"]),
        ("4", "MONEY OUTSIDE THE STATE", "Extortion, narcotics, hawala and unvetted supply chains fund the threat. "
                                         "Enforcement lags the flow by a quarter, not a week.", C["green"]),
    ]
    for i, (n, head, body, colour) in enumerate(paths):
        x = 26 + i * 230
        sc.rect(x, 104, 218, 176, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, shadow=True, anim=1 + i // 2)
        sc.rect(x, 104, 218, 34, fill=colour, lw=0, radius=4, anim=1 + i // 2)
        sc.text(x + 8, 108, 26, 26, n, size=16, bold=True, color="FFFFFF", font=FONT_HEAD, anim=1 + i // 2)
        sc.text(x + 34, 110, 178, 24, head, size=7.8, bold=True, color="FFFFFF", font=FONT_DATA,
                anim=1 + i // 2, lh=0.96)
        sc.text(x + 10, 146, 198, 126, body, size=8.0, anim=1 + i // 2, lh=1.04, space_after=0)
    # the tumour diagram
    sc.text(26, 292, 400, 14, "THE TUMOUR, DRAWN", size=7.8, bold=True, color=C["green"], font=FONT_DATA, anim=4)
    sc.rect(26, 310, 908, 96, fill=C["grey_pale"], line=C["grey_line"], lw=0.7, radius=4, anim=4)
    steps = [("CLEARANCE", "3–6 months", C["green_mid"]), ("THE VOID", "12–36 months", C["maroon"]),
             ("RECRUITMENT", "local, cheap", C["amber"]), ("RESURGENCE", "and the cycle repeats", C["maroon_mid"])]
    for i, (a, b, colour) in enumerate(steps):
        x = 46 + i * 224
        sc.chevron(x, 330, 200, 54, fill=colour, text=None, tsize=9, anim=4, point=0.18)
        sc.text(x + 18, 336, 168, 16, a, size=8.6, bold=True, color=C["white"], font=FONT_HEAD, anim=4)
        sc.text(x + 18, 352, 168, 24, b, size=7.4, color="F2EDE0", anim=4, lh=0.98, space_after=0)
    sc.line(246, 384, 246, 400, color=C["maroon"], lw=1.2, arrow=True, anim=4)
    kit.callout(sc, 26, 416, 908, 44,
                "Medical analogy: killing the fever (militants) while leaving the tumour (the void) guarantees relapse. "
                "Every operation in the last five years has been a fever treatment.", size=9.4, anim=5)
    kit.footnote(sc, "Pathologies carried from the NSP deck; the void sequence is the analytical claim this deck is built on.", y=470)
    sc.note("The central analytical claim, stated once and used everywhere afterwards. If the audience accepts this slide, "
            "the rest follows.")
    sc.group()
    return sc


def s15_2014(sc):
    slide_sc, top = slide_x("2014 HURT THE MILITANTS AND KEPT THE PROVINCE UNITED; TODAY THE PROVINCE IS DIVIDED",
                            "DIAGNOSIS · WHY 2014 IS NOT THE BASELINE", 15, title_w=830)
    sc = slide_sc
    cols = [("2014", C["green"], [
        ("Kinetic challenge", "Serious: militancy at its peak in the tribal agencies and Malakand."),
        ("National cohesion", "Held. Zarb-e-Azb was a national undertaking with political consensus."),
        ("Policy instrument", "NAP, 20 points, agreed across parties. Revised NAP followed."),
        ("State of the state", "The nation hurt kinetically, yet was united behind the campaign."),
    ]), ("TODAY · 2026", C["maroon"], [
        ("Kinetic challenge", "Lower in volume, more dispersed: infiltration, localisation, drones."),
        ("National cohesion", "Eroded by polarisation, corruption allegations and alienation."),
        ("Policy instrument", "Emergency rule under Articles 232 / 234; no published end state."),
        ("State of the state", "The province is divided; the campaign has no agreed political owner."),
    ])]
    for i, (head, colour, rows) in enumerate(cols):
        x = 26 + i * 456
        sc.rect(x, 104, 444, 40, fill=colour, lw=0, radius=4, anim=1)
        sc.text(x + 12, 104, 420, 40, head, size=13, bold=True, color=C["white"], font=FONT_HEAD,
                anchor="m", anim=1)
        for j, (h, b) in enumerate(rows):
            y = 150 + j * 62
            sc.rect(x, y, 444, 56, fill=C["white"], line=C["grey_line"], lw=0.7, radius=3,
                    anim=1 + j // 2)
            sc.text(x + 10, y + 5, 140, 14, h.upper(), size=7.0, bold=True, color=colour, font=FONT_DATA,
                    anim=1 + j // 2)
            sc.text(x + 10, y + 20, 424, 34, b, size=8.0, anim=1 + j // 2, lh=1.0, space_after=0)
    kit.callout(sc, 26, 406, 908, 52,
                "The comparison that matters is not year on year — it is cohesion on cohesion. Without an end state "
                "in civil terms, no strategy has a range to sail.", size=9.6, anim=4)
    sc.note("Answer the CI's question — 'why 2014?' — head on: 2014 is a kinetic baseline, not a political one. "
            "The variable that has changed is consent, not the enemy.")
    sc.group()
    return sc


def s16_emergency(sc):
    slide_sc, top = slide_x("EMERGENCY POWERS ARE REPEATING WITHOUT CONVERTING INTO NORMAL GOVERNANCE",
                            "DIAGNOSIS · ARTICLES 232 / 234, OCT 2026", 16)
    sc = slide_sc
    nodes = [("11 OCT 2026", "Articles 232 and 234 invoked"), ("16 OCT 2026", "First two months approved"),
             ("8 NOV 2026", "Governor: lack of political ownership\nweakened CT"),
             ("11 APR 2027", "Six-month limit falls due")]
    kit.timeline(sc, 46, 132, 420, nodes, colour=C["maroon_mid"], size=7.0, height=62, anim=1)
    kit.kp_map(sc, (26, 226, 150, 168), kit.fill_one(C["maroon_mid"], highlight=()),
               labels=False, province_lines=False, district_lines=True, anim=2)
    sc.text(188, 236, 288, 152,
            "Twelve districts are under emergency provisions. The measure is legal, time-bound and, on the evidence of "
            "2026, necessary for the short term.\n"
            "The problem is not the invocation. It is that [[h]]no document states what replaces it[[/h]] — no "
            "benchmarks, no district-wise exit, no civil structure waiting to take over.", size=8.2, anim=2, lh=1.06,
            space_after=5)
    sc.rect(496, 104, 438, 132, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=3)
    sc.text(508, 110, 414, 14, "THE PATTERN, FIVE YEARS RUNNING", size=8.4, bold=True, color=C["maroon"],
            font=FONT_DATA, anim=3)
    for i, (a, b) in enumerate([("2018", "Merger. No consolidation plan attached."),
                                ("2021", "Taliban 2.0. Posture changes with command."),
                                ("2022–25", "FAK resurgence. Kinetic response, no civil follow-through."),
                                ("2026", "Emergency. Again a measure, not a plan.")]):
        sc.text(508, 128 + i * 25, 44, 20, a, size=7.6, bold=True, color=C["maroon_mid"], font=FONT_DATA, anim=3)
        sc.text(556, 128 + i * 25, 368, 22, b, size=7.8, anim=3, space_after=0)
    sc.rect(496, 248, 438, 138, fill=C["green_pale"], line=C["green_soft"], lw=0.8, radius=4, anim=4)
    sc.text(508, 254, 414, 14, "THE TEST FOR ANY MEASURE (USED FROM PART IV ON)", size=8.4, bold=True, color=C["green"],
            font=FONT_DATA, anim=4)
    sc.text(508, 272, 414, 104,
            "Does it move a district toward ordinary policing and civil administration — or does it extend the emergency "
            "by default?\n"
            "Every measure in this plan is scored against that question. A measure that cannot answer it is a delay "
            "with a budget line.", size=8.6, anim=4, lh=1.08, space_after=5)
    kit.footnote(sc, "Emergency dates as in the NSP deck and the CI overhaul; district count per the 11 Oct 2026 notification.", y=400)
    sc.note("Be fair to the emergency: it is legal and necessary short-term. The criticism is the absence of an exit "
            "document, not the invocation itself.")
    sc.group()
    return sc


def s17_threat_ecosystem(sc):
    slide_sc, top = slide_x("THE THREAT HAS SHIFTED IN EIGHTEEN MONTHS: INFILTRATION, LOCALISATION, DRONES",
                            SEC, 17, title_w=800)
    sc = slide_sc
    # left: the ecosystem rings
    sc.text(26, 104, 420, 14, "THE THREAT ECOSYSTEM", size=8.0, bold=True, color=C["green"], font=FONT_DATA, anim=1)
    sc.ellipse(56, 124, 330, 250, fill=C["maroon_pale"], line=C["maroon"], lw=1.0, anim=1)
    sc.ellipse(108, 168, 226, 162, fill=C["cream"], line=C["gold"], lw=1.0, anim=1)
    sc.ellipse(160, 212, 122, 74, fill=C["green_deep"], lw=0, anim=1)
    sc.text(160, 212, 122, 74, "THREAT\nECOSYSTEM", size=9.6, bold=True, color=C["white"], align="c",
            anchor="m", font=FONT_HEAD, anim=1, lh=0.98, space_after=0)
    for label, x, y, colour in [("EXTERNAL · IAG / HIAs", 118, 136, C["maroon"]),
                                ("FAK · FAH · sanctuary", 300, 150, C["maroon_mid"]),
                                ("ILLEGAL SPECTRUM", 86, 330, C["maroon_mid"]),
                                ("NON-TRADITIONAL · tech", 296, 330, C["slate"]),
                                ("KINETIC + NON-KINETIC", 168, 292, C["gold"])]:
        sc.text(x, y, 110, 24, label, size=6.8, bold=True, color=colour, align="c", font=FONT_DATA, anim=1,
                lh=0.98, space_after=0)
    # right: what changed
    changes = [
        ("INFILTRATION", "Organised cross-border movement from Afghan sanctuaries, launched in waves by the IAG's "
                         "own calculus.", C["maroon"]),
        ("LOCALISATION", "Local hires, tenant networks and hired quadcopter operators do the fighting inside the "
                         "districts.", C["navy"]),
        ("KAMIKAZE DRONES", "Commercial quadcopters, RCIEDs on convoy routes, clandestine GSM and satellite links.", C["slate"]),
        ("SEAMS", "The 11 / 12 Corps boundary, inter-district and inter-province gaps. Militants live in the void "
                  "between formations.", C["green"]),
    ]
    for i, (head, body, colour) in enumerate(changes):
        y = 104 + i * 62
        sc.rect(414, y, 520, 56, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=2)
        sc.rect(414, y, 4, 56, fill=colour, lw=0, anim=2)
        sc.text(428, y + 5, 190, 14, head, size=8.2, bold=True, color=colour, font=FONT_DATA, anim=2)
        sc.text(428, y + 20, 494, 32, body, size=7.8, anim=2, lh=0.98, space_after=0)
    for i, (v, l) in enumerate([("+195%", "terror incidents, Mar 2024 → Sep 2026"),
                                ("0 → 170", "drone attacks on police and forces, 2024 → 2026"),
                                ("80+", "intelligence detachments in the 11 Corps AOR")]):
        x = 414 + i * 176
        sc.rect(x, 356, 164, 60, fill=C["cream"], line=C["gold"], lw=0.8, radius=3, anim=4)
        sc.text(x + 6, 360, 152, 26, v, size=15, bold=True, color=C["maroon"], align="c", anchor="m",
                font=FONT_HEAD, anim=4)
        sc.text(x + 8, 384, 148, 28, l, size=6.6, color=C["grey"], align="c", anim=4, lh=0.98, space_after=0)
    kit.callout(sc, 26, 392, 370, 52,
                "The threat is no longer a border fight. It is a networked, financed, localising insurgency that "
                "recruits where the state is absent.", size=8.4, anim=5)
    kit.footnote(sc, "KP police and IB reports to the federal cabinet, Nov 2026, as cited in the NSP deck.", y=452, w=908)
    sc.note("What has changed in the last eighteen months — the CI asked for effects, not incidents. Drones and "
            "localisation are the two that change the force design.")
    sc.group()
    return sc


def s18_afghan_dimension(sc):
    slide_sc, top = slide_x("AFGHAN SANCTUARIES LAUNCH THE INFILTRATION; COERCION ALONE HAS NEVER CHANGED KABUL",
                            "AFGHANISTAN, BORDER AND REGIONAL DIMENSIONS", 18, title_w=830)
    sc = slide_sc
    tiles = [("~6,000", "FAK strength in Afghan space", C["maroon"]),
             ("2,640 km", "Pak–Afghan border", C["navy"]),
             ("715,400", "Afghans returned in 2026", C["green"]),
             ("733,734", "PoR holders still here", C["slate"])]
    for i, (v, l, colour) in enumerate(tiles):
        r, c = divmod(i, 2)
        kit.stat(sc, 26 + c * 156, 104 + r * 62, 148, 56, v, l, accent=colour, value_size=12.4,
                 value_color=colour, anim=1)
    sc.text(26, 234, 300, 14, "THE COERCION RECORD", size=7.6, bold=True, color=C["maroon"], font=FONT_DATA, anim=2)
    for i, (yr, who) in enumerate([("1842", "BRITISH"), ("1989", "SOVIETS"), ("2021", "AMERICANS")]):
        x = 26 + i * 102
        sc.rect(x, 250, 94, 46, fill=C["white"], line=C["maroon_mid"], lw=0.9, radius=3, anim=2)
        sc.text(x + 5, 252, 84, 18, yr, size=11.5, bold=True, color=C["maroon"], font=FONT_HEAD, anim=2)
        sc.text(x + 5, 270, 84, 12, who, size=6.2, bold=True, color=C["grey"], font=FONT_DATA, anim=2)
        sc.text(x + 5, 282, 84, 12, "→ withdrew", size=6.6, italic=True, anim=2, space_after=0)
    sc.text(26, 302, 316, 60,
            "Hard stance carries weight and must be kept. But people-to-people contact is weak, and our information "
            "operations never separate the Afghan people from the FAK.", size=7.8, anim=2, lh=1.02, space_after=0)
    kit.kp_map(sc, (26, 364, 150, 92), kit.fill_one(C["green_soft"]), labels=False, district_lines=True,
               province_lines=False, anim=5)
    sc.text(186, 366, 156, 92,
            "Every corridor begins on the other side of that line. The border is the [[h]]entry point[[/h]], "
            "not the edge.", size=7.6, anim=5, lh=1.02, space_after=0)
    # right: two domains
    sc.rect(362, 104, 572, 128, fill=C["green_pale"], line=C["green_soft"], lw=0.8, radius=4, anim=3)
    sc.text(374, 110, 548, 14, "TWO DOMAINS ON ONE LINE", size=8.2, bold=True, color=C["green"], font=FONT_DATA, anim=3)
    sc.rect(374, 128, 272, 94, fill=C["white"], line=C["grey_line"], lw=0.7, radius=3, anim=3)
    sc.text(382, 132, 256, 12, "SECURITY DOMAIN", size=7.2, bold=True, color=C["maroon"], font=FONT_DATA, anim=3)
    sc.text(382, 146, 256, 72, "Sanctuary, infiltration, abandoned US/NATO weapons as force multipliers, proxy "
                               "finance through Sarai Shahzada and USDT rails.", size=7.6, anim=3, lh=1.0,
            space_after=0)
    sc.rect(654, 128, 272, 94, fill=C["white"], line=C["grey_line"], lw=0.7, radius=3, anim=3)
    sc.text(662, 132, 256, 12, "HUMAN DOMAIN", size=7.2, bold=True, color=C["green"], font=FONT_DATA, anim=3)
    sc.text(662, 146, 256, 72, "Joint families straddle the line; Kabul does not accept the Durand Line "
                               "politically. Trade is leverage — and it is being spent badly.", size=7.6, anim=3,
            lh=1.0, space_after=0)
    sc.rect(362, 240, 572, 92, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=4)
    sc.text(374, 246, 548, 14, "THE NARRATIVE GAP", size=8.2, bold=True, color=C["maroon"], font=FONT_DATA, anim=4)
    sc.text(374, 264, 548, 62,
            "We tell the story of our own operations, not the story of what the FAK and their hosts cost ordinary Afghans. "
            "That is the one audience we have never addressed — and the only one that can separate the host from the fighter.",
            size=8.2, anim=4, lh=1.04, space_after=0)
    kit.callout(sc, 362, 340, 572, 46,
                "Coercion without contact produces compliance at best, never consent. Cooperative Afghanistan is not a "
                "compliant Afghanistan.", size=8.8, anim=5)
    sc.rect(362, 394, 572, 62, fill=C["cream"], line=C["gold"], lw=0.8, radius=3, anim=5)
    sc.text(374, 400, 548, 50,
            "WHAT THE DIAGNOSIS ADDS UP TO — a sanctuary that raises, trains, finances and hides the force that fights "
            "inside KP, and a political relationship that has no published end state on either side.",
            size=8.2, anim=5, lh=1.02, space_after=0)
    kit.footnote(sc, "UNHCR and IOM data to 3 Oct 2026, as in the NSP deck; coercion record per CI guidance.", y=470)
    sc.note("The CI asked for more attention to the US and regional part, and for cooperative rather than compliant "
            "Afghanistan. This slide is the diagnosis; the prescription comes in Part IV.")
    sc.group()
    return sc


def s19_money(sc):
    slide_sc, top = slide_x("CRIME FUNDS THE MILITANT AND SUPPLIES HIS EXPLOSIVES", "ILLEGAL SPECTRUM · THE MONEY TRAIL", 19)
    sc = slide_sc
    sc.text(26, 104, 300, 14, "THE SELF-FINANCING LOOP", size=7.8, bold=True, color=C["maroon"], font=FONT_DATA, anim=1)
    # circular flow
    cx, cy = 176, 244
    sc.ellipse(cx - 52, cy - 52, 104, 104, fill=C["maroon"], lw=0, anim=1)
    sc.text(cx - 50, cy - 30, 100, 60, "ILLEGAL\nSPECTRUM", size=8.4, bold=True, color=C["white"], align="c",
            anchor="m", font=FONT_HEAD, anim=1, lh=0.96, space_after=0)
    ring = [("EXTORTION", 176, 140, C["maroon_mid"]), ("NARCOTICS", 280, 196, C["maroon_mid"]),
            ("HAWALA", 280, 292, C["navy"]), ("FAKE IDs", 176, 350, C["slate"]),
            ("ILLEGAL WEAPONS", 72, 292, C["slate"]), ("EXPLOSIVES", 72, 196, C["amber"])]
    for label, x, y, colour in ring:
        sc.rect(x - 50, y - 11, 100, 22, fill=C["white"], line=colour, lw=0.9, radius=11, anim=1)
        sc.text(x - 48, y - 11, 96, 22, label, size=6.2, bold=True, color=colour, align="c", anchor="m",
                font=FONT_DATA, anim=1)
    for label, x, y, colour in ring:
        sc.line(cx + (x - cx) * 0.35, cy + (y - cy) * 0.35, cx + (x - cx) * 0.68, cy + (y - cy) * 0.68,
                color=colour, lw=1.0, arrow=False, dash="dash", anim=1)
    # right: stats and the detection lag
    for i, (v, l, colour) in enumerate([("181", "IED attacks in KP, 2025", C["maroon"]),
                                        ("159", "IED attacks, Jan–Sep 2026", C["maroon_mid"]),
                                        ("Rs 0.5 Bn", "estimated extortion flow a month", C["amber"])]):
        kit.stat(sc, 372 + i * 138, 104, 128, 66, v, l, accent=colour, value_size=14, value_color=colour, anim=2)
    blocks = [
        ("DETECTED LATE", "Bulk cash is flagged after the fact; the reporting threshold still dates to 2015. Freezes "
                          "arrive after the attack, not before it.", C["maroon"]),
        ("BANKED BADLY", "Formal digital banking and micro-finance are absent in remote KP, so border communities "
                         "depend on hawala for ordinary business as well as for crime.", C["navy"]),
        ("LEAKED AT THE MINE", "181 + 159 IED attacks sit on a supply chain that begins with mining explosives split "
                               "between the Explosives Act 1884 and the KP Act 2013, with no transit tracking.", C["slate"]),
        ("PROTECTED BY PROCEDURE", "Urban financial hubs stay untouched; the politico-criminal-terror nexus is intact; "
                                   "procedural bottlenecks slow every freeze.", C["green"]),
    ]
    for i, (head, body, colour) in enumerate(blocks):
        y = 182 + i * 58
        sc.rect(372, y, 408, 52, fill=C["white"], line=C["grey_line"], lw=0.8, radius=3, anim=3)
        sc.rect(372, y, 4, 52, fill=colour, lw=0, anim=3)
        sc.text(386, y + 5, 200, 14, head, size=7.8, bold=True, color=colour, font=FONT_DATA, anim=3)
        sc.text(386, y + 20, 382, 32, body, size=7.4, anim=3, lh=0.98, space_after=0)
    kit.callout(sc, 26, 412, 754, 30,
                "Diagnosis in one line: the state can see the money but cannot stop it in time.", size=9.0, anim=5)
    kit.footnote(sc, "Express Tribune (Nov 2026); TNN (Oct 2024); SBP and FMU circulars, as cited in the NSP deck.", y=444)
    sc.note("Crime funds the militant and supplies his explosives — the two are one system, and that is why the "
            "illicit economy is a line of effort, not a police task.")
    sc.group()
    return sc


def s20_institutions(sc):
    slide_sc, top = slide_x("INSTITUTIONS ARE THIN, SILOED AND OVER-STRETCHED", "INSTITUTIONAL DEFICITS · POLICE · COURTS · LEVIES",
                            20)
    sc = slide_sc
    for i, (v, l, colour) in enumerate([("4%", "police conviction rate", C["maroon"]),
                                        ("17,000", "police vacancies (2,000 in CTD)", C["maroon_mid"]),
                                        ("0", "forensic labs in the province", C["slate"]),
                                        ("80+", "intelligence detachments, 11 Corps AOR", C["navy"])]):
        kit.stat(sc, 26 + i * 172, 104, 160, 70, v, l, accent=colour, value_size=17, value_color=colour, anim=1)
    blocks = [
        ("POLICE", ["Elite Force tied to VIP protocol duty", "No forensic capability; conviction rests on confession",
                    "Pay and shuhada disparity with the Army erodes morale", "Levies remain unintegrated eight years after merger"], C["maroon"]),
        ("COURTS", ["3,057 pending cases in Khyber with 8 judges; 1,592 in Bajaur with 7",
                    "KP ADR Act 2020 has no binding rules", "Abolished FATA secretariat left an administrative vacuum",
                    "Remote governance and 20-year tenure turnover"], C["navy"]),
        ("FISCAL", ["Rs 150.8 bn own revenue: 7% of a Rs 2.18 trn budget",
                    "The same project costs 100 under rule of law, 247 under insecurity",
                    "Rs 160 bn KP package with no domain-based disbursement",
                    "Royalties captured by elites, not villages"], C["green"]),
    ]
    for i, (head, items, colour) in enumerate(blocks):
        x = 26 + i * 306
        sc.rect(x, 190, 294, 176, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, shadow=True, anim=2)
        sc.rect(x, 190, 294, 30, fill=colour, lw=0, radius=4, anim=2)
        sc.text(x + 10, 190, 274, 30, head, size=9.4, bold=True, color=C["white"], font=FONT_HEAD, anchor="m", anim=2)
        for j, item in enumerate(items):
            sc.text(x + 10, 228 + j * 34, 274, 32, "—  " + item, size=7.4, anim=2, lh=0.98, space_after=0)
    kit.banner(sc, 26, 378, 908, 40,
               "CAPABILITY IS NOT THE BINDING CONSTRAINT. CONTINUITY IS: EVERY INSTITUTION HERE HAS BEEN REFORMED "
               "ON PAPER AT LEAST ONCE SINCE 2018.", fill=C["green"], size=9.0, anim=3)
    sc.text(26, 426, 908, 34,
            "Read the four numbers together: a police force that cannot convict, courts that cannot hear, a province "
            "that cannot fund itself, and intelligence that cannot fuse. Each is a separate reform in Part IV; together "
            "they are one instrument.", size=8.2, italic=True, color=C["grey"], anim=3, lh=1.0, space_after=0)
    kit.footnote(sc, "KP Police, CTD, PHC registrar and Finance Department data as cited in the NSP deck; project cost ratio per CI overhaul.", y=470)
    sc.note("Four numbers the audience should remember. Then the argument: these are one instrument, not four projects.")
    sc.group()
    return sc


def s21_2035(sc):
    slide_sc, top = slide_x("KP 2035 ON CURRENT TRENDS: BIGGER, NOT BETTER", "THE SCALE OF THE CHOICE · TREND PROJECTION TO 2035", 21)
    sc = slide_sc
    sc.text(26, 100, 430, 14, "IF NOTHING CHANGES — PROJECTION, 2026 → 2035", size=7.8, bold=True, color=C["green"],
            font=FONT_DATA, anim=1)
    kit.line_chart(sc, 56, 130, 380, 190, [("Population", [40.9, 43.8, 54.2])],
                   colours=[C["green"]], labels=["2023", "2026", "2035"], ymax=60, anim=1, lw=2.0, dots=3.0)
    sc.text(26, 324, 420, 26, "Population, million. Adds ~10 million people — Peshawar, Mardan and Swat combined.",
            size=7.6, italic=True, color=C["grey"], anim=1, lh=1.0, space_after=0)
    rows = [("Population 2035", "54.2 M", "from 43.8 M in 2026"),
            ("GRP 2035", "~US$ 81 Bn", "from ~US$ 57 Bn — 12.6% of national GDP"),
            ("GRP per head", "~US$ 1,500", "from ~US$ 1,300; stays ~70% of national"),
            ("Unemployment", "~11%", "1.8 M jobless; 390,000 new entrants a year"),
            ("Centre's share of budget", "~88%", "own revenue 7% today")]
    sc.rect(470, 100, 464, 200, fill=C["white"], line=C["grey_line"], lw=0.8, radius=4, anim=2)
    for i, (a, b, c) in enumerate(rows):
        y = 108 + i * 38
        sc.text(482, y, 128, 16, a, size=7.4, bold=True, color=C["green_deep"], anim=2)
        sc.text(614, y, 82, 16, b, size=8.6, bold=True, color=C["maroon"], font=FONT_DATA, anim=2)
        sc.text(700, y, 226, 30, c, size=6.8, color=C["grey"], anim=2, lh=0.98, space_after=0)
    sc.rect(470, 312, 464, 116, fill=C["green_deep"], lw=0, radius=4, anim=3)
    sc.text(482, 318, 440, 14, "WHY THE TREND LINE IS A STABILITY FACT", size=8.0, bold=True, color=C["gold"],
            font=FONT_DATA, anim=3)
    sc.text(482, 336, 440, 84,
            "An economy that grows in size but not per head, with ~390,000 young entrants a year and no jobs to absorb "
            "them, is a recruitment pipeline with a growth rate. [[h]]The plan has five years to bend this line before "
            "the bulge peaks.[[/h]]", size=8.4, color=C["white"], anim=3, lh=1.06, space_after=0)
    kit.callout(sc, 26, 356, 420, 60,
                "Bigger, not better: the economy grows in size, not per head. Population absorbs about 60% of growth.",
                size=8.6, anim=4)
    kit.footnote(sc, "KP 2035 trend projection, NSP backup slides 174–183; no official provincial GDP series exists, so GRP is estimated.", y=446)
    sc.note("The futures/trend line slide gives the plan its urgency without a single alarming adjective — just "
            "arithmetic about jobs and people.")
    sc.group()
    return sc


def s22_scale(sc):
    slide_sc, top = slide_x("THE SCALE OF THE CHOICE: SIX REGIONS THAT DO NOT SHARE ONE PROBLEM",
                            "CLOSING PART II · WHAT THE DIAGNOSIS NOW REQUIRES", 22)
    sc = slide_sc
    kit.kp_map(sc, (26, 104, 300, 356), kit.fill_provinces(),
               pins=[(p[0], i + 1, None) for i, p in enumerate(kpgeo.PROVINCES)], pin_anim=1, anim=1)
    rows = [("CHITRAL", "0.5 Mn", "69%", "Fragile", "Connectivity, not clearance"),
            ("MALAKAND", "9.4 Mn", "46%", "Fragile", "Largest mineral base; Swat–Dir–Buner fringe"),
            ("HAZARA", "6.2 Mn", "58%", "Stable", "Tourism and minerals on a poverty fringe"),
            ("CENTRAL KP", "17.6 Mn", "52%", "Fragile", "Peshawar and Mardan must hold the rim"),
            ("BANNU + KARAK", "3.9 Mn", "47%", "Hostile", "The tumour belt, with gold, gas and corridors"),
            ("D.I. KHAN", "3.2 Mn", "42%", "Hostile", "The harder phase; a water project that will not deliver")]
    sc.rect(346, 104, 588, 30, fill=C["green"], lw=0, radius=3, anim=2)
    for i, (h, x, w) in enumerate([("REGION", 356, 120), ("POP", 482, 54), ("LIT", 542, 40),
                                   ("TIER", 588, 62), ("WHAT THE DIAGNOSIS SAYS", 656, 270)]):
        sc.text(x, 104, w, 30, h, size=6.8, bold=True, color=C["white"], anchor="m", font=FONT_DATA, anim=2)
    for j, (name, pop, lit, tier, note) in enumerate(rows):
        y = 138 + j * 52
        sc.rect(346, y, 588, 46, fill=C["white"] if j % 2 == 0 else C["grey_pale"], line=C["grey_line"], lw=0.6,
                radius=0, anim=2)
        sc.rect(346, y, 4, 46, fill=kpgeo.PROVINCE_COLOURS[kpgeo.PROVINCES[j][0]], lw=0, anim=2)
        sc.text(356, y, 120, 46, name, size=7.6, bold=True, color=C["green_deep"], anchor="m", anim=2)
        sc.text(482, y, 54, 46, pop, size=7.6, anchor="m", font=FONT_DATA, anim=2)
        sc.text(542, y, 40, 46, lit, size=7.6, anchor="m", font=FONT_DATA, anim=2)
        col = {"Fragile": C["amber"], "Stable": C["green"], "Hostile": C["maroon_mid"]}[tier]
        sc.text(588, y, 62, 46, tier, size=7.2, bold=True, color=col, anchor="m", font=FONT_DATA, anim=2)
        sc.text(656, y, 272, 46, note, size=7.2, anchor="m", anim=2, lh=0.98, space_after=0)
    kit.callout(sc, 346, 456, 588, 40,
                "One province, six problems, one budget. Part III tests what happens if the boundaries are redrawn to fit.",
                size=9.0, anim=3)
    kit.footnote(sc, "Population and literacy: PBS Census 2023 (Chitral U+L combined). Threat tiers: 2024–25 incident data.", y=504)
    sc.note("Close the diagnosis with the scale of the choice: the province cannot be governed as one problem. That is a "
            "diagnostic conclusion, not yet a recommendation.")
    sc.group()
    return sc


def build(add):
    add(s13_divider)         # 13
    add(s14_four_pathologies)  # 14
    add(s15_2014)            # 15
    add(s16_emergency)       # 16
    add(s17_threat_ecosystem)  # 17
    add(s18_afghan_dimension)  # 18
    add(s19_money)           # 19
    add(s20_institutions)    # 20
    add(s21_2035)            # 21
    add(s22_scale)           # 22
