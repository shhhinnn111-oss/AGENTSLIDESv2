"""Deck builder — Ex Tadbeer-e-Nau: Foreign Secretary's brief.

Assembles master slides (13) and the backup body in the original MoFA/Ex-TeN skin.
Internal links: section tabs -> section masters; title band -> section's first backup.

Run: python3 brief/build.py
"""
from __future__ import annotations

import os
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(__file__))
from kit import (Slide, W, H, BAND, BAND_LIGHT, GOLD, WHITE, INK, GREY, NAVY, RED,
                 PALE_BLUE, PALE_RED, PALE_GREEN, RULE, TAKE_FILL)

CREST = "brief/assets/ndu_crest.png"
LOCATOR = "brief/assets/pak_locator.png"

# section -> (label, master page index)
SECTIONS = [
    ("ENV", 1),       # slide 2 perception
    ("MANDATE", 3),   # slide 4 linchpin
    ("DESKS", 4),     # slide 5
    ("GAPS", 7),      # slide 8
    ("COORD", 9),     # slide 10
    ("RECS", 12),     # slide 13
]
TABS = [(label, target) for label, target in SECTIONS]
TOTAL = 13  # master slides; backups are numbered separately


# ---------------------------------------------------------------- slide 1
def s_cover(s: Slide):
    s.rect(0, 0, W, H, fill=BAND)
    s.rect(14, 14, W - 28, H - 28, fill=None, line=GOLD, lw=1.0)
    s.rect(20, 20, W - 40, H - 40, fill=None, line="#2E6B4C", lw=0.5)
    s.image(CREST, 40, 36, 62, 64)
    s.text(W - 260, 56, "13 MASTERS  ·  45 BACKUPS  ·  9:40", size=7.6, bold=True,
           color=GOLD, align="right", w=220)
    s.text(W - 260, 72, "FOR THE PRIME MINISTER AND CABINET", size=7.0,
           color="#9FC3AC", align="right", w=220)
    s.text(112, 56, "NATIONAL DEFENCE UNIVERSITY  ·  EXERCISE TADBEER-E-NAU", size=7.6,
           bold=True, color="#9FC3AC")
    s.text(112, 72, "DECEMBER 2026", size=7.6, color="#9FC3AC")

    s.text(60, 190, "FOREIGN SECRETARY'S BRIEF", size=38, bold=True, color=WHITE)
    s.rule(62, 206, 300, 206, color=GOLD, lw=2.2)
    s.text(62, 234, "Implementation  ·  Coordination  ·  Gaps", size=17, color=GOLD)
    s.text(62, 268, "Twelve decisions for the Prime Minister and the Cabinet", size=11.5, color="#DCE9E0")

    s.text(62, 316, "THE THESIS", size=7.6, bold=True, color=GOLD)
    s.text(62, 336, "Strategic relevance is at a cyclical peak. The binding constraint is conversion —", size=11, color=WHITE)
    s.text(62, 352, "of access into timed, tasked, financeable delivery.", size=11, color=WHITE)

    seq = [("ENVIRONMENT", "3Fs · 3Ps · perception"), ("MANDATE", "FM, PM, the Secretary"),
           ("DESKS", "sixteen vectors"), ("GAPS", "West · Africa · LatAm · fora"),
           ("COORDINATION", "grid and external actors"), ("DECISIONS", "twenty, dated, measured")]
    cw = (W - 120 - 5 * 8) / 6
    cx = 60
    for name, desc in seq:
        s.rect(cx, 404, cw, 40, fill="#0F4A2C", line="#2E6B4C", lw=0.6, radius=4)
        s.text(cx + 6, 419, name, size=7.4, bold=True, color=GOLD, align="center", w=cw - 12)
        s.text(cx + 6, 433, desc, size=6.6, color="#CFE3D6", align="center", w=cw - 12)
        cx += cw + 8

    s.text(60, H - 30, "Ex Tadbeer-e-Nau  ·  Secretary Foreign Affairs  ·  compiled 5 December 2026",
           size=7.2, italic=True, color="#9FC3AC")


# ---------------------------------------------------------------- slide 2
def s_perception(s: Slide):
    y = s.header("PERCEPTION IS AN OPERATIONAL DOMAIN", crest=CREST)
    s.rect(120, y + 6, 720, 26, fill=WHITE, line=RULE, lw=0.8, radius=13, shadow=True)
    s.text(120, y + 23,
           "Strategic weight, market size and military credibility are under-sold — instability, security and the India narrative are over-weighted",
           size=9.0, italic=True, color=INK, align="center", w=720)
    top, PW, BH = y + 44, 296.0, 236.0
    mx = 48 + PW + 16
    mw = W - 96 - 2 * (PW + 16)
    s.panel(48, top, PW, "ASSETS — CONCEDED IN THE CAPITAL",
            ["Connectivity pivot — CPEC 2.0, Gwadar, CAR transit",
             "250 m market; 2.7 m diaspora; US$41.6 bn remittances (FY26)",
             "Credible defence; post-Marka-e-Haq standing; nuclear state",
             "Mediation credential — Islamabad MoU; Gulf and Iran channels",
             "CHINA: US$7.54 bn of MoUs signed 2026 — 30% realised to date",
             "SIFC fast-track + minerals, IT and agri pipeline in build"],
            NAVY, PALE_BLUE, NAVY, body_h=BH)
    s.panel(W - 48 - PW, top, PW, "LIABILITIES — IN USE AGAINST US",
            ["Macro fragility — debt, rollover, programme discipline",
             "Security incidents in KP and Balochistan; investor risk premium",
             "India-driven narrative; IAG sanctuary dispute; FATF exposure",
             "Compliance gap — GSP+ reapplication; rights reporting (27 → 32)",
             "Gulf entrapment — commitments outpacing capacity",
             "Western capitals read delivery, not declarations"],
            RED, PALE_RED, RED, body_h=BH)
    s.rect(mx, top + 25, mw, BH, fill=WHITE, line=RULE, lw=0.7)
    s.image(LOCATOR, mx + (mw - 92) / 2, top + 36, 92, 152)
    s.text(mx + 4, top + 208, "Regional weight:", size=8.4, bold=True, color=BAND, align="center", w=mw - 8)
    s.text(mx + 4, top + 221, "global reach not yet", size=8.4, bold=True, color=BAND, align="center", w=mw - 8)
    s.text(mx + 4, top + 237, "converted.", size=8.4, bold=True, color=RED, align="center", w=mw - 8)
    dy = top + 25 + BH + 12
    s.decision(48, dy, W - 96, 44,
               "Task 20 priority missions on narrative, evidence and compliance — quarterly return, first audit Jun 2027.")
    s.takeaway([("THE CONSTRAINT IS CONVERSION, NOT ACCESS  ·  ", WHITE, True),
                ("PERCEPTION IS A TASKED DELIVERABLE", GOLD, True)])
    s.footer("MoFA perception file · SBP FY26 · EU Reg. (EU) 2026/1395", tabs=TABS)


