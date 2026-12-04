"""BOM-106: does the book still score above the Bible when the score is refitted?

One row per fit: the full score, the score without the repetition marks and "did", the same without
"that" too, the score with more sermons taken in short-hand, and (once the two readings are in) the
score without the works both model readers placed outside their set. Each row shows the Bible-style
imitations' middle, the King James Bible and the Book of Mormon on the same scale (0 the middle of
written texts, 1 the middle of spoken ones). Numbers come from data/lab/spoken/whats_left.json
(python -m lab.spoken whats-left).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/spoken/whats_left.json")
BOOK, BIBLE, IMIT = "var(--s3)", "var(--s1)", "var(--neutral)"


def _rows(r: dict) -> list[tuple[str, dict]]:
    rows = [("All 25 marks", r["main_refit_for_reference"])]
    rows.append(("Without repetition and “did”", r["refits"]["no_repetition_did"]))
    rows.append(("Without “that” as well", r["refits"]["no_repetition_did_that"]))
    rows.append(("With 11 more short-hand sermons", r["more_shorthand"]))
    sr = r.get("second_reading", {})
    if "refit_without_dropped" in sr:
        rows.append(("Without works both readers moved", sr["refit_without_dropped"]))
    return [(k, v) for k, v in rows if "verdict" in v]


def figure() -> str:
    r = json.loads(RESULT.read_text())
    rows = _rows(r)
    x0, x1, lo, hi, rh, top = 250, 620, -0.2, 1.0, 34, 40
    h = top + rh * len(rows) + 20

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (min(max(v, lo), hi) - lo) / (hi - lo)

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="The Book of Mormon '
        'against the King James Bible on the speech score, under five fits">'
    ]
    for t in (0.0, 0.5, 1.0):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top - 12}" y2="{h - 20}" '
            f'stroke="var(--text-3)" stroke-width="0.5" stroke-dasharray="2 3"/>'
            f'<text x="{x(t):.1f}" y="{top - 16}" text-anchor="middle" font-size="11" '
            f'fill="var(--text-3)">{t:g}</text>'
        )
    y = top
    for name, v in rows:
        cy = y + 10
        b, k = v["book_against_bible"]["book_p"], v["book_against_bible"]["kjv_p"]
        im = v["verdict"]["imitations_median_p"]
        out.append(
            f'<text x="0" y="{cy + 4}">{name}</text>'
            f'<line x1="{x(k):.1f}" x2="{x(b):.1f}" y1="{cy}" y2="{cy}" stroke="var(--text-3)" '
            'stroke-width="2"/>'
        )
        dots = [(im, IMIT, "Bible-style imitations (middle)"), (k, BIBLE, "King James Bible"),
                (b, BOOK, "Book of Mormon")]  # fmt: skip
        for val, col, lab in dots:
            out.append(
                f'<circle cx="{x(val):.1f}" cy="{cy}" r="5" fill="{col}" stroke="var(--surface)" '
                f'stroke-width="2"><title>{lab}: {val:.2f}</title></circle>'
            )
        out.append(
            f'<text x="{x(b) + 9:.1f}" y="{cy + 4}" font-size="11" fill="var(--text-2)">'
            f"{b:.2f}</text>"
        )
        y += rh
    out.append("</svg>")
    above = all(
        v["book_against_bible"]["book_p"] > v["book_against_bible"]["kjv_p"] for _n, v in rows
    )
    legend = (
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s1)"></i>King James Bible</span>'
        '<span><i style="background:var(--neutral)"></i>Bible-style imitations, middle</span>'
        "</div>"
    )
    return (
        '<figure class="fig"><h4>The book against the Bible, refitted</h4>'
        '<p class="sub">Where the Book of Mormon and the King James Bible land on the speech '
        "score (0: written texts, 1: speech taken down) when the score is fitted again without "
        "some marks or with more sermons.</p>"
        + legend
        + "".join(out)
        + "<figcaption>Each dot is a median over 1,000-word pieces. "
        + ("The book stays above the Bible in every fit. " if above else "")
        + "Source: data/lab/spoken/whats_left.json (the fits beside each other).</figcaption>"
        "</figure>"
    )
