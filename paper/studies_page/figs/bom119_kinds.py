"""BOM-119: each text's "did" rate, and the part of it that is plain storytelling "did"."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/emode_syntax/did_kinds.json")

NAMED = {
    "book_of_mormon": "Book of Mormon (1830)",
    "eri_vol2": "Chronicles of Eri, vol. 2 (1822)",
    "andrew": "Chronicles of Andrew (1815)",
    "eri_vol1": "Chronicles of Eri, vol. 1 (1822)",
    "kjv": "King James Bible",
}
# Short labels for the later works, by the start of their title judgment in result.json.
KIND_LABEL = {
    "later: legal": "Hastings articles",
    "later: Burke": "Burke's works",
    "later: Muggletonian": "Muggletonian hymns",
    "later: hymns": "Celestial Harmony, hymns",
    "later: imitation": "Ireland, ballads",
    "later: verse tale": "Combe, Rich Old Bachelor",
    "later: comedy": "a comedy",
}


def _label(key: str, row: dict) -> str:
    if key in NAMED:
        return NAMED[key]
    for start, name in KIND_LABEL.items():
        if row["what"].startswith(start):
            return f"{name} ({row['year']})"
    return key


def figure() -> str:
    res = json.loads(RESULT.read_text())
    texts = res["texts"]
    order = list(NAMED) + sorted(
        (k for k in texts if k not in NAMED), key=lambda k: -(texts[k]["narrative_rate"] or 0)
    )
    x0, x1, rh, top = 230, 548, 20, 0.30

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v / top

    out, y = [], 8
    for n, key in enumerate(order):
        if n == len(NAMED):
            y += 8
            out.append(
                f'<text x="8" y="{y + 12}" font-weight="700">Books of 1700-1830 at or above '
                "the Book of Mormon's rate, not reprints</text>"
            )
            y += rh
        r = texts[key]
        label = _label(key, r)
        weight = ' font-weight="700" fill="var(--text)"' if key == "book_of_mormon" else ""
        colour = "var(--s3)" if key == "book_of_mormon" else "var(--s1)"
        lo, hi = r["narrative_rate_ci"]
        out.append(f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end"{weight}>{label}</text>')
        out.append(
            f'<rect x="{x0}" y="{y + 3}" width="{max(x(r["did_rate"]) - x0, 1.5):.1f}" '
            f'height="13" fill="var(--neutral)" opacity="0.45"><title>{label}: every counted '
            f'"did", {r["did_rate"]:.1%} of past tenses</title></rect>'
            f'<rect x="{x0}" y="{y + 3}" width="{max(x(r["narrative_rate"]) - x0, 1.5):.1f}" '
            f'height="13" fill="{colour}"><title>{label}: plain storytelling "did", '
            f"{r['narrative_rate']:.1%} of past tenses ({r['kinds']['narrative']} of "
            f"{r['labelled']} read)</title></rect>"
            f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{y + 9.5}" y2="{y + 9.5}" '
            'stroke="var(--text)" stroke-width="1"/>'
            f'<text x="{max(x(r["did_rate"]), x(hi)) + 5:.1f}" y="{y + 13}" '
            f'fill="var(--text-3)">{r["narrative_rate"]:.1%} of {r["did_rate"]:.1%}</text>'
        )
        y += rh
    y += 6
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="var(--text-3)"/>')
    for t in (0, 0.1, 0.2, 0.3):
        out.append(
            f'<text x="{x(t):.1f}" y="{y + 16}" text-anchor="middle" fill="var(--text-3)">'
            f"{t:.0%}</text>"
        )
    bom = texts["book_of_mormon"]["narrative_rate"]
    out.append(
        f'<line x1="{x(bom):.1f}" x2="{x(bom):.1f}" y1="8" y2="{y}" stroke="var(--s3)" '
        'stroke-dasharray="3 3"/>'
    )
    h = y + 26
    svg = (
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Each text\'s did '
        'rate and the part of it that is plain storytelling did">' + "".join(out) + "</svg>"
    )
    return (
        '<figure class="fig"><h4>How much of the "did" is plain storytelling</h4>'
        '<p class="sub">Grey: every "did" the program counted, as a share of past tenses. '
        'Colour: the part that is plain storytelling "did" ("and they did go forth"), from a '
        "sample of each text read by an AI model (simulated judging); the line is its 95% "
        "range.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s1)"></i>other texts</span>'
        '<span><i style="background:var(--neutral);opacity:.45"></i>every counted "did"'
        "</span></div>" + svg + "<figcaption>Source: data/lab/reruns/emode_syntax/did_kinds.json "
        "(counts per text and kinds read in the sample); the rates come from the same program as "
        "the tables above.</figcaption></figure>"
    )
