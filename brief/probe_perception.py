"""Format probe v2 — original MoFA/Ex-TeN skin (dark-green band, page badge, tab strip).

Master slide 2 (Perception). Structure preserved from dump p. 70: statement pill,
two opposed panels, centre locator, closing bar. Register tuned for a PM/Cabinet
audience: every master slide ends in a decision, not an observation.

Run: python3 brief/probe_perception.py
"""
import os
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(__file__))
from kit import (Slide, W, H, BAND, BAND_LIGHT, GOLD, WHITE, INK, GREY, NAVY, RED,
                 PALE_BLUE, PALE_RED, PALE_GREEN, RULE)

SECTIONS = [("ENV", None), ("MANDATE", None), ("DESKS", None),
            ("GAPS", None), ("COORD", None), ("RECS", None)]

doc = pymupdf.open()
s = Slide(doc, section="ENV", page_no=2, page_total=13)
y = s.header("PERCEPTION IS AN OPERATIONAL DOMAIN")

# statement pill ------------------------------------------------------------
s.rect(120, y + 6, 720, 26, fill=WHITE, line=RULE, lw=0.8, radius=13, shadow=True)
s.text(120, y + 23,
       "Strategic weight, market size and military credibility are under-sold — instability, security and the India narrative are over-weighted",
       size=9.0, italic=True, color=INK, align="center", w=720)

top = y + 44
PANEL_W, BODY_H = 296.0, 236.0
map_x = 48 + PANEL_W + 16
map_w = W - 2 * 48 - 2 * (PANEL_W + 16)

# panels --------------------------------------------------------------------
s.panel(48, top, PANEL_W, "ASSETS — CONCEDED IN THE CAPITAL",
        ["Connectivity pivot — CPEC 2.0, Gwadar, CAR transit",
         "250 m market; 2.7 m diaspora; US$41.6 bn remittances (FY26)",
         "Credible defence; post-Marka-e-Haq standing; nuclear state",
         "Mediation credential — Islamabad MoU; Gulf and Iran channels",
         "CHINA: US$7.54 bn of MoUs signed 2026 — 30% realised to date",
         "SIFC fast-track + minerals, IT and agri pipeline in build"],
        NAVY, PALE_BLUE, NAVY, body_h=BODY_H)

s.panel(W - 48 - PANEL_W, top, PANEL_W, "LIABILITIES — IN USE AGAINST US",
        ["Macro fragility — debt, rollover, programme discipline",
         "Security incidents in KP and Balochistan; investor risk premium",
         "India-driven narrative; IAG sanctuary dispute; FATF exposure",
         "Compliance gap — GSP+ reapplication; rights reporting (27 → 32)",
         "Gulf entrapment — commitments outpacing capacity",
         "Western capitals read delivery, not declarations"],
        RED, PALE_RED, RED, body_h=BODY_H)

# centre locator ------------------------------------------------------------
s.rect(map_x, top + 25, map_w, BODY_H, fill=WHITE, line=RULE, lw=0.7)
s.image("brief/assets/pak_locator.png", map_x + (map_w - 92) / 2, top + 42, 92, 152)
s.text(map_x + 4, top + 214, "Regional weight:", size=8.4, bold=True, color=BAND, align="center", w=map_w - 8)
s.text(map_x + 4, top + 227, "global reach not yet", size=8.4, bold=True, color=BAND, align="center", w=map_w - 8)
s.text(map_x + 4, top + 243, "converted.", size=8.4, bold=True, color=RED, align="center", w=map_w - 8)

# decision strip ------------------------------------------------------------
dy = top + 25 + BODY_H + 12
s.rect(48, dy, W - 96, 40, fill=PALE_GREEN, line=RULE, lw=0.7, shadow=True)
s.rect(48, dy, 4.0, 40, fill=GOLD)
s.text(60, dy + 15, "DECISION SOUGHT", size=7.4, bold=True, color=GOLD)
s.text(60, dy + 32,
       "Approve mission tasking on narrative, evidence and compliance — 20 priority missions, quarterly return, first audit Jun 2027.",
       size=9.4, color=INK)

# takeaway ------------------------------------------------------------------
s.takeaway([("THE CONSTRAINT IS CONVERSION, NOT ACCESS  ·  ", WHITE, True),
            ("PERCEPTION IS A TASKED DELIVERABLE", GOLD, True)])
s.footer("MoFA perception file · SBP FY26 · EU Reg. (EU) 2026/1395",
         tabs=SECTIONS)

print("overflow:", s.finish("brief/probe_perception.pdf", "brief/probe_perception.png"))
