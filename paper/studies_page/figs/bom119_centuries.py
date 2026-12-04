"""BOM-119: the "did" rate by half-century, the typical book against the Book of Mormon."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/emode_syntax/result.json")


def figure() -> str:
    res = json.loads(RESULT.read_text())
    bom = res["known_answer_a"]["bom_did_rate"]
    rows = res["library"]["by_half_century"]
    x0, x1, top, rh = 96, 400, 34, 26
    top_rate = 0.2

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v / top_rate

    h = top + rh * len(rows) + 34
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="The typical book\'s '
        "did rate in each half-century from 1500 to 1830, against the Book of Mormon's rate\">"
    ]
    out.append(
        f'<text x="{x0}" y="14" font-weight="700">The typical book (median)</text>'
        f'<text x="{x1 + 14}" y="14" font-weight="700">Books at or above</text>'
        f'<text x="{x1 + 14}" y="28" font-weight="700">the Book of Mormon</text>'
    )
    for k, (span, v) in enumerate(rows.items()):
        d = v["did_rate"]
        y = top + k * rh
        out.append(f'<text x="{x0 - 8}" y="{y + 14}" text-anchor="end">{span}</text>')
        out.append(
            f'<rect x="{x0}" y="{y + 4}" width="{x(d["median"]) - x0:.1f}" height="14" '
            f'fill="var(--s1)"><title>{span}: median {d["median"]:.1%}</title></rect>'
        )
        out.append(
            f'<text x="{x(d["median"]) + 5:.1f}" y="{y + 15}" fill="var(--text-3)">'
            f"{d['median']:.1%}</text>"
        )
        share = d["at_or_above"] / d["n"]
        out.append(
            f'<text x="{x1 + 14}" y="{y + 15}" fill="var(--text)">{d["at_or_above"]:,} of '
            f'{d["n"]:,}</text><text x="{x1 + 120}" y="{y + 15}" fill="var(--text-3)">'
            f"({share:.2%})</text>"
        )
    bottom = top + rh * len(rows)
    bx = x(bom)
    out.append(
        f'<line x1="{bx:.1f}" x2="{bx:.1f}" y1="{top - 2}" y2="{bottom}" stroke="var(--s3)" '
        'stroke-width="2"/>'
        f'<text x="{bx - 4:.1f}" y="{top + 12}" text-anchor="end" fill="var(--s3)" '
        f'font-weight="700">Book of Mormon {bom:.1%}</text>'
    )
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text-3)"/>')
    for t in (0, 0.05, 0.10, 0.15, 0.20):
        out.append(
            f'<text x="{x(t):.1f}" y="{bottom + 16}" text-anchor="middle" '
            f'fill="var(--text-3)">{t:.0%}</text>'
        )
    out.append(
        f'<text x="{(x0 + x1) / 2:.1f}" y="{bottom + 30}" text-anchor="middle" '
        'fill="var(--text-3)">"did" share of past tenses</text>'
    )
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>"They did go": the typical book, century by century</h4>'
        '<p class="sub">Blue: the "did" rate of the middle book in each half-century. Magenta: the '
        "Book of Mormon. Right: how many books reach it.</p>"
        + "".join(out)
        + f"<figcaption>{res['library']['works_counted']:,} books printed 1500 to 1830, each "
        "with at least 5,000 words and 50 past tenses. Even in the 1500s the typical book uses "
        '"did" in two or three past tenses in a hundred. Source: the BOM-119 result file '
        "(data/lab/reruns/emode_syntax/result.json).</figcaption></figure>"
    )
