"""BOM-103: Campbell's twenty topics, the Book of Mormon against four bodies of religious print."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/debates/replication_v3.json")
BODIES = ["england_1640_1659", "print_1740_1769", "evans_1770_1799", "ocr_1815_1829"]
LATE = "ocr_1815_1829"
XMAX = 50.0


def _svg(res: dict) -> str:
    rows = res["campbell"]["per_topic"]
    bar = res["campbell"]["present_min_per_100k"]
    order = sorted(rows, key=lambda t: -rows[t]["book_per_100k"])
    x0, x1, rh, top = 190, 610, 19, 30
    h = top + rh * len(order) + 30

    def x(v: float) -> float:
        return x0 + (x1 - x0) * min(v, XMAX) / XMAX

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Campbell\'s twenty '
        "topics: mentions per 100,000 words in the Book of Mormon and in four bodies of religious "
        'print">'
    ]
    out.append(
        f'<line x1="{x(bar):.1f}" x2="{x(bar):.1f}" y1="{top - 6}" y2="{top + rh * len(order)}" '
        'stroke="var(--text-3)" stroke-dasharray="3 3"/>'
        f'<text x="{x(bar) + 4:.1f}" y="{top - 10}" fill="var(--text-3)" font-size="11">'
        f"bar for &#8220;there&#8221;: {bar} per 100,000 words</text>"
    )
    for k, t in enumerate(order):
        r = rows[t]
        y = top + k * rh + 10
        out.append(
            f'<line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="var(--surface-2)"/>'
            f'<text x="{x0 - 8}" y="{y + 4}" text-anchor="end">{t}</text>'
        )
        for b in BODIES:
            v = r[b]["median_per_100k"]
            c = "var(--s1)" if b == LATE else "var(--neutral)"
            out.append(
                f'<circle cx="{x(v):.1f}" cy="{y}" r="4" fill="{c}" fill-opacity="0.85">'
                f"<title>{b}: {v} per 100,000 words</title></circle>"
            )
        v = r["book_per_100k"]
        out.append(
            f'<circle cx="{x(v):.1f}" cy="{y}" r="5.5" fill="var(--s3)">'
            f"<title>Book of Mormon: {v} per 100,000 words</title></circle>"
        )
    base = top + rh * len(order) + 4
    for v in (0, 10, 20, 30, 40, 50):
        out.append(
            f'<text x="{x(v):.1f}" y="{base + 14}" text-anchor="middle" fill="var(--text-2)">'
            f"{v}{'+' if v == XMAX else ''}</text>"
        )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    s = res["campbell"]["summary"]
    p = s["present_per_body_median"]
    return (
        '<figure class="fig"><h4>Campbell\'s twenty topics, then and in the 1820s</h4>'
        '<p class="sub">How often each topic comes up, per 100,000 words: the Book of Mormon '
        "against four bodies of religious print.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon (1830)'
        '</span><span><i style="background:var(--s1)"></i>American print, 1815-1829</span>'
        '<span><i style="background:var(--neutral)"></i>England 1640-1659; print 1740-1769; '
        "American print 1770-1799</span></div>"
        + _svg(res)
        + f"<figcaption>Topics past the bar: the book {s['topics_in_book']} of {s['of']}; "
        f"England 1640-1659 {p['england_1640_1659']}; 1740-1769 {p['print_1740_1769']}; "
        f"1770-1799 {p['evans_1770_1799']}; 1815-1829 {p['ocr_1815_1829']} "
        "(for each body, the median of its random draws). Values above 50 are drawn at "
        "50. Hover a dot for its value. Source: data/lab/debates/replication_v3.json."
        "</figcaption></figure>"
    )
