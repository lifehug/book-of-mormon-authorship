"""BOM-102: seven claimed Hebrew constructions, per 10,000 words, the book against four groups."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/translation/result.json")
FEATURES = [
    ("came_to_pass", '"it came to pass"'),
    ("compound_preposition", '"by the hand of", "from before"'),
    ("because_that", '"because that"'),
    ("repeated_possessive", '"his ... and his ... and his"'),
    ("polysyndeton", '"and ... and ... and"'),
    ("of_material", '"rod of iron" (of + material)'),
    ("cognate_accusative", '"dreamed a dream"'),
]
SERIES = [  # (label, colour, radius)
    ("Book of Mormon", "var(--text)", 5.5),
    ("King James Old Testament", "var(--s1)", 4.5),
    ("Highest Bible-style imitation", "var(--s3)", 4.5),
    ("Other translations from Hebrew", "var(--s2)", 4.5),
    ("Ordinary prose, 1780-1830", "var(--neutral)", 4.5),
]


def figure() -> str:
    b = json.loads(RESULT.read_text())["B"]
    x0, x1, top, rh = 220, 620, 22, 30
    lo, hi = -2, 2  # log10 of per 10,000 words: 0.01 to 100

    def x(v: float) -> float:
        v = max(v, 10**lo)
        return x0 + (x1 - x0) * (math.log10(v) - lo) / (hi - lo)

    h = top + rh * len(FEATURES) + 34
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Seven constructions '
        "claimed as Hebraisms, per 10,000 words, in the Book of Mormon, the King James Old "
        'Testament, the highest imitation, other translations from Hebrew and ordinary prose">'
    ]
    for p in range(lo, hi + 1):
        gx = x(10**p)
        out.append(
            f'<line x1="{gx:.1f}" x2="{gx:.1f}" y1="{top - 6}" y2="{top + rh * len(FEATURES)}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{gx:.1f}" y="{top + rh * len(FEATURES) + 16}" text-anchor="middle" '
            f'fill="var(--text-3)">{10**p:g}</text>'
        )
    out.append(
        f'<text x="{(x0 + x1) / 2:.1f}" y="{top + rh * len(FEATURES) + 30}" '
        'text-anchor="middle" fill="var(--text-3)">uses per 10,000 words (log scale)</text>'
    )
    for k, (key, label) in enumerate(FEATURES):
        v = b["verdict"][key]
        c = b["check"][key]
        vals = [v["bom"], c["ot_rate"], v["imitations_max"], v["hebrew_translations"],
                c["prose_rate"]]  # fmt: skip
        y = top + k * rh + 10
        out.append(f'<text x="{x0 - 10}" y="{y + 4}" text-anchor="end">{label}</text>')
        out.append(
            f'<line x1="{x(min(vals)):.1f}" x2="{x(max(vals)):.1f}" y1="{y}" y2="{y}" '
            'stroke="var(--neutral)"/>'
        )
        for (name, colour, r), val in list(zip(SERIES, vals, strict=True))[::-1]:
            out.append(
                f'<circle cx="{x(val):.1f}" cy="{y}" r="{r}" fill="{colour}" '
                f'stroke="var(--surface)" stroke-width="1"><title>{name}: {val:g}</title>'
                "</circle>"
            )
    out.append("</svg>")
    legend = "".join(
        f'<span><i style="background:{colour}"></i>{name}</span>' for name, colour, _ in SERIES
    )
    return (
        '<figure class="fig"><h4>Hebrew turns of phrase, or King James English?</h4>'
        '<p class="sub">Seven constructions claimed as Hebraisms, per 10,000 words. Where the '
        "green dot sits low, translators from Hebrew other than the King James rarely use it."
        "</p>"
        f'<div class="legend">{legend}</div>'
        + "".join(out)
        + "<figcaption>The highest imitation is whichever of ten Bible-style books uses the "
        "construction most, so it differs from row to row. Other translations from Hebrew: nine "
        "books, 1783-1819, pooled. Ordinary prose: 300 books, pooled. Hover a dot for its value. "
        "Source: data/lab/translation/result.json.</figcaption></figure>"
    )