# ---------------------------------------------------------------- slide 3
def s_doctrine(s: Slide):
    y = s.header("NAVIGATE PERMANENT FLUX: MATCH THE 3Fs WITH THE 3Ps", crest=CREST)
    s.text(48, y + 9, "Diagnosis is structural, not cyclical — three constants, three responses, one standing filter for every policy paper.",
           size=9.4, italic=True, color=INK)

    top = y + 20
    BH, STEP = 68.0, 74.0

    # ---- left: 3Fs
    AX, AW = 48.0, 262.0
    s.head_ribbon(AX, top, AW, 22, "DIAGNOSIS — THE 3Fs", fill="#7A1C1C")
    f3 = [("FRICTION  ·  geopolitical", "US–China rivalry; Russia–West rupture; Gulf power shifts", "Hindutva-India nexus; coercion as first resort"),
          ("FRAGMENTATION  ·  structural", "Weak multilateralism; UN and WTO gridlock", "SWIFT vs CIPS; rival blocs and standards"),
          ("POLARIZATION  ·  constant", "Receding norms; populism; sanctions on default", "Neutral space is priced, not free")]
    cy = top + 26
    for name, l1, l2 in f3:
        s.rect(AX, cy, AW, BH, fill="#FBF0EE", line="#7A1C1C", lw=0.7, shadow=True)
        s.text(AX + 8, cy + 13, name, size=8.2, bold=True, color="#7A1C1C")
        s.para(AX + 8, cy + 20, AW - 16, l1, size=7.8, color=INK, leading=1.22)
        s.para(AX + 8, cy + 34, AW - 16, l2, size=7.8, color="#5A2020", leading=1.22)
        cy += STEP

    # ---- centre: navigation triangle
    TX, TW = 322.0, 152.0
    s.tri_down(TX, top + 10, TW, 138, BAND, labels=[
        ("3Fs", top + 27, 12.5, True),
        ("SYNDROME", top + 38, 7.2, True),
        ("friction · fragmentation", top + 66, 6.6, False),
        ("polarization", top + 75, 6.6, False),
        ("GEOPOLITICS", top + 96, 7.0, True),
        ("NAVIGATION", top + 105, 7.0, True),
    ])
    s.arrow(TX + TW / 2, top + 154, TX + TW / 2, top + 172, color=BAND, lw=1.6)
    s.rect(TX - 2, top + 174, TW + 4, 38, fill=PALE_GREEN, line=BAND, lw=0.7, shadow=True)
    s.text(TX - 2, top + 188, "3Ps APPLIED", size=8.0, bold=True, color=BAND, align="center", w=TW + 4)
    s.text(TX - 2, top + 202, "filter, not slogan", size=7.2, italic=True, color=GREY, align="center", w=TW + 4)

    # ---- right: 3Ps
    BX = 486.0
    BW = W - 48 - BX
    s.head_ribbon(BX, top, BW, 22, "RESPONSE — THE 3Ps", fill=BAND)
    p3 = [("LEVERAGE POLYCENTRICITY", "Diversify partnerships",
           "no single-power dependence; issue-based coalitions; blocs", "Instruments: 20 priority missions · regional groupings"),
          ("EXERCISE PRAGMATISM", "Harness opportunities",
           "interest over ideology; trade, tech, minerals; mediation", "Instruments: JMCs, SIFC, trade officers, envoys"),
          ("MANAGE POLARIZATION", "Mitigate risks",
           "balance rival blocs; neutrality as leverage; hedge", "Instruments: crisis channels, legal track, sanctions screening")]
    cy = top + 26
    for lead, title, body, inst in p3:
        s.rect(BX, cy, BW, BH, fill=PALE_GREEN, line=BAND_LIGHT, lw=0.7, shadow=True)
        s.text(BX + 10, cy + 12, lead, size=6.8, bold=True, color=GOLD)
        s.text(BX + 10, cy + 24, title, size=9.4, bold=True, color=BAND)
        s.para(BX + 10, cy + 30, BW - 20, body, size=7.8, color=INK, leading=1.22)
        s.text(BX + 10, cy + 51, inst, size=6.8, italic=True, color=GREY)
        cy += STEP

    # ---- bottom: DIME-S opportunities / challenges
    by = top + 26 + 3 * STEP + 4
    hw = (W - 96 - 14) / 2
    s.rect(48, by, hw, 50, fill="#F1F6F2", line=BAND_LIGHT, lw=0.7, shadow=True)
    s.text(58, by + 13, "OPPORTUNITIES  ·  DIME-S", size=7.2, bold=True, color=BAND)
    s.text(58, by + 27, "China anchor · minerals, IT, agri · mediation standing · Gulf financing", size=7.8, color=INK)
    s.text(58, by + 39, "CAR transit · diaspora and labour mobility · defence exports", size=7.8, color=INK)
    s.rect(62 + hw, by, hw, 50, fill=PALE_RED, line=RED, lw=0.7, shadow=True)
    s.text(72 + hw, by + 13, "CHALLENGES  ·  DIME-S", size=7.2, bold=True, color=RED)
    s.text(72 + hw, by + 27, "Debt and rollover · narrow export base · security incidents", size=7.8, color=INK)
    s.text(72 + hw, by + 39, "Perception deficit · IAG sanctuary · compliance conditionality", size=7.8, color=INK)

    s.decision(48, by + 58, W - 96, 32,
               "Adopt the 3P filter as standing instruction — no policy paper without a diversification, leverage and risk line.")
    s.takeaway([("FLUX IS THE OPERATING CONDITION  ·  ", WHITE, True),
                ("THE 3Ps ARE THE STANDING POSTURE", GOLD, True)])
    s.footer("MoFA 3F/3P doctrine (dump pp. 1–5) · DIME-S analysis pp. 3–4 · GPC implications p. 4", tabs=TABS)


