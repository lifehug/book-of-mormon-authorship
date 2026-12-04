"""BOM-115: the shortest stretch of words holding all five fortification features."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/setting/warfare/result.json")

TEXTS = [
    ("priest_american_antiquities_1833", "Priest, American Antiquities (1833)", "var(--s2)"),
    ("haywood_tennessee_1823", "Haywood on Tennessee (1823)", "var(--s2)"),
    ("spalding_manuscript_story_1885", "Spalding's manuscript", "var(--neutral)"),
    ("clavigero_mexico_1787_v1", "Clavigero, History of Mexico, vol. 1", "var(--neutral)"),
]


def _rows(res: dict) -> list[tuple[str, int, str]]:
    f = res["fortification"]
    rows = [
        (
            "Book of Mormon (Alma)",
            f["book_of_mormon_cluster"]["min_span_all_five"],
            "var(--s3)",
        )
    ]
    rows += [
        (lab, f["comparison_texts_cluster"][k]["min_span_all_five"], col) for k, lab, col in TEXTS
    ]
    lib = f["library_baseline"]
    rows.insert(
        3,
        (
            f"Tightest of {lib['sampled']} library books",
            lib["min_span_all_five_smallest"][0],
            "var(--neutral)",
        ),
    )
    return sorted(rows, key=lambda r: r[1])


def _svg(res: dict) -> str:
    rows = _rows(res)
    x0, bw, rh, top = 250, 300, 24, 8
    lo, hi = 100, 100000

    def x(v: float) -> float:
        return x0 + bw * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))

    bottom = top + rh * len(rows) + 4
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Shortest stretch of '
        "text holding a ditch, a bank of earth, timbers, pickets and towers, for the Book of "
        'Mormon and comparison texts">'
    ]
    for k, (lab, span, col) in enumerate(rows):
        y = top + k * rh
        w = x(span) - x0
        out.append(f'<text x="{x0 - 8}" y="{y + 15}" text-anchor="end">{lab}</text>')
        out.append(f'<rect x="{x0}" y="{y + 4}" width="{w:.1f}" height="14" fill="{col}"/>')
        out.append(f'<text x="{x0 + w + 6:.1f}" y="{y + 15}" fill="var(--text-2)">{span:,}</text>')
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (100, 1000, 10000, 100000):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t:,}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">words, log scale (shorter = packed tighter)</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    lib = res["fortification"]["library_baseline"]
    return (
        '<figure class="fig"><h4>Ditch, earth bank, timbers, pickets and towers</h4>'
        '<p class="sub">The shortest stretch of words in each text that mentions all five.</p>'
        + _svg(res)
        + f"<figcaption>Only {lib['works_with_all_five_groups_anywhere']} of the "
        f"{lib['sampled']} library books sampled mention all five anywhere. The Bible's war "
        "books and Josephus never do. From the warfare result file "
        "(data/lab/setting/warfare/result.json).</figcaption></figure>"
    )
