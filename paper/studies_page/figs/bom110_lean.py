"""BOM-110: how often lists of 57 names with no tie to New York put New York first in at least
two of the three national gazetteers of the 1820s (loose spelling rule)."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/placenames/result_lean.json")

ROWS = [
    ("ngram_kjv", "Invented names that sound like the Bible's", "var(--s1)"),
    ("literary_coinages", "Swift, Spalding, Ossian, Spenser coinages", "var(--s1)"),
    ("kjv_places", "Real Bible place names", "var(--s2)"),
]


def _svg(res: dict) -> str:
    x0, bw, rh, top = 290, 320, 30, 20
    bottom = top + rh * len(ROWS)
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of random name '
        'lists that put New York first in at least two of three gazetteers">'
    ]

    def x(p: float) -> float:
        return x0 + bw * p / 0.5

    for k, (key, lab, col) in enumerate(ROWS):
        n = res["null"][key]
        s, (lo, hi) = n["share_at_least"], n["share_at_least_95"]
        y = top + k * rh
        out.append(f'<text x="{x0 - 10}" y="{y + rh / 2 + 4:.1f}" text-anchor="end">{lab}</text>')
        out.append(
            f'<rect x="{x0}" y="{y + 6}" width="{x(s) - x0:.1f}" height="{rh - 12}" fill="{col}">'
            f"<title>{lab}: {100 * s:.1f}% of {n['draws']} lists</title></rect>"
        )
        out.append(
            f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{y + rh / 2:.1f}" y2="{y + rh / 2:.1f}" '
            'stroke="var(--text)"/>'
        )
        out.append(
            f'<text x="{x(hi) + 6:.1f}" y="{y + rh / 2 + 4:.1f}" font-size="11">'
            f"{100 * s:.0f}%</text>"
        )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{100 * t:.0f}%</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">share of 1,000 random lists of 57 names</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    b = res["book_of_mormon"]["count"]
    return (
        '<figure class="fig"><h4>New York first in two of three gazetteers: how often by '
        "chance?</h4>"
        '<p class="sub">Loose spelling rule. The book\'s 57 names put New York first in '
        f"{b} of 3. The bars show how often random lists do at least that.</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>invented names</span>'
        '<span><i style="background:var(--s2)"></i>real Bible place names</span></div>'
        + _svg(res)
        + "<figcaption>Worcester (1823), Morse (1821) and Morse (1823); lines are 95% "
        "intervals. From the place-names lean result file "
        "(data/lab/setting/placenames/result_lean.json).</figcaption></figure>"
    )