# ---------------------------------------------------------------- slide 4
def s_linchpin(s: Slide):
    y = s.header("SECRETARY IS THE LINCHPIN: ENDS IN, TASKED ACTION OUT", crest=CREST)
    s.text(48, y + 9, "Principal Staff Officer to the Foreign Minister — the only node that converts Ends into Ways and Means across ministries.",
           size=9.4, italic=True, color=INK)

    top = y + 20

    # ---- ENDS
    s.head_ribbon(48, top, 236, 22, "ENDS — FM'S POLICY OBJECTIVES", fill=NAVY)
    s.rect(48, top + 22, 236, 208, fill=PALE_BLUE, line=NAVY, lw=0.7, shadow=True)
    ends = ["Developmental foreign policy — security, connectivity, energy, technology, water",
            "Strategic partnerships that convert relevance into leverage",
            "Harness the diaspora; protect Pakistanis abroad",
            "Reduce regional friction without conceding core issues",
            "Kashmir cause, IWT rights, western-border stability"]
    cy = top + 36
    for e in ends:
        cy += s.para(58, cy, 216, e, size=8.2, color=NAVY, bullet="•", indent=8, leading=1.25) + 7
    s.rule(58, top + 200, 274, top + 200, color=NAVY, lw=0.5)
    s.text(58, top + 212, "2031 test: crisis channels working, flows protected,", size=7.0, italic=True, color=NAVY)
    s.text(58, top + 221, "trade and transit restored, deterrence credible.", size=7.0, italic=True, color=NAVY)

    # ---- FS node
    cx, cw = 302.0, 246.0
    s.rect(cx, top + 74, cw, 88, fill=BAND, line=GOLD, lw=1.4, radius=10, shadow=True, gloss=True)
    s.text(cx, top + 95, "FOREIGN SECRETARY", size=11.2, bold=True, color=WHITE, align="center", w=cw)
    s.text(cx, top + 109, "the junction", size=7.6, italic=True, color=GOLD, align="center", w=cw)
    s.text(cx, top + 126, "converts decisions into tasked, timed action", size=7.2, color="#D5E3D9", align="center", w=cw)
    s.text(cx, top + 138, "clears every external engagement", size=7.2, color="#D5E3D9", align="center", w=cw)
    s.text(cx, top + 150, "holds one national line", size=7.2, color="#D5E3D9", align="center", w=cw)
    s.arrow(286, top + 118, cx - 3, top + 118, color=NAVY, lw=1.8)
    s.arrow(cx + cw + 3, top + 118, 566, top + 118, color=BAND_LIGHT, lw=1.8)

    # ---- WAYS / MEANS
    wx, ww = 570.0, W - 48 - 570.0

    def rows(y0, header, items, fill_head, fill_row, line_c, fg):
        s.head_ribbon(wx, y0, ww, 22, header, fill=fill_head)
        cy = y0 + 24
        for name, desc in items:
            s.rect(wx, cy, ww, 20, fill=fill_row, line=line_c, lw=0.55)
            nw = s.text(wx + 8, cy + 13, name, size=8.0, bold=True, color=fg)
            s.text(wx + 12 + nw, cy + 13, f"— {desc}", size=7.4, color=INK)
            cy += 21
        return cy

    cy = rows(top, "WAYS — IMPLEMENTATION VECTORS", [
        ("Diplomatic", "missions, demarches, crisis channels"),
        ("Informational", "public and digital diplomacy, one line"),
        ("Military", "attachés, dialogues, MJDA, deterrence"),
        ("Economic", "JMCs, SIFC, trade and investment officers"),
        ("Financial · Legal · Infrastructure", "financing, treaty, transit"),
    ], BAND, PALE_GREEN, BAND_LIGHT, BAND)

    rows(cy + 6, "MEANS — WHAT IS ACTUALLY HELD", [
        ("Missions", "46 Z-category; 20 priority posts to be named"),
        ("Ministries", "Commerce · Defence · Interior · OP · Info"),
        ("Forums", "UN · SCO chair 2026-27 · OIC · ECO · SAARC"),
        ("Non-state", "diaspora · chambers · think tanks · media"),
    ], NAVY, PALE_BLUE, NAVY, NAVY)

    # ---- gap-fill strip
    gy = top + 246
    s.text(48, gy + 10, "GAPS THE SECRETARY FILLS — NO DESK OWNS THESE", size=7.4, bold=True, color=RED)
    chips = [("WEST", "US · UK · EU · Canada"), ("AFRICA & LATAM", "footprint, not sentiment"),
             ("MULTILATERAL", "chairs into deliverables"), ("THE GRID", "ministries + external actors")]
    cw2 = (W - 96 - 30) / 4
    cx2 = 48
    for name, desc in chips:
        s.rect(cx2, gy + 16, cw2, 32, fill="#FBF0EE", line=RED, lw=0.7, shadow=True)
        s.text(cx2 + 8, gy + 28, name, size=7.8, bold=True, color=RED)
        s.text(cx2 + 8, gy + 40, desc, size=7.0, color=INK)
        cx2 += cw2 + 10

    s.decision(48, gy + 56, W - 96, 32,
               "Confirm the Secretary as single point of tasking for the four gap theatres, reporting to the FM monthly.")
    s.takeaway([("ONE CHAIN, ONE LINE, ONE SCORECARD  ·  ", WHITE, True),
                ("THE SECRETARY IS THE CONVERSION POINT", GOLD, True)])
    s.footer("FM policy ends (PM+FM p. 1) · Executional Framework (dump p. 74) · Missions organogram (050945E p. 2) · FS brief pp. 6–7", tabs=TABS)


