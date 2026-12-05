"""BOM-112: each book's share of three checklists, read the same way: the Dales' Maya items, the
list drawn from Day (1901), and the list drawn from the King James histories themselves."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/dale_checklist/kjv_list.json")

BOOKS = [
    ("book_of_mormon", "Book of Mormon"),
    ("kjv_historical_books", "King James histories (Joshua-Esther)"),
    ("chronicles_of_eri_1822_extra", "Chronicles of Eri (1822)"),
    ("view_of_the_hebrews_1825", "View of the Hebrews (1825)"),
    ("spalding_manuscript_story", "Spalding's manuscript"),
    ("late_war_1816", "The Late War (1816)"),
    ("snowden_american_revolution_bible_style", "Snowden, Bible-style Revolution"),
]
LISTS = (
    ("maya", "var(--s1)", "Maya list (the Dales)"),
    ("day", "var(--neutral)", "Israel list from Day 1901 (missed its check)"),
    ("kjv_list", "var(--s2)", "List from the King James histories"),
)


def _svg(side: dict, n: int) -> str:
    x0, bw, rh, top = 250, 330, 46, 6

    def x(v: float) -> float:
        return x0 + bw * v

    bottom = top + rh * len(BOOKS) + 4
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of three '
        'checklists each book has">'
    ]
    for k, (key, lab) in enumerate(BOOKS):
        s = side[key]
        y = top + k * rh
        out.append(f'<text x="{x0 - 8}" y="{y + 24}" text-anchor="end">{lab}</text>')
        for j, (field, col, name) in enumerate(LISTS):
            c = s.get(field)
            if c is None:
                continue
            share = c / n
            yy = y + 4 + j * 13
            out.append(
                f'<rect x="{x0}" y="{yy}" width="{x(share) - x0:.1f}" height="12" fill="{col}">'
                f"<title>{lab}, {name}: {c} of {n} ({share:.0%})</title></rect>"
                f'<text x="{x(share) + 5:.1f}" y="{yy + 10}" font-size="11" '
                f'fill="var(--text-2)">{c}</text>'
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
        f'fill="var(--text-3)">share of each list\'s {n} items found in the book</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())["reading"]
    legend = "".join(
        f'<span><i style="background:{col}"></i>{name}</span>' for _f, col, name in LISTS
    )
    return (
        '<figure class="fig"><h4>Three checklists, the same seven books</h4>'
        '<p class="sub">How many items of each list each book has: the Dales\' Maya items, a list '
        "drawn from a 1901 survey of ancient Israel, and one drawn from the King James histories "
        "themselves, each 131 items, read the same way.</p>"
        f'<div class="legend">{legend}</div>'
        + _svg(res["side_by_side"], res["items"])
        + "<figcaption>Simulated reading by an AI model, every book read whole in sections, with "
        "20 made-up items mixed in. From the King James checklist result file "
        "(data/lab/setting/dale_checklist/kjv_list.json), which carries the Maya and Day counts "
        "beside it.</figcaption></figure>"
    )
