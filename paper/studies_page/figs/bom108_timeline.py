"""BOM-108: a timeline of the name lists beside the Book of Mormon's own story dates.

Every date is read from data/lab/names/dates.json (written by ``python -m lab.names dates``),
which records each one's source:
- Middle Kingdom Egyptian list (PNM): PNM's scope (11th-17th Dynasties) in years from Shaw's
  Oxford History of Ancient Egypt chronology.
- Late Period Egyptian list: Trismegistos People records kept for the list, per century BC.
- Hebrew inscription names: DAHPN's own attestation dates, names per century BC.
- Piye: his Trismegistos record (TM person 87037). Herihor: the TLA Late Egyptian sentence that
  names him, its earliest date.
- King James Bible 1611; the 1820s; the book's story dates as the 1830 text states them, each
  wording checked in the text. The Jaredites have no date in the book and are left off.
"""

from __future__ import annotations

import json
from pathlib import Path

DATES = Path("data/lab/names/dates.json")
# The axis is broken: 2100 BC to AD 500, then 1590 to 1840.
A0, A1, YA0, YA1 = 14, 528, -2100, 500
B0, B1, YB0, YB1 = 556, 628, 1590, 1840
LANE, TOP = 54, 8


def _x(year: float) -> float:
    """Signed year (BC negative) to x."""
    if year <= YA1:
        return A0 + (A1 - A0) * (year - YA0) / (YA1 - YA0)
    return B0 + (B1 - B0) * (year - YB0) / (YB1 - YB0)


def _label(y: float, text: str, sub: str = "") -> str:
    s = f'<text x="{A0}" y="{y:.1f}" font-weight="700" fill="var(--text)">{text}</text>'
    if sub:
        s += f'<text x="{A0}" y="{y + 13:.1f}" font-size="10.5" fill="var(--text-3)">{sub}</text>'
    return s


def _bars(per: dict[str, int], base: float, col: str, what: str) -> str:
    """One bar per century BC, height by count, scaled to the list's own largest century."""
    top = max(per.values())
    out = []
    for c, n in per.items():
        c = int(c)
        x0, x1 = _x(-c * 100), _x(-(c - 1) * 100)
        h = max(2.0, 18 * n / top)
        out.append(
            f'<rect x="{x0 + 1:.1f}" y="{base - h:.1f}" width="{x1 - x0 - 2:.1f}" '
            f'height="{h:.1f}" rx="2" fill="{col}"><title>{c}th century BC: {n:,} {what}'
            "</title></rect>"
        )
    return "".join(out)