# ---------------------------------------------------------------- slide 5
def s_desks(s: Slide):
    y = s.header("SIX DESK GROUPS, SIXTEEN VECTORS, ONE COORDINATION SPINE", crest=CREST)
    s.text(48, y + 9, "Two desks have tabled full plans. Four theatres have no tabled plan — that is the finding, not a gap in this slide.",
           size=9.4, italic=True, color=INK)
    top = y + 22
    widths = [118, 150, 262, 168, 96, 68]
    rows = [
        ["DG ME, West Asia,\nCARs, OIC & SCO", "Gulf, Iran, Türkiye, Caucasus, CARs, SCO, OIC",
         "MJDA rules of engagement; GCC FTA/CEPA by 2027; CASA-1000 power by 2028; SCO chair deliverables to the August 2027 summit",
         "Defence (ROEs, attachés), Energy (LNG), Interior (Iran border)", "Signature 2027; first JV 2028", "BRIEFED"],
        ["DG South Asia &\nNeighbours", "India, Afghanistan, Bangladesh, Sri Lanka, Nepal, Maldives",
         "Written benchmarks to Kabul; DGMO hotline kept live; Bangladesh trilateral revived; IWT legal track from the 31 Aug 2026 award",
         "Interior (border), Water (IWT), Commerce (transit)", "Torkham phased reopening; hotline tested", "BRIEFED"],
        ["China & East Asia", "China, Japan, ROK, ASEAN, Australia, NZ",
         "CPEC 2.0 in tranches (25/40/60% local content); ASEAN full dialogue partnership; EPA with ROK, CEPA with Japan",
         "Planning (CPEC), Commerce, IT, NAVTTC", "MoU realisation 30% → 50%", "TO TASK"],
        ["The West", "US, UK, EU, Canada",
         "GSP+ reapplication with a dated action plan; US minerals and CT track; Canada legal-migration pathways",
         "Commerce, Law, Human Rights, Interior", "Application filed by Jun 2028", "TO TASK"],
        ["Africa & Latin America", "54 African states via 20 missions; 26 LatAm states",
         "Pakistan–Africa Economic Council — US$15 bn by 2030; Santiago and Buenos Aires posts; sister-province MoUs",
         "TDAP, EAD, provinces, SIFC", "2 + 3 posts funded FY27", "TO TASK"],
        ["Multilateral", "UN, OIC, SCO, ECO, SAARC, EU",
         "SCO chair converted into deliverables; IWT filed at the UN as record; OIC statements on Kashmir and Palestine",
         "Climate, Law, Interior, PM Secretariat", "Summit outcomes Aug 2027", "TO TASK"],
    ]
    end = s.table(48, top, widths, rows,
                  header=["DESK GROUP", "THEATRES", "IMPLEMENTATION LEVER (ST → MT)", "COORDINATION ASK", "MEASURE", "STATUS"],
                  row_h=48, header_h=20, size=7.0,
                  tag_col=5, tag_colors={"BRIEFED": BAND, "TO TASK": RED})

    s.decision(48, end + 8, W - 96, 32,
               "Task the four unbriefed desk groups to table plans on this template by 31 January 2027.")
    s.takeaway([("TWO PLANS ON THE TABLE, FOUR MISSING  ·  ", WHITE, True),
                ("TASK THE REST TO THIS TEMPLATE", GOLD, True)])
    s.footer("DG ME brief (PM+FM pp. 24–52) · DG SA brief (pp. 53–85) · country objectives pp. 3–23 · FS brief pp. 10–15", tabs=TABS)


# ---------------------------------------------------------------- slide 6
def s_fm(s: Slide):
    y = s.header("FM'S INTENT: FIVE DECISIONS FOR HIM, SEVEN LINES FOR THE DESKS", crest=CREST)
    s.text(48, y + 9, "What the Foreign Minister must decide, and what he must instruct — separated, because the two are routinely confused.",
           size=9.4, italic=True, color=INK)
    top = y + 20

    s.head_ribbon(48, top, 330, 22, "FIVE DECISIONS ONLY THE FM CAN TAKE", fill=NAVY)
    decisions = [
        ("1  GULF POSTURE", "Clear one account of defensive commitments with Riyadh and brief Tehran directly — before the next deployment cycle."),
        ("2  IWT COALITION", "Approve a common legal brief on the 31 Aug 2026 award for The Hague, Brussels, New York and Gulf capitals."),
        ("3  KABUL LADDER", "Authorise phased reopening of Torkham against certified benchmarks, not against a date."),
        ("4  INDIA CHANNEL", "Keep the DGMO hotline and propose a MoFA-level crisis mechanism, with no reciprocity on core issues."),
        ("5  GSP+ PROGRAMME", "Own the reapplication as a programme with a named lead, a plan of action and a 2028 deadline."),
    ]
    cy = top + 26
    for name, body in decisions:
        s.rect(48, cy, 330, 48, fill=PALE_BLUE, line=NAVY, lw=0.6, shadow=True)
        s.text(58, cy + 13, name, size=7.2, bold=True, color=NAVY)
        s.para(58, cy + 20, 310, body, size=7.2, color=INK, leading=1.22)
        cy += 54

    s.head_ribbon(396, top, W - 48 - 396, 22, "SEVEN INSTRUCTION LINES TO DESKS — EACH WITH A DATE", fill=BAND)
    lines = [
        ("India", "Hotline drill twice yearly; IWT demarche schedule to four capitals", "Mar 27"),
        ("Afghanistan", "Benchmarks in writing to Kabul; monthly border review with Interior", "Jan 27"),
        ("Gulf & Iran", "One defensive message; sanctions screening on every Iran step", "Feb 27"),
        ("China", "Tranche conditions on CPEC 2.0; quarterly protection audit", "Mar 27"),
        ("West", "GSP+ action plan; US minerals and CT track; Canada migration", "Jun 27"),
        ("Africa & LatAm", "Economic Council workplan; post proposals to Finance", "Apr 27"),
        ("Multilateral", "SCO deliverables list; IWT tabled at UN; OIC demarche", "Aug 27"),
    ]
    cyr = top + 26
    for desk, line, date in lines:
        s.rect(396, cyr, W - 48 - 396, 30, fill=PALE_GREEN, line=BAND_LIGHT, lw=0.55)
        s.text(404, cyr + 12, desk, size=7.4, bold=True, color=BAND)
        s.text(470, cyr + 12, line, size=7.4, color=INK)
        s.text(W - 108, cyr + 12, date, size=7.4, bold=True, color=RED)
        cyr += 32

    s.decision(48, cy + 8, W - 96, 32,
               "FM approves the five decisions and signs the seven instruction lines as a single tasking order.")
    s.takeaway([("DECISIONS ARE HIS  ·  ", WHITE, True),
                ("EXECUTION IS OURS — DATED, OWNED, MEASURED", GOLD, True)])
    s.footer("FM policy ends and actions (PM+FM p. 1) · FS recommendations and decision sought (FS brief p. 18) · country objectives pp. 3–23", tabs=TABS)


