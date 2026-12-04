"""BOM-108: which English-spelled list each set of names looks most like."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/names/result.json")
ROWS = [
    ("book_of_mormon", "Book of Mormon, non-biblical names"),
    ("book_of_mormon_letters_shuffled", "the same, letters shuffled"),
    ("spalding", "Spalding's invented names"),
    ("swift", "Swift's (Gulliver)"),
    ("ossian", "Macpherson's (Ossian)"),
    ("spenser", "Spenser's (Faerie Queene)"),
]
PARTS = [
    (("kjv",), "King James names", "var(--s1)"),
    (("classical",), "classical names", "var(--s2)"),
    (("census_1790",), "1790 census names", "var(--s3)"),
    (("native_places", "treaty_signers"), "Native American names", "var(--neutral)"),
]


def figure() -> str:
    shares = json.loads(RESULT.read_text())["designs"]["english"]["shares"]
    lab_w, x0, x1, top, rh = 266, 270, 620, 6, 32
    h = top + rh * len(ROWS) + 22

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="For each set of names, '
        "the share closest to King James, classical, census or Native American names: the Book "
        "of Mormon's go mostly to King James\">"
    ]
    for k, (key, label) in enumerate(ROWS):
        row = shares[key]
        y = top + k * rh
        weight = ' font-weight="700"' if k == 0 else ""
        out.append(
            f'<text x="{lab_w - 8}" y="{y + 18}" text-anchor="end"{weight}>{label}</text>'
            f'<text x="{lab_w - 8}" y="{y + 29}" text-anchor="end" font-size="10" '
            f'fill="var(--text-3)">{row["names"]} names, {row["share"]["kjv"][0]:.0%} to King '
            "James</text>"
        )
        start = 0.0
        for keys, name, col in PARTS:
            v = sum(row["share"][s][0] for s in keys)
            out.append(
                f'<rect x="{x(start):.1f}" y="{y + 5}" width="{x(start + v) - x(start):.1f}" '
                f'height="20" fill="{col}"><title>{label}: {v:.0%} closest to {name}</title>'
                "</rect>"
            )
            start += v
    bottom = top + rh * len(ROWS)
    for t in (0, 0.5, 1.0):
        out.append(
            f'<text x="{x(t):.1f}" y="{bottom + 14}" text-anchor="middle" font-size="11">'
            f"{t:.0%}</text>"
        )
    out.append("</svg>")
    legend = "".join(f'<span><i style="background:{c}"></i>{n}</span>' for _, n, c in PARTS)
    return (
        '<figure class="fig"><h4>What the names look like, letter by letter</h4>'
        '<p class="sub">Each name is given to the list whose letter patterns it fits best. All '
        "lists here are in English spelling.</p>"
        f'<div class="legend">{legend}</div>' + "".join(out) + "<figcaption>Native American "
        "names: Algonquian and Iroquoian place names and treaty signers, as English writers "
        "spelled them. Shares are the middle of 200 repeats with different training draws. "
        "From data/lab/names/result.json.</figcaption></figure>"
    )
