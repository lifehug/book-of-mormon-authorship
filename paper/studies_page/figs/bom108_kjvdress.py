"""BOM-108: with every list in King James spelling, how far each set of names leans to rendered
Hebrew names that are not in the Bible rather than to King James names."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/names/render.json")
ROWS = (
    ("kjv_held_out_real", "Real King James names (held out)", "var(--s2)"),
    ("book_of_mormon", "Book of Mormon", "var(--s1)"),
    ("kjv_splices", "King James names recombined", "var(--neutral)"),
    ("eri", "The Chronicles of Eri (1822)", "var(--s3)"),
    ("invented_pooled", "Spalding, Swift, Ossian", "var(--s3)"),
    ("book_of_mormon_letters_shuffled", "Book of Mormon, letters shuffled", "var(--neutral)"),
)


def figure() -> str:
    ratio = json.loads(RESULT.read_text())["not_biblical"][
        "ratio_hebrew_not_biblical_over_hebrew_plus_kjv"
    ]
    lab_w, x0, x1, top, gh = 236, 240, 620, 6, 26
    h = top + gh * len(ROWS) + 24

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    bottom = top + gh * len(ROWS)
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="For each set of names, '
        "the share sent to rendered non-biblical Hebrew names out of those sent to either that "
        'list or the King James list, with 95% ranges">'
    ]
    for t in (0, 0.25, 0.5, 0.75, 1):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{x(t):.1f}" y="{bottom + 14}" text-anchor="middle" font-size="11">'
            f"{t:.0%}</text>"
        )
    for k, (key, label, col) in enumerate(ROWS):
        mid, lo, hi = ratio[key]
        y = top + k * gh + gh / 2
        out.append(
            f'<text x="{lab_w - 8}" y="{y + 4:.1f}" text-anchor="end">{label}</text>'
            f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{y:.1f}" y2="{y:.1f}" '
            f'stroke="{col}" stroke-width="3"/>'
            f'<circle cx="{x(mid):.1f}" cy="{y:.1f}" r="5" fill="{col}"/>'
            f'<text x="{x(hi) + 6:.1f}" y="{y + 4:.1f}" font-size="11" '
            f'fill="var(--text-2)">{mid:.0%}</text>'
        )
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>Hebrew not in the Bible, or King James?</h4>'
        '<p class="sub">Every list in King James spelling. Of the names a set sends to either '
        "the King James list or the rendered Hebrew inscription names that are not in the Bible, "
        "the share that goes to the Hebrew.</p>"
        + "".join(out)
        + "<figcaption>Dots are means over 200 draws, lines 95% ranges. From "
        "data/lab/names/render.json.</figcaption></figure>"
    )