# ---------------------------------------------------------------- slide 7
def s_pm(s: Slide):
    y = s.header("PM'S DIRECTION: SEVEN GUIDELINES, FIVE DELIVERABLES, THREE DECISIONS BACK", crest=CREST)
    s.text(48, y + 9, "The Prime Minister sets the guidelines; MoFA converts them; what returns to him is a decision, not a report.",
           size=9.4, italic=True, color=INK)
    top = y + 20

    s.head_ribbon(48, top, 300, 22, "PM GUIDELINES TO MINISTRIES", fill=NAVY)
    guides = ["Export diversification and market access — FTA/PTA, Look East, Vision CARs, Engage Africa, GSP+",
              "FDI into SEZs; production through transfer of technology",
              "Energy diversification beyond the Gulf; CASA-1000 and TAPI",
              "Science diplomacy, innovation and university collaboration",
              "Military-to-military ties and defence exports",
              "Connectivity — TIR, rail, ports, transit agreements",
              "Image, culture, tourism and dispute-management capacity"]
    cyg = top + 28
    for g in guides:
        cyg += s.para(58, cyg, 280, g, size=7.6, color=NAVY, bullet="•", indent=8, leading=1.24) + 7

    s.head_ribbon(366, top, 250, 22, "MoFA CONVERTS TO", fill=BAND)
    conv = [("MARKET ACCESS", "GSP+ reapplication; GCC FTA/CEPA; ASEAN FDP"),
            ("INVESTMENT", "SIFC pipeline; minerals compacts; export-floor clauses"),
            ("CONNECTIVITY", "CAR transit; UAP rail financing club; port slots"),
            ("SECURITY", "MJDA ROEs; CT dialogue; border benchmarks"),
            ("IMAGE", "public diplomacy; diaspora councils; students")]
    cyc = top + 28
    for name, body in conv:
        s.rect(366, cyc, 250, 42, fill=PALE_GREEN, line=BAND_LIGHT, lw=0.6, shadow=True)
        s.text(376, cyc + 13, name, size=7.2, bold=True, color=GOLD)
        s.para(376, cyc + 18, 232, body, size=7.4, color=INK, leading=1.24)
        cyc += 46

    s.head_ribbon(634, top, W - 48 - 634, 22, "WHAT RETURNS TO THE PM", fill=RED)
    back = [("1  GULF COMMITMENTS", "Authorise national discretion on contributions under the exercise framework; confirm messaging to Riyadh and Tehran."),
            ("2  TORKHAM REOPENING", "Approve benchmark-linked reopening and the trade package that follows certification."),
            ("3  GSP+ GUARANTEE", "Direct Commerce, Law and the provinces to a single action plan with enforcement evidence by Dec 2027.")]
    cyb = top + 28
    for name, body in back:
        s.rect(634, cyb, W - 48 - 634, 66, fill="#FBF0EE", line=RED, lw=0.6, shadow=True)
        s.text(644, cyb + 13, name, size=7.2, bold=True, color=RED)
        s.para(644, cyb + 18, W - 80 - 634, body, size=7.4, color=INK, leading=1.24)
        cyb += 70

    s.decision(48, max(cyc, cyb) + 10, W - 96, 32,
               "Put the three items to the PM as decisions, each with a date and a single accountable secretary.")
    s.takeaway([("SEVEN GUIDELINES, FIVE CONVERSIONS, THREE ASKS  ·  ", WHITE, True),
                ("NO REPORT WITHOUT A DECISION", GOLD, True)])
    s.footer("Guidelines for ministries (dump pp. 79–88) · FS brief pp. 6, 10–15 · recommendations 1–20", tabs=TABS)


# ---------------------------------------------------------------- slide 8
def s_gaps_bilateral(s: Slide):
    y = s.header("GAP THEATRE 1: THE WEST, AFRICA AND LATIN AMERICA", crest=CREST)
    s.text(48, y + 9, "Five posts to be created, twenty-six countries currently held by accreditation — the cheapest diplomatic expansion available.",
           size=9.4, italic=True, color=INK)
    top = y + 20

    cols = [("THE WEST — US, UK, EU, CANADA", NAVY, PALE_BLUE, [
        "US: goods and services trade US$11.5 bn (2025, +14%); largest single-country export market at 19.9% of exports (Jul–Mar FY26)",
        "Critical minerals: FWO–US Strategic Metals MoU, ~US$500 m first phase; 4th CT Dialogue held Aug 2026",
        "EU: GSP+ exports US$8.96 bn FY26 — reapplication under Reg. 2026/1395 required before 31 Dec 2028",
        "UK and Canada: legal migration, education, diaspora councils; Canada needs a rights-and-mobility track, not a slogan"]),
        ("AFRICA — 20 MISSIONS, 54 STATES", BAND, PALE_GREEN, [
            "Engage Africa since 2019; 20 resident missions covering the continent by accreditation",
            "Pakistan–Africa Economic Council launched Sep 2026 — US$15 bn trade target by 2030; business missions Q4 2026",
            "Proposed posts: Kinshasa and Lusaka (copper, cobalt), third West African post on market criteria",
            "Tool of choice: honorary consuls and trade development officers where no mission exists"]),
        ("LATIN AMERICA — 26 STATES, 2 POSTS", RED, PALE_RED, [
            "Proposed: Santiago (lithium, copper) and Buenos Aires (lithium), each with trade and mining desks",
            "Common ground: agriculture, minerals, Global South positions; distance and logistics are the binding constraints",
            "Instrument: MERCOSUR and Mexico PTAs; JVs in renewables, agritech and food processing",
            "No resident mission south of Brazil — accreditation cannot carry a mining file"])]

    cw = (W - 96 - 24) / 3
    cx = 48
    for name, head, body, items in cols:
        s.head_ribbon(cx, top, cw, 22, name, fill=head)
        s.rect(cx, top + 22, cw, 206, fill=body, line=head, lw=0.6, shadow=True)
        cy = top + 38
        for it in items:
            cy += s.para(cx + 10, cy, cw - 22, it, size=7.3, color=INK, bullet="•", indent=8, leading=1.26) + 9
        cx += cw + 12

    # post ladder
    py = top + 240
    s.text(48, py + 10, "FOOTPRINT DECISION — FIVE POSTS, FUNDED BY REALLOCATION", size=7.4, bold=True, color=RED)
    posts = [("SANTIAGO", "lithium · copper"), ("BUENOS AIRES", "lithium · agritech"),
             ("KINSHASA", "copper · cobalt"), ("LUSAKA", "copper · cobalt"), ("W. AFRICA (TBD)", "market criteria")]
    pw = (W - 96 - 4 * 10) / 5
    cx = 48
    for name, desc in posts:
        s.rect(cx, py + 16, pw, 32, fill=WHITE, line=RED, lw=0.7, shadow=True)
        s.text(cx + 6, py + 29, name, size=7.4, bold=True, color=RED, align="center", w=pw - 12)
        s.text(cx + 6, py + 41, desc, size=6.8, color=GREY, align="center", w=pw - 12)
        cx += pw + 10

    s.decision(48, py + 56, W - 96, 32,
               "Approve two South American and three African posts, funded by reallocation from low-yield missions, from FY27.")
    s.takeaway([("FOOTPRINT IS CHEAPER THAN INFLUENCE  ·  ", WHITE, True),
                ("FIVE POSTS BUY TWENTY-SIX COUNTRIES", GOLD, True)])
    s.footer("US: USTR 2025 data; FWO–USSM MoU · EU Reg. (EU) 2026/1395 · Engage Africa and Africa Economic Council (Sep 2026) · recommendations 12", tabs=TABS)


