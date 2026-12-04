"""BOM-111: Kirchhoff's typically Mesoamerican things (his group I), per 10,000 words, by group."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/setting/inventory/result_more.json")

GROUPS = [
    ("mesoamerica_native", "Native Mesoamerican texts", "var(--s3)"),
    ("mesoamerica_chronicle", "Spanish chronicles", "var(--s3)"),
    ("american", "American writing on Indians", "var(--s2)"),
    ("near_east", "Bible and Josephus", "var(--s1)"),
]
TICKS = [0, 1, 5, 10, 20]


def _n(v: float) -> str:
    return "0" if v == 0 else f"{v:.2f}" if v < 1 else f"{v:.1f}"


def _x(v: float, x0: float, bw: float, hi: float) -> float:
    """Square-root scale, so the small values near zero stay readable."""
    return x0 + bw * math.sqrt(v) / math.sqrt(hi)


def _svg(block: dict) -> str:
    x0, bw, rh, top, hi = 260, 280, 30, 8, 20
    by = block["group_I_by_world"]
    rows = [(lab, by[k], col) for k, lab, col in GROUPS]
    points = [
        ("Landa (Gates 1937)", block["group_rates"]["landa_gates_1937"]["group_I_per_10k"]),
        ("Book of Mormon", block["group_rates"]["book_of_mormon/all_text"]["group_I_per_10k"]),
    ]
    bottom = top + rh * (len(rows) + len(points)) + 4
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Kirchhoff group I '
        "things per 10,000 words: range across the texts of each group, Landa, and the Book of "
        'Mormon">'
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
            f'<text x="{b + 6:.1f}" y="{y + 4}" fill="var(--text-2)" font-size="11">'
            f"{_n(r['min'])} to {_n(r['max'])}</text>"
        )
    for j, (lab, v) in enumerate(points):
        y = top + (len(rows) + j) * rh + 13
        cx = _x(v, x0, bw, hi)
        weight = ' font-weight="700"' if j == 1 else ""
        out.append(
            f'<text x="{x0 - 8}" y="{y + 4}" text-anchor="end"{weight}>{lab}</text>'
            f'<circle cx="{cx:.1f}" cy="{y}" r="6" fill="var(--text)"/>'
            f'<text x="{cx + 12:.1f}" y="{y + 4}" fill="var(--text-2)" font-size="11">'
            f"{_n(v)}</text>"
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
    block = res["kirchhoff"]["union"]
    n_i = sum(1 for it in res["kirchhoff"]["items"] if it["group"] == "I")
    return (
        '<figure class="fig"><h4>Kirchhoff\'s Mesoamerican things</h4>'
        '<p class="sub">Mentions of the things Kirchhoff (1943) lists as typically '
        "Mesoamerican. Bars span the texts of each group; the black tick is the middle text.</p>"
        + _svg(block)
        + f"<figcaption>{n_i} things from Kirchhoff's first group, named in English by two "
        "models reading blind (simulated judging by an AI model). Whole 1830 text of the Book "
        "of Mormon. From data/lab/setting/inventory/result_more.json.</figcaption></figure>"
    )
