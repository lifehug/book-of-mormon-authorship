"""BOM-107: chiasm rates, and mirror order against plain order, for the book and the comparisons.

Groups are drawn as ranges across their books (thin line 5th to 97.5th percentile, thick bar
25th to 75th, tick at the median); single texts as dots. Window 40 words a side, three levels
or more. Numbers come from data/lab/reruns/chiasmus/result.json (python -m lab.chiasmus run).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/chiasmus/result.json")
GROUP, BOOK, BIBLE = "var(--neutral)", "var(--s3)", "var(--s1)"
GROUPS = [
    ("library", "Library books, 1650-1830"),
    ("translations", "Translations"),
    ("bible_style", "Bible-style books"),
    ("joseph_smith", "Joseph Smith's other texts"),
]
SINGLES = [
    ("king_james_all", "King James Bible", BIBLE),
    ("book_of_mormon", "Book of Mormon", BOOK),
    ("book_of_mormon_without_quoted_chapters", "without its Bible chapters", BOOK),
]


def _panel(res: dict, title: str, qkey: str, key: str, lo: float, hi: float, ticks, ref=None):
    x0, x1, rh, top = 230, 620, 22, 26
    rows = len(GROUPS) + len(SINGLES)
    h = top + rows * rh + 34

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (v - lo) / (hi - lo)

    out = [f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="{title}">']
    out.append(f'<text x="0" y="14" font-weight="700">{title}</text>')
    y = top
    if ref is not None:
        out.append(
            f'<line x1="{x(ref):.1f}" x2="{x(ref):.1f}" y1="{top - 4}" y2="{top + rows * rh}" '
            'stroke="var(--text)" stroke-dasharray="3 3"/>'
        )
    for g, label in GROUPS:
        d = res["groups"][g]["40"]
        q = d[qkey]
        cy = y + 11
        n = res["groups"][g]["n"]
        out.append(f'<text x="{x0 - 10}" y="{cy + 4}" text-anchor="end">{label} ({n})</text>')
        out.append(
            f'<line x1="{x(q["5"]):.1f}" x2="{x(q["97.5"]):.1f}" y1="{cy}" y2="{cy}" '
            f'stroke="{GROUP}" stroke-width="2"/>'
            f'<rect x="{x(q["25"]):.1f}" y="{cy - 6}" width="{x(q["75"]) - x(q["25"]):.1f}" '
            f'height="12" fill="{GROUP}"><title>{label}: middle half {q["25"]:.2f} to '
            f"{q['75']:.2f}, median {q['50']:.2f}</title></rect>"
            f'<line x1="{x(q["50"]):.1f}" x2="{x(q["50"]):.1f}" y1="{cy - 6}" y2="{cy + 6}" '
            'stroke="var(--text)" stroke-width="2"/>'
        )
        y += rh
    for k, label, col in SINGLES:
        v = res["named"][k]["40"][key]
        cy = y + 11
        out.append(f'<text x="{x0 - 10}" y="{cy + 4}" text-anchor="end">{label}</text>')
        out.append(
            f'<line x1="{x0}" x2="{x1}" y1="{cy}" y2="{cy}" stroke="var(--surface-2)" '
            'stroke-width="8"/>'
            f'<circle cx="{x(v):.1f}" cy="{cy}" r="5" fill="{col}"><title>{label}: '
            f"{v:.2f}</title></circle>"
        )
        y += rh
    base = y + 4
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    for t in ticks:
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{base}" y2="{base + 4}" '
            'stroke="var(--text)"/>'
            f'<text x="{x(t):.1f}" y="{base + 17}" text-anchor="middle" font-size="11">'
            f"{t:g}</text>"
        )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    v = res["verdict"]
    a = _panel(
        res,
        "Chiasms per 10,000 words",
        "rate_quantiles",
        "observed_per_10k",
        15,
        50,
        [20, 25, 30, 35, 40, 45, 50],
    )
    b = _panel(
        res,
        "Mirror order as a multiple of plain order (dashed line: no preference)",
        "ratio_to_parallel_quantiles",
        "ratio_to_parallel",
        0.7,
        1.3,
        [0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3],
        ref=1.0,
    )
    return (
        '<figure class="fig"><h4>Chiasmus in the book and in other books</h4>'
        '<p class="sub">Grey: the spread across each group\'s books (bar: the middle half; line: '
        "5th to 97.5th percentile; tick: median). Dots: single texts.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s1)"></i>King James Bible</span>'
        '<span><i style="background:var(--neutral)"></i>groups of books</span></div>'
        + a
        + b
        + f"<figcaption>The book's rate sits at the {v['percentile_of_rate_in_library']:.0f}th "
        "percentile of the library. A chiasm here is three or more words repeated in mirror order, "
        "within 40 content words each side of a centre (small words such as &#8220;the&#8221; left "
        "out). Plain order is the same repeated words at the same "
        "distances in the order A, B, C, A, B, C. Hover for values.</figcaption></figure>"
    )