# ---------------------------------------------------------------- slide 9
def s_gaps_multilateral(s: Slide):
    y = s.header("GAP THEATRE 2: SIX FORUMS, ONE CHAIRMANSHIP THAT MATTERS", crest=CREST)
    s.text(48, y + 9, "The SCO chair is the only forum asset with a hard date. Everything else is a channel, not an event.",
           size=9.4, italic=True, color=INK)
    top = y + 22

    widths = [96, 300, 230, 168]
    rows = [
        ["SCO", "Chair 2026-27 assumed 1 Sep 2026 at Bishkek; theme 'Turning Vision into Action: Connectivity, Innovation and Shared Prosperity'; summit Islamabad, August 2027",
         "Deliverables list per chairmanship priority; CNC, RATS and sectoral meetings hosted", "Summit outcomes filed by Aug 2027: BRIEFED"],
        ["UN", "IWT award of 31 Aug 2026 tabled as the legal baseline; Kashmir and Palestine kept on the agenda",
         "Security Council record; GA statements; permanent mission in New York", "UN record secured by Jun 2027"],
        ["EU", "GSP+ reapplication: 27 → 32 conventions; transition ends 31 Dec 2028; July 2026 assessment found a legislative-versus-implementation gap",
         "Action plan with enforcement evidence; mission in Brussels; member-state demarches", "Application filed by Jun 2028"],
        ["OIC", "Kashmir and Palestine statements; Islamophobia and minority rights", "Contact group; coordinated statements; Jeddah mission", "Kashmir language Oct 2027"],
        ["ECO", "Transit facilitation for CARs; Pakistan holds the Council chair 2026-27", "TIR and transit agreements; corridor pilot", "One operational corridor 2027"],
        ["SAARC", "Dormant — no HOGs summit; do not build a deliverable on it", "Technical, opt-in cooperation among willing members", "Technical track only"],
    ]
    end = s.table(48, top, widths, rows,
                  header=["FORUM", "WHERE IT STANDS (DEC 2026)", "INSTRUMENT WE HOLD", "DELIVERABLE / DATE"],
                  row_h=44, header_h=20, size=7.0)

    s.decision(48, end + 8, W - 96, 32,
               "Approve an SCO deliverables list as the single test of the chairmanship, and de-prioritise SAARC to a technical track.")
    s.takeaway([("ONE HARD DATE — AUGUST 2027  ·  ", WHITE, True),
                ("CHAIRS ARE JUDGED BY DELIVERABLES, NOT DECLARATIONS", GOLD, True)])
    s.footer("SCO chairmanship 1 Sep 2026 · summit Aug 2027 · Reg. (EU) 2026/1395 · PCA award 31 Aug 2026 · FS brief p. 15", tabs=TABS)


