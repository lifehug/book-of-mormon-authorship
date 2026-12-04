"""BOM-125: the Book of Mormon against 23 dictated or "received" books, six measures.

Each row is one measure on its own scale. Grey dots: the 23 received books. Magenta: the Book of
Mormon. Shaded band: the middle 90 percent of 150 ordinary library books of 1790 to 1830.
All per 20,000-word stretch. Numbers come from data/lab/reruns/dictated_texts/result.json
(python -m lab.dictated run).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/dictated_texts/result.json")
MEASURES = [
    ("types_20000", "Different words", "{:,.0f}"),
    ("sentence_len", "Words per sentence", "{:.1f}"),
    ("fk_grade", "School grade to read it", "{:.1f}"),
    ("names_all", "Names", "{:.0f}"),
    ("kjv_share", "In King James phrases", "{:.0%}"),
    ("callbacks", "Repeats its own phrases", "{:.1%}"),
]
LABELS = {
    "milton_paradise_lost": "Milton, Paradise Lost",
    "james_ambassadors": "Henry James, The Ambassadors",
    "james_golden_bowl": "Henry James, The Golden Bowl",
    "james_wings_of_the_dove": "Henry James, The Wings of the Dove",
    "scott_bride_of_lammermoor": "Scott, The Bride of Lammermoor",
    "davis_principles_of_nature": "A. J. Davis, Principles of Nature",
    "oahspe_vol1": "Oahspe, volume 1",
    "stainton_moses_spirit_teachings": "Stainton Moses, Spirit Teachings",
    "patience_worth_sorry_tale": "Patience Worth, The Sorry Tale",
    "patience_worth_hope_trueblood": "Patience Worth, Hope Trueblood",
    "horn_strange_visitors": "Horn, Strange Visitors",
    "levi_aquarian_gospel": "Levi, The Aquarian Gospel",
    "swedenborg_heaven_and_hell": "Swedenborg, Heaven and Hell",
    "swedenborg_divine_love_wisdom": "Swedenborg, Divine Love and Wisdom",
    "swedenborg_divine_providence": "Swedenborg, Divine Providence",
    "swedenborg_conjugial_love": "Swedenborg, Conjugial Love",
    "swedenborg_earths_in_the_universe": "Swedenborg, Earths in the Universe",
    "eddy_science_and_health": "Eddy, Science and Health",
    "koran_sale": "The Koran, Sale's English",
    "southcott_works": "Southcott, works",
    "southcott_true_explanation": "Southcott, True Explanation",
    "wroe_private_communications": "Wroe, Private Communications",
    "brothers_revealed_knowledge": "Brothers, Revealed Knowledge",
}


def figure() -> str:
    res = json.loads(RESULT.read_text())
    s = res["sizes"]["20000"]
    book = s["book"]["mean"]
    rec = s["received"]
    pos = s["positions"]
    x0, x1, rh, top = 190, 560, 40, 6
    h = top + rh * len(MEASURES) + 6
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Six measures: the Book '
        'of Mormon against 23 dictated or received books and ordinary library books">'
    ]
    y = top
    for key, label, fmt in MEASURES:
        vals = {k: v["mean"][key] for k, v in rec.items()}
        p5, _, p95 = pos[key]["library_p5_p50_p95"]
        lo = min([*vals.values(), book[key], p5])
        hi = max([*vals.values(), book[key], p95])
        pad = (hi - lo) * 0.04
        lo, hi = lo - pad, hi + pad

        def x(v: float, lo: float = lo, hi: float = hi) -> float:
            return x0 + (x1 - x0) * (v - lo) / (hi - lo)

        cy = y + 18
        out.append(f'<text x="{x0 - 12}" y="{cy + 4}" text-anchor="end">{label}</text>')
        out.append(
            f'<rect x="{x(p5):.1f}" y="{cy - 9}" width="{x(p95) - x(p5):.1f}" height="18" '
            f'fill="var(--surface-2)"><title>Library books, middle 90 percent: '
            f"{fmt.format(p5)} to {fmt.format(p95)}</title></rect>"
            f'<line x1="{x0}" x2="{x1}" y1="{cy}" y2="{cy}" stroke="var(--neutral)"/>'
        )
        for k, v in vals.items():
            name = LABELS.get(k, k.replace("_", " "))
            out.append(
                f'<circle cx="{x(v):.1f}" cy="{cy}" r="4" fill="var(--neutral)" '
                f'stroke="var(--text-3)" stroke-width="0.5"><title>{name}: {fmt.format(v)}'
                "</title></circle>"
            )
        b = book[key]
        out.append(
            f'<circle cx="{x(b):.1f}" cy="{cy}" r="6" fill="var(--s3)"><title>Book of Mormon: '
            f"{fmt.format(b)}</title></circle>"
            f'<text x="{x1 + 10}" y="{cy + 4}" fill="var(--s3)" font-weight="700">'
            f"{fmt.format(b)}</text>"
        )
        y += rh
    out.append("</svg>")
    v = res["verdict"]
    return (
        '<figure class="fig"><h4>The Book of Mormon among dictated and "received" books</h4>'
        '<p class="sub">Each row is one measure, on its own scale, per 20,000-word stretch. '
        "Magenta: the Book of Mormon (its value at right). Grey dots: the "
        f"{v['n_received_scored']} received books. Shaded: the middle 90 percent of ordinary "
        "library books.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--neutral)"></i>dictated or received books</span>'
        '<span><i style="background:var(--surface-2)"></i>ordinary library books, 1790-1830'
        "</span></div>"
        + "".join(out)
        + "<figcaption>Book of Mormon: 1830 text. The sentence and grade measures read the 1830 "
        "printer's punctuation. Hover a dot for its book.</figcaption></figure>"
    )
