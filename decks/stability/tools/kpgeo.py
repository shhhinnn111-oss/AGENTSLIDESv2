"""KP geometry: 34 mapped districts, six provinces, corridors.

Boundaries: OCHA Pakistan ADM2 (2018) via shared-geodata. The 2018 file predates
the 2021 district splits used in the Three-Lens paper, so the six new districts
(Upper/Lower Kohistan, Kolai Palas, Upper/Lower South Waziristan, Lower Chitral)
are cut from their parents with straight-line approximations of the notified
alignments. Geometry is exact enough for a 34-district map at presentation scale;
it must be re-checked against the Survey of Pakistan base before any external use.
"""
import json
import pathlib

import shapely.geometry as sg
import shapely.ops as so

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"

# ---------------------------------------------------------------- six provinces
# District -> province, exactly as Option 10 (Option 2, Variant 3) after redraw.
SIX = {
    "Chitral":                     "chitral",
    "Upper Dir":                   "malakand", "Lower Dir": "malakand", "Swat": "malakand",
    "Shangla":                     "malakand", "Buner": "malakand", "Malakand PA": "malakand",
    "Bajaur":                      "malakand", "Mohmand": "malakand",
    "Abbottabad":                  "hazara", "Haripur": "hazara", "Mansehra": "hazara",
    "Batagram":                    "hazara", "Tor Ghar": "hazara", "Kohistan": "hazara",
    "Peshawar":                    "central", "Charsadda": "central", "Nowshera": "central",
    "Mardan":                      "central", "Swabi": "central", "Khyber": "central",
    "Kohat":                       "central", "Hangu": "central", "Orakzai": "central",
    "Kurram":                      "central",
    "Bannu":                       "bannu", "Lakki Marwat": "bannu", "Karak": "bannu",
    "North Waziristan":            "bannu", "FR Bannu": "bannu", "FR Lakki Marwat": "bannu",
    "FR Kohat":                    "bannu", "FR Peshawar": "bannu",
    "Dera Ismail Khan":            "dik", "Tank": "dik", "South Waziristan": "dik",
    "FR Dera Ismail Khan":         "dik", "FR Tank": "dik",
}

PROVINCES = [
    ("chitral",  "CHITRAL",              "Khowar belt · 0.5 Mn · hydel & tourism"),
    ("malakand", "MALAKAND",             "Ex-state · 10.0 Mn · hydel, gems, tourism"),
    ("hazara",   "HAZARA",               "Hindko belt · 6.2 Mn · industry & tourism"),
    ("central",  "CENTRAL KP",           "Peshawar + Kohat · 17.6 Mn · industry & gas"),
    ("bannu",    "BANNU + KARAK",        "Wazir belt · 4.3 Mn · oil, gas, farming"),
    ("dik",      "D.I. KHAN",            "Saraiki–Pashto · 3.2 Mn · CRBC farmland"),
]

# Short label used on small maps
SHORT = {
    "Chitral": "Chitral", "Upper Dir": "U. Dir", "Lower Dir": "L. Dir", "Swat": "Swat",
    "Shangla": "Shangla", "Buner": "Buner", "Malakand PA": "Malakand", "Bajaur": "Bajaur",
    "Mohmand": "Mohmand", "Abbottabad": "Atd", "Haripur": "Haripur", "Mansehra": "Mansehra",
    "Batagram": "Batagram", "Tor Ghar": "Tgr", "Kohistan": "Kohistan",
    "Peshawar": "Peshawar", "Charsadda": "Charsadda", "Nowshera": "Nowshera",
    "Mardan": "Mardan", "Swabi": "Swabi", "Khyber": "Khyber", "Kohat": "Kohat",
    "Hangu": "Hangu", "Orakzai": "Orakzai", "Kurram": "Kurram", "Bannu": "Bannu",
    "Lakki Marwat": "Lakki", "Karak": "Karak", "North Waziristan": "N. Waziristan",
    "Dera Ismail Khan": "D.I. Khan", "Tank": "Tank",
    "South Waziristan": "S. Waziristan",
}

