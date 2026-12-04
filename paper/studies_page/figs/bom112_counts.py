"""BOM-112: how many of the Dales' 131 items each book has, read the same way."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/dale_checklist/result.json")

BOOKS = [
    ("book_of_mormon", "Book of Mormon", None),
    ("kjv_historical_books", "King James histories (Joshua-Esther)", None),
    ("chronicles_of_eri_1822_extra", "Chronicles of Eri (1822)", None),
    ("view_of_the_hebrews_1825", "View of the Hebrews (1825)", "view_of_the_hebrews"),
    ("spalding_manuscript_story", "Spalding's manuscript", "spalding"),
    ("late_war_1816", "The Late War (1816)", None),
    ("snowden_american_revolution_bible_style", "Snowden, Bible-style Revolution", None),
]


def _svg(res: dict) -> str:
    c = res["controls_third_design"]
    n = res["known_answer"]["counts"]["A"]
    theirs = c["theirs"]
    x0, bw, rh, top = 250, 330, 26, 6

    def x(v: float) -> float:
        return x0 + bw * v / n

    bottom = top + rh * len(BOOKS) + 4
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="How many of the Dales\' '
        "131 Maya items each book has, with the Dales' own counts for two books\">"
    ]
    for k, (key, lab, their_key) in enumerate(BOOKS):
        t = c["texts"][key]
        found = t["positive_supported"]
        rare = t["positive_by_ratio"]["0.02"]
        y = top + k * rh
        col = "var(--s3)" if key == "book_of_mormon" else "var(--s1)"
        out.append(f'<text x="{x0 - 8}" y="{y + 16}" text-anchor="end">{lab}</text>')
        out.append(
            f'<rect x="{x0}" y="{y + 5}" width="{x(found) - x0:.1f}" height="15" fill="{col}">'
            f"<title>{lab}: {found} items, {rare} of them rated rarest</title></rect>"
        )
        out.append(
            f'<rect x="{x0}" y="{y + 5}" width="{x(rare) - x0:.1f}" height="15" '
            'fill="var(--text)" fill-opacity="0.25"/>'
        )
        out.append(f'<text x="{x(found) + 6:.1f}" y="{y + 16}" fill="var(--text-2)">{found}</text>')
        if their_key:
            d = theirs[their_key][0]
            out.append(
                f'<line x1="{x(d):.1f}" x2="{x(d):.1f}" y1="{y + 2}" y2="{y + 23}" '
                'stroke="var(--text)" stroke-width="2.5"><title>The Dales counted '
                f"{d}</title></line>"
            )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (0, 25, 50, 75, 100, 125):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        f'fill="var(--text-3)">of the Dales\' {n} items, found in the book</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    return (
        '<figure class="fig"><h4>The Dales\' Maya checklist, applied to other books</h4>'
        '<p class="sub">How many of the 131 items each book has, read the same way by the same '
        "reader. The darker part of each bar is the items the Dales rate rarest (1 in 50).</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s1)"></i>comparison books</span>'
        '<span><i style="background:var(--text)"></i>the Dales\' own count for that book</span>'
        "</div>" + _svg(res) + "<figcaption>Simulated reading by an AI model, every book cut "
        "into sections and read whole; the same reader rejected all 20 made-up items in every "
        "book. From the checklist result file (data/lab/setting/dale_checklist/result.json)."
        "</figcaption></figure>"
    )
