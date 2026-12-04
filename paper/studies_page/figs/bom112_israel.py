"""BOM-112: each book's share of the Maya list and of the Israel list, read the same way."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/dale_checklist/israel.json")

BOOKS = [
    ("book_of_mormon", "Book of Mormon"),
    ("kjv_historical_books", "King James histories (Joshua-Esther)"),
    ("chronicles_of_eri_1822_extra", "Chronicles of Eri (1822)"),
    ("view_of_the_hebrews_1825", "View of the Hebrews (1825)"),
    ("spalding_manuscript_story", "Spalding's manuscript"),
    ("late_war_1816", "The Late War (1816)"),
    ("snowden_american_revolution_bible_style", "Snowden, Bible-style Revolution"),
]


def _svg(side: dict) -> str:
    x0, bw, rh, top = 250, 330, 34, 6

    def x(v: float) -> float:
        return x0 + bw * v

    bottom = top + rh * len(BOOKS) + 4
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of the Maya list '
        'and of the Israel list each book has">'
    ]
    for k, (key, lab) in enumerate(BOOKS):
        s = side[key]
        y = top + k * rh
        out.append(f'<text x="{x0 - 8}" y="{y + 19}" text-anchor="end">{lab}</text>')
        for j, (share, n, col, name) in enumerate(
            (
                (s["maya_share"], s["maya_items"], "var(--s1)", "Maya list"),
                (s["israel_share"], s["israel_items"], "var(--s2)", "Israel list"),
            )
        ):
            yy = y + 4 + j * 13
            out.append(
                f'<rect x="{x0}" y="{yy}" width="{x(share) - x0:.1f}" height="12" fill="{col}">'
                f"<title>{lab}, {name}: {n} items ({share:.0%})</title></rect>"
                f'<text x="{x(share) + 5:.1f}" y="{yy + 10}" font-size="11" '
                f'fill="var(--text-2)">{share:.0%}</text>'
            )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t:.0%}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">share of the list\'s 131 items found in the book</text>'
    )
    out.append("</svg>")
    return "".join(out)


def _check(res: dict) -> str:
    k = res["checks"]["kjv_positive_control"]
    if k["met"]:
        return ""
    return (
        f"The Israel list missed its check (the King James histories carry {k['share']:.0%}, "
        f"against a bar of {k['bar']:.0%}), so its column is shown, not interpreted. "
    )


def figure() -> str:
    res = json.loads(RESULT.read_text())["reading"]
    return (
        '<figure class="fig"><h4>Two checklists, the same seven books</h4>'
        '<p class="sub">The share of each list each book has: the Dales\' Maya items, and a list '
        "of the same size drawn from a 1901 survey of ancient Israel, read the same way.</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>Maya list (the Dales)</span>'
        '<span><i style="background:var(--s2)"></i>Israel list (from Day 1901)</span></div>'
        + _svg(res["side_by_side"])
        + "<figcaption>Simulated reading by an AI model, every book read whole in sections, "
        "with 20 made-up items mixed in. " + _check(res) + "From the Israel checklist result file "
        "(data/lab/setting/dale_checklist/israel.json), which carries the Maya counts beside "
        "it.</figcaption></figure>"
    )
