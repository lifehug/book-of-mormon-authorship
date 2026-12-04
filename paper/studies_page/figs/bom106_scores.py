"""BOM-106: the speech score for the Book of Mormon and every comparison, ranked.

0 is the middle of the written texts and 1 the middle of the spoken ones. A single dot is a
text's median over its 1,000-word pieces, with a line from the 10th to the 90th percentile;
a row of small dots is a group, one dot per book. Numbers come from data/lab/spoken/result.json
(python -m lab.spoken run).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/spoken/result.json")
REF, BOOK, JS, OTHER = "var(--s1)", "var(--s3)", "var(--s2)", "var(--neutral)"


def _rows(p: dict) -> list:
    held = p["labelled_sets_heldout"]
    rec = p["received"]
    return [
        ("Old Bailey testimony", "spoken, taken in shorthand", held["S1_oldbailey"], REF),
        ("Book of Mormon, 1830", "", p["bom"]["whole_1830"], BOOK),
        (
            "Book of Mormon, original manuscript",
            "",
            p["bom_manuscripts"]["original_manuscript"],
            BOOK,
        ),  # fmt: skip
        ("Book of Moses", "Joseph Smith, dictated", p["joseph_smith"]["moses_ot_revision_1"], JS),
        (
            "Revelations, 1828-1833",
            "Joseph Smith, dictated",
            p["joseph_smith"]["revelations_1828_1833"],
            JS,
        ),  # fmt: skip
        ("Trials", "spoken, taken in shorthand", held["S3_shorthand_trials"], REF),
        ("King James Bible", "", p["kjv_all"], OTHER),
        (
            "Letters in his own hand",
            "Joseph Smith, written",
            p["joseph_smith"]["own_hand_letters_journals"],
            JS,
        ),  # fmt: skip
        ("Sermons from the pews", "spoken, taken in shorthand", held["S2_shorthand_sermons"], REF),
        (
            "Henry James, three novels",
            "dictated",
            [rec[k] for k in ("james_ambassadors", "james_golden_bowl", "james_wings_of_the_dove")],
            OTHER,
        ),  # fmt: skip
        ("Bible-style imitations", "one dot per book", list(p["bible_style"].values()), OTHER),
        ("Translations", "one dot per book", list(p["translations"].values()), OTHER),
        ("Printed sermons", "written", held["W1_printed_sermons"], REF),
        ("Scott, Bride of Lammermoor", "dictated", rec["scott_bride_of_lammermoor"], OTHER),
        ("Milton, Paradise Lost", "dictated", rec["milton_paradise_lost"], OTHER),
    ]


def _svg(rows: list) -> str:
    x0, x1, lo, hi = 250, 620, -0.7, 1.5
    rh, top = 32, 24
    h = top + rh * len(rows) + 30

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (v - lo) / (hi - lo)

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Speech score for the '
        'Book of Mormon and comparison texts, ranked">'
    ]
    for v, lab in ((0, "written"), (0.5, ""), (1, "spoken")):
        dash = ' stroke-dasharray="3 3"' if v == 0.5 else ""
        out.append(
            f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{top - 6}" y2="{top + rh * len(rows)}" '
            f'stroke="var(--text-3)" stroke-width="0.75"{dash}/>'
        )
        if lab:
            out.append(
                f'<text x="{x(v):.1f}" y="{top - 10}" text-anchor="middle" font-size="11" '
                f'fill="var(--text-3)">middle of {lab}</text>'
            )
    y = top
    for label, sub, d, col in rows:
        cy = y + 14
        out.append(f'<text x="{x0 - 10}" y="{cy}" text-anchor="end">{label}</text>')
        if sub:
            out.append(
                f'<text x="{x0 - 10}" y="{cy + 11}" text-anchor="end" font-size="10" '
                f'fill="var(--text-3)">{sub}</text>'
            )
        if isinstance(d, list):
            for e in d:
                out.append(
                    f'<circle cx="{x(e["p"]):.1f}" cy="{cy}" r="3.5" fill="{col}" '
                    f'stroke="var(--text-3)" stroke-width="0.5"><title>{e["p"]:.2f}</title>'
                    "</circle>"
                )
        else:
            out.append(
                f'<line x1="{x(d["p10_p"]):.1f}" x2="{x(d["p90_p"]):.1f}" y1="{cy}" y2="{cy}" '
                f'stroke="{col}" stroke-width="2"/>'
                f'<circle cx="{x(d["p"]):.1f}" cy="{cy}" r="5" fill="{col}"><title>{label}: '
                f"{d['p']:.2f} (10th to 90th percentile of pieces {d['p10_p']:.2f} to "
                f"{d['p90_p']:.2f})</title></circle>"
            )
        y += rh
    base = y + 2
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    for t in (-0.5, 0, 0.5, 1, 1.5):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{base}" y2="{base + 4}" '
            'stroke="var(--text)"/>'
            f'<text x="{x(t):.1f}" y="{base + 17}" text-anchor="middle" font-size="11">{t:g}</text>'
        )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    p = res["main"]["places"]
    ka = res["main"]["known_answer"]
    return (
        '<figure class="fig"><h4>How much each text reads like speech</h4>'
        '<p class="sub">0 is the middle of written prose and printed sermons; 1 is the middle of '
        "speech taken down in shorthand. Line: the 10th to 90th percentile of a text's "
        "1,000-word pieces.</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>the reference sets</span>'
        '<span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s2)"></i>Joseph Smith\'s other texts</span>'
        '<span><i style="background:var(--neutral)"></i>other comparisons</span></div>'
        + _svg(_rows(p))
        + "<figcaption>On pieces it had not been trained on, the score put a spoken piece above a "
        f"written one {ka['auc_all'] * 100:.0f} times in 100, and a sermon from the pews above a "
        f"printed sermon {ka['auc_sermons'] * 100:.0f} times in 100. "
        "Reference sets are scored on pieces held out from training. Punctuation stripped "
        "everywhere. Hover for values.</figcaption></figure>"
    )