# ---------------------------------------------------------------- slide 10
def s_coordination(s: Slide):
    y = s.header("COORDINATION: ONE CLEARANCE, ONE NARRATIVE, ONE SCORECARD", crest=CREST)
    s.text(48, y + 9, "Three forums above, nine channels into a mission, five classes of external actor outside — the Secretary sits at the junction.",
           size=9.4, italic=True, color=INK)
    top = y + 18

    # forums
    forums = ["FEDERAL CABINET", "NATIONAL SECURITY COMMITTEE", "SIFC"]
    fw = (W - 96 - 20) / 3
    cx = 48
    for f in forums:
        s.chip(cx, top, fw, 24, f, fill=NAVY, size=8.2)
        cx += fw + 10

    # FS node
    s.rect(320, top + 36, 320, 46, fill=BAND, line=GOLD, lw=1.2, radius=8, shadow=True, gloss=True)
    s.text(320, top + 56, "FOREIGN SECRETARY", size=10.6, bold=True, color=WHITE, align="center", w=320)
    s.text(320, top + 72, "converts decisions into tasked, timed action · one national line", size=7.0,
           color="#D5E3D9", align="center", w=320)
    s.arrow(480, top + 26, 480, top + 34, color=BAND, lw=1.5)
    s.arrow(318, top + 59, 262, top + 59, color=BAND_LIGHT, lw=1.4)
    s.arrow(642, top + 59, 700, top + 59, color=RED, lw=1.4)

    # mission node
    s.rect(340, top + 104, 296, 46, fill="#123B2A", line=GOLD, lw=1.0, radius=7, shadow=True, gloss=True)
    s.text(340, top + 122, "MISSION ABROAD — HEAD OF MISSION", size=8.6, bold=True, color=WHITE, align="center", w=296)
    s.text(340, top + 137, "integrates every wing — political, trade, defence, consular, press", size=6.6,
           color="#D5E3D9", align="center", w=296)
    s.arrow(480, top + 84, 480, top + 102, color=BAND, lw=1.5)
    s.arrow(338, top + 127, 314, top + 127, color=BAND_LIGHT, lw=1.3)
    s.arrow(638, top + 127, 662, top + 127, color=RED, lw=1.3)

    # ministries
    s.head_ribbon(48, top + 86, 262, 20, "MINISTERIAL CHANNELS — TO A MISSION", fill=BAND, size=8.0)
    mins = [("Commerce", "JMCs · FTA/PTA · trade officers"),
            ("Defence", "attachés · dialogues · MJDA"),
            ("Interior", "visas · extradition · prisoners"),
            ("Overseas Pakistanis", "welfare wing · community"),
            ("Information", "press wing · one line")]
    cy = top + 108
    for name, desc in mins:
        s.rect(48, cy, 262, 24, fill=PALE_GREEN, line=BAND_LIGHT, lw=0.55)
        s.text(56, cy + 10, name, size=7.4, bold=True, color=BAND)
        s.text(56, cy + 20, desc, size=6.8, color=INK)
        cy += 26

    # external actors
    s.head_ribbon(650, top + 86, W - 48 - 650, 20, "EXTERNAL ACTORS — OUTSIDE THE CHAIN", fill=RED, size=8.0)
    actors = ["Diaspora and cultural councils", "Chambers, FPCCI and trade bodies", "Multilateral organisations and IFIs",
              "Host governments and parliaments", "Media, think tanks and universities"]
    cy = top + 108
    for a in actors:
        s.rect(650, cy, W - 48 - 650, 24, fill="#FBF0EE", line=RED, lw=0.55)
        s.text(658, cy + 14, a, size=7.4, color=INK)
        cy += 26

    # instruments
    iy = top + 248
    inst = [("VISIT CLEARANCE", "every foreign visit cleared by Foreign Affairs Division"),
            ("ONE NATIONAL LINE", "weekly spokesperson briefing binds every wing"),
            ("CRISIS UNIT", "FO cell steers evacuation and welfare"),
            ("SCORECARD", "weekly FS review · monthly FM · quarterly NSC")]
    iw = (W - 96 - 30) / 4
    cx = 48
    for name, desc in inst:
        s.rect(cx, iy, iw, 40, fill=WHITE, line=BAND_LIGHT, lw=0.7, shadow=True)
        s.text(cx + 8, iy + 14, name, size=7.2, bold=True, color=BAND)
        s.para(cx + 8, iy + 19, iw - 16, desc, size=6.8, color=GREY, leading=1.2)
        cx += iw + 10

    s.decision(48, iy + 50, W - 96, 32,
               "Confirm the Secretary as the only node that tasks missions, and the quarterly scorecard as the only performance record.")
    s.takeaway([("ONE CLEARANCE, ONE LINE  ·  ", WHITE, True),
                ("COORDINATION IS THE DELIVERABLE", GOLD, True)])
    s.footer("Missions organogram (050945E pp. 1–2) · FS brief p. 17 · DG SA coordination table (PM+FM p. 85)", tabs=TABS)


# ---------------------------------------------------------------- slide 11
def s_initiatives(s: Slide):
    y = s.header("TWELVE NATIONAL INITIATIVES MoFA MUST STEER — ONE VIEW", crest=CREST)
    s.text(48, y + 9, "Other ministries are already running foreign-facing programmes. Without a single view, the Foreign Office discovers them at the signing table.",
           size=9.4, italic=True, color=INK)
    top = y + 20
    items = [
        ("MINERALS", "Cell for minerals diplomacy; local processing; partner balance", "Mines · SIFC"),
        ("EXPORT-TIED FDI", "Export-share undertaking signed by each investor", "Commerce · BOI"),
        ("JOINT COMMISSIONS", "Private co-chair in every JMC and JWG; deal tracker", "Commerce · FPCCI"),
        ("CPEC 2.0", "Technology transfer in tranches; quarterly security audit", "Planning · Interior"),
        ("AFGHAN LADDER", "Benchmark-linked trade and transit reopening", "Interior · Commerce"),
        ("IWT LEGAL TRACK", "PCA award as baseline; coalition of riparians", "Water · Law"),
        ("IRAN MECHANISM", "Verification cell; border hotline; sanctions screen", "Interior · Finance"),
        ("GSP+ PROGRAMME", "32 conventions; enforcement evidence, not statutes", "Commerce · Law"),
        ("DIASPORA BOND", "USD bond via RDA; councils in ten host countries", "Finance · SBP"),
        ("TECH & AI", "Chip assembly, EV components, sovereign compute", "IT · National AI Council"),
        ("SKILLS MOBILITY", "NAVTTC certification; labour accords abroad", "OP · NAVTTC"),
        ("MISSION KPIs", "Category-wise KPIs; performance-based postings", "Establishment · Finance"),
    ]
    cw = (W - 96 - 3 * 12) / 4
    rh = 62
    for i, (name, desc, lead) in enumerate(items):
        col, row = i % 4, i // 4
        x = 48 + col * (cw + 12)
        yy = top + row * (rh + 10)
        s.rect(x, yy, cw, rh, fill=PALE_GREEN, line=BAND_LIGHT, lw=0.6, shadow=True)
        s.rect(x, yy, 3.4, rh, fill=GOLD)
        s.text(x + 10, yy + 15, name, size=7.6, bold=True, color=BAND)
        s.para(x + 10, yy + 20, cw - 18, desc, size=7.0, color=INK, leading=1.22)
        s.text(x + 10, yy + rh - 8, lead, size=6.4, italic=True, color=GREY)

    by = top + 3 * (rh + 10)
    s.decision(48, by + 4, W - 96, 32,
               "Direct that no ministry signs a foreign-facing instrument without Foreign Office clearance and a place on this board.")
    s.takeaway([("TWELVE PROGRAMMES, ONE BOARD  ·  ", WHITE, True),
                ("CLEARANCE BEFORE SIGNATURE", GOLD, True)])
    s.footer("Guidelines for ministries (dump pp. 79–88) · recommendations 1–20 · SIFC and CPEC files", tabs=TABS)


