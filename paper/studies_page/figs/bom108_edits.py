"""BOM-108: the share of names one letter or one splice away from a King James name."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/names/result.json")
ROWS = [
    ("kjv", "King James names, held out", "var(--s1)"),
    ("book_of_mormon", "Book of Mormon", "var(--s3)"),
    ("classical", "Classical names", "var(--neutral)"),
    ("spalding", "Spalding", "var(--s2)"),
    ("ossian", "Macpherson (Ossian)", "var(--s2)"),
    ("census_1790", "1790 census names", "var(--neutral)"),
    ("spenser", "Spenser", "var(--s2)"),
    ("book_of_mormon_letters_shuffled", "Book of Mormon, letters shuffled", "var(--neutral)"),
    ("swift", "Swift", "var(--s2)"),
]


def figure() -> str:
    rec = json.loads(RESULT.read_text())["recombination"]
    lab_w, x0, x1, top, rh = 216, 220, 600, 6, 24
    h = top + rh * len(ROWS) + 22

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of names one '
        "changed letter or one splice away from a King James name, for the Book of Mormon, "
        'invented names and real lists">'
    ]
    bottom = top + rh * len(ROWS)
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{x(t):.1f}" y="{bottom + 14}" text-anchor="middle" font-size="11">'
            f"{t:.0%}</text>"
        )
    for k, (key, label, col) in enumerate(ROWS):
        mid, lo, hi = rec[key]["either"]
        y = top + k * rh
        out.append(
            f'<text x="{lab_w - 8}" y="{y + 16}" text-anchor="end">{label}</text>'
            f'<rect x="{x0}" y="{y + 5}" width="{max(x(mid) - x0, 1):.1f}" height="14" '
            f'fill="{col}"/>'
            f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{y + 12}" y2="{y + 12}" '
            'stroke="var(--text)"/>'
            f'<text x="{max(x(hi), x(mid)) + 6:.1f}" y="{y + 16}" font-size="11" '
            f'fill="var(--text-2)">{mid:.0%}</text>'
        )
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>Names a step away from the Bible</h4>'
        '<p class="sub">The share of each set\'s names that are one changed letter, or one '
        "splice of two names, away from a King James name (Nephi, Lehi and Laban are).</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s2)"></i>names other authors invented</span>'
        '<span><i style="background:var(--s1)"></i>real King James names, for scale</span>'
        '<span><i style="background:var(--neutral)"></i>other real lists, and the shuffled '
        "control</span></div>" + "".join(out) + "<figcaption>Black lines are 95% ranges. "
        "From data/lab/names/result.json.</figcaption></figure>"
    )