def figure() -> str:
    d = json.loads(DATES.read_text())
    fx = d["fixed"]
    heb, late, her = d["hebrew_inscriptions"], d["late_period"], d["herihor"]
    piye = late["piye"]
    story = {s["key"]: s for s in d["story"]}
    lehi = -story["lehi_leaves"]["year"]
    end = story["record_sealed"]["year"]
    lanes = 5
    bottom = TOP + LANE * lanes
    out = [
        f'<svg viewBox="0 0 640 {bottom + 34}" width="100%" role="img" aria-label="Timeline: '
        "the Middle Kingdom Egyptian names are a thousand years before Lehi; the Late Period "
        "Egyptian names and the Hebrew inscription names cluster in the centuries around 600 "
        'BC, where the Book of Mormon story begins; the King James Bible is 1611">'
    ]
    # Lehi's departure as a guide through every lane
    out.append(
        f'<line x1="{_x(lehi):.1f}" x2="{_x(lehi):.1f}" y1="{TOP}" y2="{bottom}" '
        'stroke="var(--s1)" stroke-dasharray="3 3"/>'
    )
    # lane 1: Middle Kingdom
    y = TOP
    mk = fx["middle_kingdom"]
    out.append(_label(y + 12, "Egyptian names, Middle Kingdom list", "PNM"))
    out.append(
        f'<rect x="{_x(-mk["from_bc"]):.1f}" y="{y + 32}" '
        f'width="{_x(-mk["to_bc"]) - _x(-mk["from_bc"]):.1f}" height="12" rx="2" '
        f'fill="var(--s3)" opacity=".45"><title>{mk["label"]}, about {mk["from_bc"]} to '
        f"{mk['to_bc']} BC</title></rect>"
    )
    # lane 2: Late Period, per century
    y += LANE
    lo, hi = late["window_bc_centuries"]
    out.append(
        _label(
            y + 12,
            "Egyptian names, Late Period list",
            f"Trismegistos, {hi}th to {lo}th century BC",
        )
    )
    out.append(_bars(late["persons_per_century_bc"], y + 46, "var(--s3)", "people"))
    # lane 3: Nibley's pairs
    y += LANE
    out.append(_label(y + 12, "Nibley's Egyptian names"))
    hx = _x(her["date_not_before"])
    out.append(
        f"<g><title>Herihor, beside Korihor: {her['century_bc']}th century BC</title>"
        f'<circle cx="{hx:.1f}" cy="{y + 38}" r="5" fill="var(--s3)" stroke="var(--surface)" '
        'stroke-width="2"/></g>'
        f'<text x="{hx - 9:.1f}" y="{y + 42}" text-anchor="end" font-size="11">Herihor '
        f"({her['century_bc']}th c.)</text>"
    )
    c0, c1 = max(piye["centuries_bc"]), min(piye["centuries_bc"])
    px0, px1 = _x(-c0 * 100), _x(-(c1 - 1) * 100)
    out.append(
        f"<g><title>{piye['name']}, beside Paanchi: TM date {piye['tm_date']}</title>"
        f'<rect x="{px0:.1f}" y="{y + 33}" width="{px1 - px0:.1f}" height="10" rx="2" '
        'fill="var(--s3)"/></g>'
        f'<text x="{px1 + 6:.1f}" y="{y + 42}" font-size="11">Piye ({c0}th–{c1}th c.)</text>'
    )
    # lane 4: Hebrew inscriptions
    y += LANE
    out.append(
        _label(y + 12, "Hebrew inscription names", f"DAHPN, {heb['names_dated']:,} dated names")
    )
    out.append(_bars(heb["names_per_century_bc"], y + 46, "var(--s2)", "names"))
    # lane 5: the book's story, and the English Bible and the 1820s
    y += LANE
    out.append(_label(y + 12, "The Book of Mormon's story", "as the book dates it"))
    ly = y + 38
    out.append(
        f'<line x1="{_x(lehi):.1f}" x2="{_x(end):.1f}" y1="{ly}" y2="{ly}" '
        'stroke="var(--s1)" stroke-width="4" stroke-linecap="round"/>'
        f'<circle cx="{_x(lehi):.1f}" cy="{ly}" r="5" fill="var(--s1)"/>'
        f'<circle cx="{_x(end):.1f}" cy="{ly}" r="5" fill="var(--s1)"/>'
        f'<text x="{_x(lehi) - 9:.1f}" y="{ly + 4}" text-anchor="end" font-size="11">'
        f"Lehi leaves Jerusalem, {-lehi} BC</text>"
        f'<text x="{_x(end) - 9:.1f}" y="{ly - 9}" text-anchor="end" font-size="11">'
        f"ends after AD {end}</text>"
    )
    kx = _x(fx["kjv"]["year_ad"])
    e0, e1 = fx["eighteen_twenties"]["from_ad"], fx["eighteen_twenties"]["to_ad"]
    top_e = TOP + LANE * 3 + 22
    out.append(
        f'<line x1="{kx:.1f}" x2="{kx:.1f}" y1="{top_e}" y2="{ly + 6}" '
        'stroke="var(--text-3)" stroke-width="2"><title>King James Bible, '
        f"{fx['kjv']['year_ad']}</title></line>"
        f'<text x="{kx:.1f}" y="{top_e - 6}" text-anchor="middle" font-size="11">'
        f"KJV {fx['kjv']['year_ad']}</text>"
        f'<rect x="{_x(e0):.1f}" y="{top_e}" width="{max(3.0, _x(e1) - _x(e0)):.1f}" '
        f'height="{ly + 6 - top_e}" fill="var(--text-3)" rx="1">'
        f"<title>{fx['eighteen_twenties']['label']}</title></rect>"
        f'<text x="{_x(e0):.1f}" y="{top_e - 6}" text-anchor="middle" font-size="11">'
        "1820s</text>"
    )
    # axis, with a break
    for t, lab in ((-2000, "2000 BC"), (-1500, "1500"), (-1000, "1000"), (-500, "500 BC"),
                   (1, "AD 1"), (400, "AD 400"), (1600, "1600"), (1800, "1800")):  # fmt: skip
        out.append(
            f'<line x1="{_x(t):.1f}" x2="{_x(t):.1f}" y1="{bottom + 6}" y2="{bottom + 10}" '
            'stroke="var(--text-3)"/>'
            f'<text x="{_x(t):.1f}" y="{bottom + 23}" text-anchor="middle" font-size="11">'
            f"{lab}</text>"
        )
    out.append(
        f'<line x1="{A0}" x2="{A1}" y1="{bottom + 6}" y2="{bottom + 6}" stroke="var(--text-3)"/>'
        f'<line x1="{B0}" x2="{B1}" y1="{bottom + 6}" y2="{bottom + 6}" stroke="var(--text-3)"/>'
        f'<text x="{(A1 + B0) / 2:.1f}" y="{bottom + 10}" text-anchor="middle" '
        'fill="var(--text-3)">//</text>'
    )
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>When the names were in use</h4>'
        '<p class="sub">The name lists by date, beside the Book of Mormon\'s story as the book '
        "dates it. The dashed line is Lehi leaving Jerusalem. Bars are people or names recorded "
        "in each century, scaled within each list.</p>" + "".join(out) + "<figcaption>The "
        "Jaredites are left off: the book gives them no date. The story's dates are the book's "
        "own: the Messiah comes six hundred years after Lehi left Jerusalem, and the last "
        "writer seals the record more than 420 years after that sign. Herihor's date is the "
        "earliest date of the Late Egyptian text that names him (Thesaurus Linguae Aegyptiae); "
        "Piye's is his Trismegistos record; the Middle Kingdom span is the period PNM covers, "
        "in Shaw's chronology. The axis is broken between AD 500 and 1590. From "
        "data/lab/names/dates.json.</figcaption></figure>"
    )