# ---------------------------------------------------------------- slide 12
def s_hub(s: Slide):
    y = s.header("COMMAND OVERVIEW — THE BRIEF IN ONE FRAME", crest=CREST)
    s.text(48, y + 9, "Four sectors, eleven cells, twelve decisions. Every cell opens the slide that carries it.",
           size=9.4, italic=True, color=INK)
    top = y + 20

    sectors = [
        ("I  ENVIRONMENT", NAVY, [("Perception", "the world's reading of us", 1),
                                  ("Doctrine — 3Fs to 3Ps", "the standing posture", 2),
                                  ("The linchpin", "Ends, Ways, Means", 3)]),
        ("II  DESKS AND MANDATE", BAND, [("Six desk groups", "two briefed, four to task", 4),
                                        ("FM's intent", "five decisions, seven lines", 5),
                                        ("PM's direction", "seven guidelines, three asks", 6)]),
        ("III  GAPS", RED, [("The West, Africa, LatAm", "five posts, 26 countries", 7),
                            ("Six forums", "one hard date — Aug 2027", 8)]),
        ("IV  COORDINATION", "#7A5C1E", [("One clearance, one line", "nine channels", 9),
                                          ("Twelve initiatives", "one board", 10),
                                          ("Twenty decisions", "lead, date, measure", 12)]),
    ]
    sx = 48
    sw = (W - 96 - 3 * 10) / 4
    for name, colour, cells in sectors:
        s.sector_label(sx, top, sw, name, fill=colour)
        cy = top + 20
        for title, desc, target in cells:
            s.chip(sx, cy, sw, 54, title, desc, fill=PALE_GREEN, fg=BAND,
                   desc_color=GREY, size=8.2, link=target)
            cy += 60
        sx += sw + 10

    # backup index strip
    iy = top + 200
    s.text(48, iy + 10, "BACKUP BODY — EIGHT SECTIONS, FORTY-FIVE SLIDES", size=7.2, bold=True, color=RED)
    secs = [("A", "Perception & environment"), ("B", "Doctrine"), ("C", "Mandate"),
            ("D", "Desk plans"), ("E", "Gap theatres"), ("F", "Coordination"),
            ("G", "Recommendations"), ("H", "Verification")]
    bw = (W - 96 - 7 * 6) / 8
    cx = 48
    for letter, name in secs:
        s.rect(cx, iy + 16, bw, 34, fill="#FBF0EE", line=RED, lw=0.6)
        s.text(cx + 6, iy + 32, letter, size=10.0, bold=True, color=RED)
        s.text(cx + 6, iy + 44, name, size=6.2, color=INK)
        cx += bw + 6

    s.decision(48, iy + 58, W - 96, 32,
               "Use this frame as the agenda: each sector is one block of the ten minutes, each cell one decision.")
    s.takeaway([("ELEVEN DECISIONS BELOW  ·  ", WHITE, True),
                ("THIS FRAME CARRIES THE TWELFTH", GOLD, True)])
    s.footer("This frame indexes masters 2–13 and backups A1–H3", tabs=TABS)


# ---------------------------------------------------------------- slide 13
def s_decisions(s: Slide):
    y = s.header("DECISIONS SOUGHT — EACH WITH A LEAD, A DATE, A MEASURE", crest=CREST)
    s.text(48, y + 9, "Condensed from twenty structural recommendations; each tile opens its detail slide in the backup body.",
           size=9.4, italic=True, color=INK)
    top = y + 20

    fam = [("A  ECONOMY AND TRADE", BAND, [
              ("1  MINERALS", "dedicated cell; local processing; partner balance", "rev. 6 m"),
              ("2  EXPORT-TIED FDI", "export-share undertaking at signing", "Year 4"),
              ("3  JOINT COMMISSIONS", "private co-chair; deal tracker", "12 m"),
              ("4  CPEC TRANCHES", "25/40/60% local content", "Year 3")]),
           ("B  DIPLOMACY", NAVY, [
              ("5  AFGHAN LADDER", "four phases, certified benchmarks", "Jan 27"),
              ("6  IWT TRACK", "PCA award as baseline; coalition", "Jun 27"),
              ("7  IRAN MECHANISM", "verification cell; border hotline", "30 days"),
              ("8  STRATEGIC LEVERAGE", "leverage ledger; FS certifies", "each sig.")]),
           ("C  MISSIONS AND STRUCTURE", RED, [
              ("9  WEST — GSP+", "32 conventions; enforcement evidence", "Jun 28"),
              ("10  FOOTPRINT", "2 posts South America, 3 Africa", "FY27"),
              ("11  MISSION KPIs", "1% of verified FDI; audited", "FY27"),
              ("12  MoFA STRUCTURE", "policy planning, legal, strat-comms", "90 days")])]

    fw = (W - 96 - 24) / 3
    fx = 48
    for name, colour, tiles in fam:
        s.head_ribbon(fx, top, fw, 20, name, fill=colour, size=8.0)
        cy = top + 24
        for title, desc, date in tiles:
            s.rect(fx, cy, fw, 58, fill=PALE_GREEN, line=colour, lw=0.6, shadow=True)
            s.text(fx + 9, cy + 15, title, size=7.8, bold=True, color=colour)
            s.para(fx + 9, cy + 20, fw - 62, desc, size=7.2, color=INK, leading=1.24)
            s.text(fx + fw - 54, cy + 15, date, size=6.6, bold=True, color=GREY, align="right", w=46)
            cy += 62
        fx += fw + 12

    s.decision(48, top + 282, W - 96, 34,
               "Twenty recommendations, twelve shown: each carries a named lead, a date and a measure — the rest are in annex G.")
    s.takeaway([("TWENTY RECOMMENDATIONS  ·  ", WHITE, True),
                ("EACH ONE A LEAD, A DATE AND A MEASURE", GOLD, True)])
    s.footer("RECOMMENDATIONS pp. 6–7, 13–32 · rebuilt to Dec 2026 conditions", tabs=TABS)


BUILDERS = [
    (1, "ENV", s_cover), (2, "ENV", s_perception), (3, "ENV", s_doctrine),
    (4, "MANDATE", s_linchpin), (5, "DESKS", s_desks), (6, "MANDATE", s_fm),
    (7, "MANDATE", s_pm), (8, "GAPS", s_gaps_bilateral), (9, "GAPS", s_gaps_multilateral),
    (10, "COORD", s_coordination), (11, "COORD", s_initiatives), (12, "GAPS", s_hub),
    (13, "RECS", s_decisions),
]


def main():
    doc = pymupdf.open()
    pages = []
    for number, section, builder in BUILDERS:
        s = Slide(doc, section=section, page_no=number, page_total=TOTAL)
        builder(s)
        pages.append(s)
    for s in pages:
        s.apply_links()
    for number, _section, _builder in BUILDERS:
        doc[number - 1].get_pixmap(dpi=170).save(f"/tmp/master_{number}.png")
    doc.save("brief/masters.pdf", garbage=4, deflate=True)
    print("pages:", len(pages))


if __name__ == "__main__":
    main()