# ---------------------------------------------------------------- district data
# Pop Mn, literacy %, threat tier, economy, legacy. Source: PBS Census 2023 and
# Three-Lens deck district matrix (Chitral U+L and SWD U+L combined).
DISTRICTS = {
    "Chitral":            (0.52, 69, 3, "Hydel / tourism", "PATA"),
    "Upper Dir":          (1.08, 47, 2, "Hydel / tourism", "PATA"),
    "Lower Dir":          (1.65, 57, 2, "Agriculture",     "PATA"),
    "Swat":               (2.69, 48, 3, "Hydel / tourism", "PATA"),
    "Shangla":            (0.89, 34, 3, "Hydel / tourism", "PATA"),
    "Buner":              (1.02, 44, 3, "Agriculture",     "PATA"),
    "Malakand PA":        (0.83, 62, 3, "Agriculture",     "PATA"),
    "Bajaur":             (1.29, 26, 1, "Border trade",    "FATA"),
    "Mohmand":            (0.55, 31, 2, "Border trade",    "FATA"),
    "Abbottabad":         (1.42, 77, 4, "Industry",        "Settled"),
    "Haripur":            (1.17, 75, 4, "Industry",        "Settled"),
    "Mansehra":           (1.80, 64, 4, "Industry",        "Settled"),
    "Batagram":           (0.55, 39, 3, "Hydel / tourism", "Settled"),
    "Tor Ghar":           (0.20, 30, 3, "Hydel / tourism", "PATA"),
    "Kohistan":           (1.04, 20, 3, "Hydel / tourism", "PATA"),  # U+L+Kolai Palas
    "Peshawar":           (4.76, 53, 2, "Industry",        "Settled"),
    "Charsadda":          (1.84, 54, 3, "Industry",        "Settled"),
    "Nowshera":           (1.74, 57, 3, "Industry",        "Settled"),
    "Mardan":             (2.74, 56, 3, "Industry",        "Settled"),
    "Swabi":              (1.89, 58, 4, "Industry",        "Settled"),
    "Khyber":             (1.15, 38, 1, "Border trade",    "FATA"),
    "Kohat":              (1.23, 59, 2, "Oil & gas",       "Settled"),
    "Karak":              (0.82, 65, 2, "Oil & gas",       "Settled"),
    "Hangu":              (0.53, 43, 2, "Oil & gas",       "Settled"),
    "Orakzai":            (0.39, 34, 2, "Border trade",    "FATA"),
    "Kurram":             (0.79, 35, 1, "Border trade",    "FATA"),
    "Bannu":              (1.36, 42, 1, "Irrigated farming", "Settled"),
    "Lakki Marwat":       (1.04, 48, 1, "Oil & gas",       "Settled"),
    "North Waziristan":   (0.69, 33, 1, "Border trade",    "FATA"),
    "Dera Ismail Khan":   (1.83, 47, 1, "Irrigated farming", "Settled"),
    "Tank":               (0.47, 41, 1, "Irrigated farming", "Settled"),
    "South Waziristan":   (0.89, 32, 1, "Border trade",    "FATA"),
}

# Sub-district pieces. Each plan carves a parent district into the 2021 districts;
# the last entry named "rest" takes whatever remains. Cutters are lon/lat boxes.
def _box(x0, y0, x1, y1):
    return sg.Polygon([(x0, y0), (x0, y1), (x1, y1), (x1, y0)])


SPLIT_PLAN = {
    "Chitral": [
        ("Upper Chitral", _box(68, 35.86, 76, 38), "Chitral"),
        ("Lower Chitral", "rest", "Chitral"),
    ],
    "Kohistan": [
        ("Kolai Palas", _box(73.02, 34, 76, 37), "Kolai Palas"),
        ("Upper Kohistan", _box(68, 35.42, 76, 37), "U. Kohistan"),
        ("Lower Kohistan", "rest", "L. Kohistan"),
    ],
    "South Waziristan": [
        ("Upper SWD", _box(68, 32.18, 76, 34), "Upper SWD"),
        ("Lower SWD", "rest", "Lower SWD"),
    ],
}

SPLITS = {name: (parent, cutter, label)
          for parent, plan in SPLIT_PLAN.items()
          for name, cutter, label in plan}

# ---------------------------------------------------------------- corridors
# Six west->east corridors named in the Three-Lens paper.
CORRIDORS = [
    ("Kunar–Dir axis",        ["Bajaur", "Lower Dir", "Malakand PA", "Mardan"], "#8C2F39"),
    ("Tirah–Peshawar rim",    ["Khyber", "Orakzai", "Hangu", "Peshawar"], "#8C2F39"),
    ("Kurram sectarian belt", ["Kurram", "Hangu", "Kohat"], "#8C2F39"),
    ("NWD–Bannu axis",        ["North Waziristan", "Bannu", "Lakki Marwat"], "#8C2F39"),
    ("Gomal corridor",        ["South Waziristan", "Tank", "Dera Ismail Khan"], "#8C2F39"),
    ("KKH / CPEC spine",      ["Kohistan", "Mansehra", "Haripur"], "#1F4E79"),
]

TIER_COLOURS = {1: "#B03A2E", 2: "#D68910", 3: "#C9B037", 4: "#2D6A4F"}
TIER_NAMES = {1: "Tier 1 – Hostile", 2: "Tier 2 – Contested", 3: "Tier 3 – Fragile", 4: "Tier 4 – Stable"}
LITERACY_BANDS = [(0, 30, "#8C2F39"), (30, 45, "#C0662F"), (45, 60, "#C9B037"), (60, 101, "#2D6A4F")]

PROVINCE_COLOURS = {
    "chitral":  "#9B72AA",
    "malakand": "#5B8C5A",
    "hazara":   "#7FA88B",
    "central":  "#D9A441",
    "bannu":    "#8FA9C4",
    "dik":      "#C57B7B",
}

