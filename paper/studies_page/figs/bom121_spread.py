"""BOM-121: how far apart five voices sit, for the Book of Mormon's speakers and the comparisons.

A dot is the median spread over 1,000 draws; its line runs from the 2.5th to the 97.5th
percentile. Numbers come from data/lab/reruns/voice_diversity/result.json
(python -m lab.voices run).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/voice_diversity/result.json")
PLAY, BOOK, OTHER = "var(--s1)", "var(--s3)", "var(--s2)"
WRITERS = {
    "joseph_smith": "Joseph Smith",
    "john_wroe": "Wroe",
    "joanna_southcott": "Southcott",
    "anna_trapnel": "Trapnel",
    "richard_snowden": "Snowden",
    "elias_smith": "Elias Smith",
}


def _rows(res: dict) -> list:
    m, c = res["main"], res["controls"]
    bible = c["bible_style_1810_1829"]["between_books"]["delta"]
    js = c["joseph_smith_dictations"]["floor"]["delta"]
    return [
        "Plays of 1660 to 1700",
        ("Five characters from one play", m["within_play"]["delta"], PLAY),
        ("Five leads, one playwright", m["same_author"]["delta"], PLAY),
        ("Five leads, five playwrights", m["different_authors"]["delta"], PLAY),
        ("Five random stretches of one play", m["floor_play"]["delta"], PLAY),
        "The Book of Mormon",
        ("Its five largest speakers", m["book"]["delta"], BOOK),
        ("Five random stretches, speakers ignored", m["book"]["floor_delta"], BOOK),
        "Other comparisons",
        ("Four Bible-style books, four authors", bible, OTHER),
        ("Joseph Smith's other dictations, random", js, OTHER),
        ("One writer, two kinds of writing", c["two_voices_one_writer"]["writers"], OTHER),
    ]


def _svg(rows: list) -> str:
    x0, x1, lo, hi = 262, 620, 0.4, 1.3
    rh, hh, top = 24, 24, 4
    h = top + sum(hh if isinstance(r, str) else rh for r in rows) + 42

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (v - lo) / (hi - lo)

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Spread of five voices: '
        "plays by one or several authors, the Book of Mormon's speakers, random stretches, and "
        'other comparisons">'
    ]
    y = top
    for r in rows:
        if isinstance(r, str):
            out.append(f'<text x="0" y="{y + 16}" font-weight="700">{r}</text>')
            y += hh
            continue
        label, d, col = r
        cy = y + 12
        out.append(f'<text x="{x0 - 10}" y="{cy + 4}" text-anchor="end">{label}</text>')
        out.append(
            f'<line x1="{x0}" x2="{x1}" y1="{cy}" y2="{cy}" stroke="var(--surface-2)" '
            'stroke-width="10"/>'
        )
        if "median" in d:
            out.append(
                f'<line x1="{x(d["q2.5"]):.1f}" x2="{x(d["q97.5"]):.1f}" y1="{cy}" y2="{cy}" '
                f'stroke="{col}" stroke-width="2"/>'
            )
            out.append(
                f'<circle cx="{x(d["median"]):.1f}" cy="{cy}" r="5" fill="{col}">'
                f"<title>{label}: median {d['median']:.2f} (95% of draws "
                f"{d['q2.5']:.2f} to {d['q97.5']:.2f})</title></circle>"
            )
        else:  # one dot per writer
            for key, w in d.items():
                out.append(
                    f'<circle cx="{x(w["median"]):.1f}" cy="{cy}" r="4" fill="{col}" '
                    f'fill-opacity="0.75"><title>{WRITERS.get(key, key)}: '
                    f"{w['median']:.2f}</title></circle>"
                )
        y += rh
    base = y + 4
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    for k in range(5, 14):
        v = k / 10
        out.append(
            f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{base}" y2="{base + 4}" '
            'stroke="var(--text)"/>'
            f'<text x="{x(v):.1f}" y="{base + 17}" text-anchor="middle" font-size="11">'
            f"{v:.1f}</text>"
        )
    out.append(
        f'<text x="{x1}" y="{base + 30}" text-anchor="end" font-size="11" fill="var(--text-3)">'
        "spread of five voices (further apart &#8594;)</text></svg>"
    )
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    v = res["main"]["verdict"]["delta"]
    return (
        '<figure class="fig"><h4>How far apart five voices sit</h4>'
        '<p class="sub">Each voice is 2,000 words, measured on the 150 most common words. A dot '
        "is the middle of 1,000 draws; its line covers 95 percent of them.</p>"
        + _svg(_rows(res))
        + "<figcaption>The book's five speakers sit "
        f"{v['ratio_to_book_floor'] - 1:.0%} further apart than five random stretches of the "
        "book. Speakers as labelled in the first study (Mormon, Nephi, Alma, Moroni, the Lord). "
        "The last row has one dot per writer: Joseph Smith, Wroe, Southcott, Trapnel, Snowden and "
        "Elias Smith. Hover a dot for its value.</figcaption></figure>"
    )
