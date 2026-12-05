"""BOM-125: the Book of Mormon against the twelve of Hales's own sixteen texts that could be had.

Each row is one measure on its own scale, per 20,000-word stretch. Grey dots: Hales's texts.
Magenta: the Book of Mormon (1830 text). Green, on the sentence and grade rows: the same book in
the 1920 edition's punctuation. Blue: A Course in Miracles (Urtext, Volumes I to IV), added
2026-12-05. Numbers come from data/lab/reruns/dictated_texts/result_more.json
(python -m lab.dictated run-more) and result_acim.json (python -m lab.dictated run-acim).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/dictated_texts/result_more.json")
ACIM = Path("data/lab/reruns/dictated_texts/result_acim.json")
MEASURES = [
    ("types_20000", "Different words", "{:,.0f}"),
    ("sentence_len", "Words per sentence", "{:.1f}"),
    ("fk_grade", "School grade to read it", "{:.1f}"),
    ("names_all", "Names", "{:.0f}"),
    ("kjv_share", "In King James phrases", "{:.0%}"),
    ("callbacks", "Repeats its own phrases", "{:.1%}"),
]
LABELS = {
    "lorber_great_gospel_of_john": "Lorber, Great Gospel of John, vol. 1 (a translation)",
    "davis_principles_of_nature": "Davis, Principles of Nature",
    "newbrough_oahspe": "Oahspe, the whole book",
    "moses_spirit_identity": "Stainton Moses, Spirit-Identity",
    "dowling_aquarian_gospel": "Dowling, The Aquarian Gospel",
    "kingsford_clothed_with_the_sun": "Kingsford, Clothed with the Sun",
    "flournoy_india_to_mars": "Flournoy, From India to the Planet Mars",
    "oliver_dweller_on_two_planets": "Oliver, A Dweller on Two Planets",
    "benner_impersonal_life": "Benner, The Impersonal Life",
    "curran_sorry_tale": "Curran (Patience Worth), The Sorry Tale",
    "urantia_book": "The Urantia Book",
    "cummins_scripts_of_cleophas": "Cummins, The Scripts of Cleophas",
}


def figure() -> str:
    res = json.loads(RESULT.read_text())
    s = res["sizes"]["20000"]
    book, b20 = s["book"]["mean"], s["book_1920"]["mean"]
    rec = {k: v for k, v in s["hales"].items() if "mean" in v}
    acim = {}
    if ACIM.exists():
        ra = json.loads(ACIM.read_text())
        acim = ra["sizes"]["20000"]["acim"][ra["main_row"]].get("mean", {})
    x0, x1, rh, top = 190, 560, 40, 6
    h = top + rh * len(MEASURES) + 6
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Six measures: the Book '
        "of Mormon against the texts on Hales's own list\">"
    ]
    y = top
    for key, label, fmt in MEASURES:
        vals = {k: v["mean"][key] for k, v in rec.items()}
        extra = [b20[key]] if key in ("sentence_len", "fk_grade") else []
        more = [acim[key]] if key in acim else []
        lo = min([*vals.values(), book[key], *extra, *more])
        hi = max([*vals.values(), book[key], *extra, *more])
        pad = (hi - lo) * 0.04
        lo, hi = lo - pad, hi + pad

        def x(v: float, lo: float = lo, hi: float = hi) -> float:
            return x0 + (x1 - x0) * (v - lo) / (hi - lo)

        cy = y + 18
        out.append(f'<text x="{x0 - 12}" y="{cy + 4}" text-anchor="end">{label}</text>')
        out.append(f'<line x1="{x0}" x2="{x1}" y1="{cy}" y2="{cy}" stroke="var(--neutral)"/>')
        for k, v in vals.items():
            out.append(
                f'<circle cx="{x(v):.1f}" cy="{cy}" r="4" fill="var(--neutral)" '
                f'stroke="var(--text-3)" stroke-width="0.5"><title>{LABELS.get(k, k)}: '
                f"{fmt.format(v)}</title></circle>"
            )
        if more:
            out.append(
                f'<circle cx="{x(more[0]):.1f}" cy="{cy}" r="5" fill="var(--s1)"><title>A Course '
                f"in Miracles (Urtext, Volumes I to IV): {fmt.format(more[0])}</title></circle>"
            )
        if extra:
            out.append(
                f'<circle cx="{x(extra[0]):.1f}" cy="{cy}" r="5" fill="var(--s2)"><title>Book of '
                f"Mormon, 1920 punctuation: {fmt.format(extra[0])}</title></circle>"
            )
        b = book[key]
        out.append(
            f'<circle cx="{x(b):.1f}" cy="{cy}" r="6" fill="var(--s3)"><title>Book of Mormon, '
            f"1830: {fmt.format(b)}</title></circle>"
            f'<text x="{x1 + 10}" y="{cy + 4}" fill="var(--s3)" font-weight="700">'
            f"{fmt.format(b)}</text>"
        )
        y += rh
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>The Book of Mormon among the texts on Hales\'s own list</h4>'
        '<p class="sub">Each row is one measure, on its own scale, per 20,000-word stretch. '
        f"Magenta: the Book of Mormon (its value at right). Grey dots: the {len(rec)} of Hales's "
        "sixteen that could be had freely. Blue: A Course in Miracles. Green: the book in the 1920 "
        "edition's punctuation.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon, 1830</span>'
        '<span><i style="background:var(--s2)"></i>the same, 1920 punctuation</span>'
        '<span><i style="background:var(--s1)"></i>A Course in Miracles</span>'
        '<span><i style="background:var(--neutral)"></i>Hales\'s texts</span></div>'
        + "".join(out)
        + "<figcaption>From the lab's result file for the dictated texts (the run that adds "
        "Hales's list, all of Oahspe, the 1920 punctuation and the book's parts, and the run that "
        "adds A Course in Miracles). Hover a dot for its text.</figcaption></figure>"
    )
