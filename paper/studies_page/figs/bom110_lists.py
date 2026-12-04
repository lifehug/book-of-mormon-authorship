"""BOM-110: where the Palmyra region ranks, for the book's names and for control name lists."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/placenames/result.json")

# (key, label, kind) - "sets" are fixed lists, "drawn" are averaged over random draws
ROWS = [
    ("book_of_mormon", "Book of Mormon (57 names)", "sets", "var(--s3)"),
    ("swift", "Swift's invented names (Gulliver)", "sets", "var(--s1)"),
    ("spalding", "Spalding's invented names", "sets", "var(--s1)"),
    ("ngram_kjv", "Invented names that sound like the Bible's", "drawn", "var(--s1)"),
    ("kjv_places", "Real Bible place names", "drawn", "var(--s2)"),
]


def _pct(m: dict, key: str, kind: str) -> float:
    if kind == "sets":
        return m["sets"][key]["percentile_among_far_english_regions"]
    return m["drawn_controls"][key]["mean_percentile"]


def _svg(res: dict) -> str:
    m = res["by_threshold"]["strict"]["modern"]["500"]
    bar = res["settings"]["percentile_bar"]
    x0, bw, rh, top = 290, 320, 24, 26
    h = top + rh * len(ROWS) + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Percentile of the '
        'Palmyra region among comparison regions, for the book and for control name lists">'
    ]

    def x(p: float) -> float:
        return x0 + bw * p / 100

    bottom = top + rh * len(ROWS)
    out.append(
        f'<rect x="{x(bar):.1f}" y="{top - 6}" width="{x(100) - x(bar):.1f}" '
        f'height="{bottom - top + 6}" fill="var(--surface-2)"/>'
        f'<text x="{x(100):.1f}" y="{top - 10}" text-anchor="end" font-size="11" '
        f'fill="var(--text-3)">would stand out (top {100 - bar}%)</text>'
    )
    for k, (key, lab, kind, col) in enumerate(ROWS):
        y = top + k * rh + rh / 2
        p = _pct(m, key, kind)
        out.append(f'<text x="{x0 - 10}" y="{y + 4:.1f}" text-anchor="end">{lab}</text>')
        out.append(
            f'<line x1="{x0}" x2="{x0 + bw}" y1="{y:.1f}" y2="{y:.1f}" stroke="var(--neutral)" '
            'stroke-dasharray="2 3"/>'
        )
        out.append(
            f'<circle cx="{x(p):.1f}" cy="{y:.1f}" r="6" fill="{col}"><title>{lab}: '
            f"{p:.0f}th percentile</title></circle>"
        )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (0, 25, 50, 75, 100):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">percentile of the Palmyra region among far-away regions</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    return (
        '<figure class="fig"><h4>The same test on other lists of names</h4>'
        '<p class="sub">Where the region around Palmyra ranks, for the book\'s names and for '
        "lists whose origin is known. Right is more local matches than elsewhere.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>the Book of Mormon</span>'
        '<span><i style="background:var(--s1)"></i>invented names</span>'
        '<span><i style="background:var(--s2)"></i>real Bible place names</span></div>'
        + _svg(res)
        + "<figcaption>Strict spelling rule, 500 km. The last two rows are averages over 200 "
        "random draws. From the place-names result file "
        "(data/lab/setting/placenames/result.json).</figcaption></figure>"
    )
