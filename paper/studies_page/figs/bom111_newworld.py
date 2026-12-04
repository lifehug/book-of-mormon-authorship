"""BOM-111: things found only in the pre-Columbian Americas, per 10,000 words, by group."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/setting/inventory/result.json")

GROUPS = [
    ("mesoamerica", "Mesoamerican native texts and chronicles", "var(--s3)"),
    ("american", "American writing on Indians and antiquities", "var(--s2)"),
    ("near_east", "Bible and Josephus", "var(--s1)"),
]
TICKS = [0, 1, 5, 10, 25, 50]


def _n(v: float) -> str:
    """A rate as printed: two decimals under 1, one above."""
    return "0" if v == 0 else f"{v:.2f}" if v < 1 else f"{v:.1f}"


def _x(v: float, x0: float, bw: float, hi: float) -> float:
    """Square-root scale, so the small values near zero stay readable."""
    return x0 + bw * math.sqrt(v) / math.sqrt(hi)


def _svg(res: dict) -> str:
    nw = res["book_of_mormon"]["new_world_check"]["all_text"]
    x0, bw, rh, top, hi = 290, 250, 30, 8, 50
    rows = [(lab, nw["worlds"][k]["NW"], col) for k, lab, col in GROUPS]
    bottom = top + rh * (len(rows) + 1) + 4
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Things found only in '
        "the Americas before Columbus, per 10,000 words: range across the texts of each group, "
        'and the Book of Mormon">'
    ]
    for k, (lab, r, col) in enumerate(rows):
        y = top + k * rh + 13
        a, b, m = (_x(r[s], x0, bw, hi) for s in ("min", "max", "median"))
        out.append(f'<text x="{x0 - 8}" y="{y + 4}" text-anchor="end">{lab}</text>')
        out.append(
            f'<rect x="{a:.1f}" y="{y - 6}" width="{max(b - a, 2):.1f}" height="12" '
            f'fill="{col}" fill-opacity="0.85"><title>{lab}: {_n(r["min"])} to {_n(r["max"])}'
            "</title></rect>"
            f'<line x1="{m:.1f}" x2="{m:.1f}" y1="{y - 8}" y2="{y + 8}" stroke="var(--text)" '
            'stroke-width="2"/>'
        )
        out.append(
            f'<text x="{b + 6:.1f}" y="{y + 4}" fill="var(--text-2)" font-size="11">'
            f"{_n(r['min'])} to {_n(r['max'])}</text>"
        )
    y = top + len(rows) * rh + 13
    bv = nw["book_per_10k"]["NW"]
    out.append(f'<text x="{x0 - 8}" y="{y + 4}" text-anchor="end" font-weight="700">'
               "Book of Mormon</text>")  # fmt: skip
    out.append(
        f'<circle cx="{_x(bv, x0, bw, hi):.1f}" cy="{y}" r="6" fill="var(--text)"/>'
        f'<text x="{_x(bv, x0, bw, hi) + 12:.1f}" y="{y + 4}" fill="var(--text-2)" '
        f'font-size="11">{bv:g}</text>'
    )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in TICKS:
        tx = _x(t, x0, bw, hi)
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{tx:.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">per 10,000 words (square-root scale)</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    return (
        '<figure class="fig"><h4>Maize, cacao, turkey, jaguar, jade</h4>'
        '<p class="sub">Mentions of things found only in the Americas before Columbus. Bars '
        "span the texts of each group; the black tick is the middle text.</p>"
        + _svg(res)
        + f"<figcaption>{res['lexicon']['origin_tagged']['NW']} New World items on the list. "
        "Whole 1830 text of the Book of Mormon. From the inventory result file "
        "(data/lab/setting/inventory/result.json).</figcaption></figure>"
    )