LEGACY_FILL = {"Settled": "#E8E4DA", "PATA": "#CBD8C4", "FATA": "#D8C9B8"}


# ---------------------------------------------------------------- builder
def _load():
    raw = json.loads((ASSETS / "districts_ocha.geojson").read_text())
    feats = {}
    for f in raw["features"]:
        if f["properties"]["ADM1_EN"] != "Khyber Pakhtunkhwa":
            continue
        feats[f["properties"]["ADM2_EN"]] = sg.shape(f["geometry"])
    return feats


def build():
    """Return list of dicts: id, name, label, province, geom, centroid, data."""
    feats = _load()
    out = []
    for parent, poly in feats.items():
        plan = SPLIT_PLAN.get(parent)
        if not plan:
            out.append({"id": parent, "name": parent, "label": SHORT.get(parent, parent),
                        "parent": parent, "geom": poly})
            continue
        rest = poly
        for name, cutter, label in plan:
            if cutter == "rest":
                piece, rest = rest, sg.GeometryCollection()
            else:
                piece, rest = rest.intersection(cutter), rest.difference(cutter)
            if piece.is_empty:
                continue
            out.append({"id": name, "name": parent, "label": label,
                        "parent": parent, "geom": piece})
    # merge FR polygons into their host district where a parent exists
    fr_host = {"FR Bannu": "Bannu", "FR Lakki Marwat": "Lakki Marwat", "FR Kohat": "Kohat",
               "FR Peshawar": "Peshawar", "FR Tank": "Tank",
               "FR Dera Ismail Khan": "Dera Ismail Khan"}
    merged = {}
    for rec in out:
        if rec["id"] in fr_host:
            host = fr_host[rec["id"]]
            merged.setdefault(host, []).append(rec["geom"])
            continue
        merged.setdefault(rec["id"], []).append(rec["geom"])
    records = []
    for rid, geoms in merged.items():
        geom = so.unary_union(geoms)
        parent = next((r["parent"] for r in out if r["id"] == rid), rid)
        data = DISTRICTS.get(rid) or DISTRICTS.get(parent)
        records.append({
            "id": rid,
            "parent": parent,
            "label": SHORT.get(parent, parent) if rid.endswith("(rest)") else
                     (SPLITS[rid][2] if rid in SPLITS else SHORT.get(parent, parent)),
            "geom": geom,
            "province": SIX.get(parent, "central"),
            "data": data,
        })
    return records


RECORDS = build()


def province_geom(pid):
    return so.unary_union([r["geom"] for r in RECORDS if r["province"] == pid])


def district_geom(did):
    return so.unary_union([r["geom"] for r in RECORDS if r["parent"] == did])


def bounds(geoms=None):
    geoms = geoms or [r["geom"] for r in RECORDS]
    minx = min(g.bounds[0] for g in geoms)
    miny = min(g.bounds[1] for g in geoms)
    maxx = max(g.bounds[2] for g in geoms)
    maxy = max(g.bounds[3] for g in geoms)
    return minx, miny, maxx, maxy


LAT_COS = 0.829  # cos(34 N)


def make_projection(box, inset=0.0):
    """Return (tx, ty) projectors that fit KP into `box` with a latitude correction."""
    x, y, w, h = box
    minx, miny, maxx, maxy = bounds()
    span_x = (maxx - minx) * LAT_COS
    span_y = maxy - miny
    scale = min(w / span_x, h / span_y) * (1 - inset)
    ox = x + (w - span_x * scale) / 2
    oy = y + (h - span_y * scale) / 2

    def tx(lon):
        return ox + (lon - minx) * LAT_COS * scale

    def ty(lat):
        return oy + (maxy - lat) * scale

    return tx, ty, scale


def project(geom, box, inset=0.0):
    """Project lon/lat geometry into a box (x,y,w,h) with equal-aspect fit.

    Returns list of rings (each a list of (x, y) in points), outer + holes.
    """
    tx_f, ty_f, scale = make_projection(box, inset)

    def tx(pt):
        return (tx_f(pt[0]), ty_f(pt[1]))

    polys = []
    gs = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    for g in gs:
        if g.is_empty:
            continue
        rings = [([tx(p) for p in g.exterior.coords], True)]
        for hole in g.interiors:
            rings.append(([tx(p) for p in hole.coords], False))
        polys.append(rings)
    return polys, scale


def centre(geom):
    c = geom.representative_point()
    return c.x, c.y


if __name__ == "__main__":
    print(len(RECORDS), "mapped records")
    for r in RECORDS:
        print(f"  {r['id']:<24} {r['province']:<9} {r['geom'].area:8.4f}  {r['label']}")
    for pid, _n, _s in PROVINCES:
        g = province_geom(pid)
        print(pid, round(g.area, 3), g.is_valid)
