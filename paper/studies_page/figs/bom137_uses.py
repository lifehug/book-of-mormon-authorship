"""BOM-137: what each text's anachronism count is made of, by how the passage uses the item.
Rates per 10,000 words on the same passages as BOM-134 and BOM-136. From the BOM-137 result."""

from __future__ import annotations

import json
from pathlib import Path

USE = Path("data/lab/setting/anachronism_use/result.json")
TEXTS = [  # one row each, in this order
    ("book_of_mormon", "Book of Mormon"),
    ("pistis_sophia_mead_1921", "Pistis Sophia"),
    ("jubilees_charles_1917", "Jubilees"),
    ("twelve_patriarchs_1791", "Twelve Patriarchs"),
    ("enoch_charles_1917", "Enoch (Charles)"),
    ("enoch_laurence_1821", "Enoch (Laurence)"),
    ("hone_apocryphal_nt_1820", "Hone's Apocryphal NT"),
    ("ossian_macpherson", "Ossian (fake)"),
    ("josephus_antiquities_1_11", "Josephus"),
    ("kjv_ot_histories", "King James histories"),
    ("biblical_antiquities_james_1917", "Biblical Antiquities"),
]
PARTS = [  # segment, uses in it, colour
    ("a thing the people have", ("THING",), "var(--s3)"),
    ("a name", ("NAME",), "var(--s1)"),
    ("in a vision, prophecy or heaven", ("VISION",), "var(--s2)"),
    ("quoted, a figure, or a note", ("QUOTED", "FIGURE", "NOTE"), "var(--neutral)"),
]


def _svg(texts: dict) -> str:
    x0, x1, top, rh, hi = 150, 560, 8, 22, 100.0

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v / hi

    h = top + rh * len(TEXTS) + 30
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="For the book, the '
        "pseudepigrapha, Ossian and three histories, anachronisms per 10,000 words split by "
        'how the passage uses each item">'
    ]
    for k, (key, name) in enumerate(TEXTS):
        t = texts[key]
        y = top + k * rh
        per = 1e4 / t["words_scored"]
        bold = ' font-weight="700" fill="var(--text)"' if key == "book_of_mormon" else ""
        out.append(f'<text x="{x0 - 8}" y="{y + 14}" text-anchor="end"{bold}>{name}</text>')
        at = 0.0
        for label, uses, colour in PARTS:
            n = sum(t["uses"].get(u, 0) for u in uses)
            v = n * per
            if n:
                out.append(f'<rect x="{x(at):.1f}" y="{y + 5}" width="{x(at + v) - x(at):.1f}" '
                           f'height="12" fill="{colour}"><title>{name}: {label}, {n} items, '
                           f"{v:.1f} per 10,000 words</title></rect>")  # fmt: skip
            at += v
        out.append(f'<text x="{x(at) + 6:.1f}" y="{y + 14}" fill="var(--text-3)">'
                   f'<tspan font-weight="700" fill="var(--s3)">{t["per_10k"]["things"]:.1f}'
                   f"</tspan> of {at:.1f}</text>")  # fmt: skip
    base = top + rh * len(TEXTS) + 4
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    for v in (0, 20, 40, 60, 80, 100):
        out.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{base}" y2="{base + 4}" '
                   f'stroke="var(--text)"/><text x="{x(v):.1f}" y="{base + 16}" '
                   f'text-anchor="middle">{v}</text>')  # fmt: skip
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    texts = json.loads(USE.read_text())["texts"]
    legend = "".join(f'<span><i style="background:{c}"></i>{lab}</span>' for lab, _, c in PARTS)
    b = texts["book_of_mormon"]["uses"]
    return (
        '<figure class="fig"><h4>What each count is made of</h4>'
        '<p class="sub">Anachronisms per 10,000 words, split by how the passage uses each item. '
        "The number at the end is the things the people have, out of the whole.</p>"
        f'<div class="legend">{legend}</div>'
        + _svg(texts)
        + f"<figcaption>The book's {sum(b.values())} items: {b['THING']} things, "
        f"{b['VISION']} in visions or prophecy, {b['QUOTED']} quoted, {b['NAME']} names, "
        f"{b['FIGURE']} figures of speech. The pseudepigrapha's counts are mostly visions. "
        "Simulated judging by an AI model. Source: data/lab/setting/anachronism_use/result.json."
        "</figcaption></figure>"
    )
