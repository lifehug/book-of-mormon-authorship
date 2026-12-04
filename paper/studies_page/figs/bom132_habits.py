"""BOM-132: the habits where Hebrew has a phrase and English a single word, single-word share."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/translation/hebrew_vocabulary/whats_left.json")

ROWS = [
    "From Hebrew, or the Old Testament",
    ("King James Old Testament", "kjv_ot", "var(--s2)"),
    ("Young's Old Testament", "young_ot", "var(--s2)"),
    ("Jasher (1840)", "translations:jasher_1840", "var(--s2)"),
    ("Thomson's Old Testament (1808, from Greek)", "translations:thomson_1808_ot", "var(--s2)"),
    "The Book of Mormon",
    ("Parts set before Christ", "book_of_mormon_before_christ", "var(--s3)"),
    "Joseph Smith's other dictated texts",
    ("Revelation Book 1 (1828-1831)", "revelations:js_revelation_book_1", "var(--neutral)"),
    ("Book of Moses, manuscript 2", "book_of_moses:ot_revision_2", "var(--neutral)"),
    "From Greek, or written in English",
    ("King James New Testament", "kjv_nt", "var(--s1)"),
    ("Josephus, Antiquities I-XI", "translations:josephus_antiquities_old_testament_times",
     "var(--s1)"),
    ("The Late War (1816)", "decoys:late_war_1816", "var(--s1)"),
    ("View of the Hebrews (1825)", "decoys:view_of_the_hebrews_1825", "var(--s1)"),
    ("Sermons 1800-1829, pooled", "sermons_pooled", "var(--s1)"),
]  # fmt: skip


def figure() -> str:
    r = json.loads(RESULT.read_text())
    c = r["A_counts"]
    n = len(r["A_habits"]["listed"])
    x0, x1, rh = 270, 520, 20
    out, y = [], 4
    for row in ROWS:
        if isinstance(row, str):
            y += 6
            out.append(f'<text x="8" y="{y + 12}" font-weight="700">{row}</text>')
            y += rh
            continue
        label, key, colour = row
        d = c[key]
        s, p = d["single_total"], d["phrase_total"]
        share = s / (s + p) if s + p else 0
        bold = ' font-weight="700" fill="var(--text)"' if colour == "var(--s3)" else ""
        out.append(
            f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end"{bold}>{label}</text>'
            f'<rect x="{x0}" y="{y + 3}" width="{x1 - x0}" height="13" fill="var(--surface-2)"/>'
            f'<rect x="{x0}" y="{y + 3}" width="{(x1 - x0) * share:.1f}" height="13" '
            f'fill="{colour}"><title>{label}: single word {s}, phrase {p}</title></rect>'
            f'<text x="{x1 + 8}" y="{y + 13}" fill="var(--text-2)">{s:,} to {p:,}</text>'
        )
        y += rh
    y += 4
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="var(--text-3)"/>')
    for t in (0, 0.5, 1):
        out.append(
            f'<text x="{x0 + (x1 - x0) * t:.1f}" y="{y + 15}" text-anchor="middle" '
            f'fill="var(--text-3)">{t:.0%}</text>'
        )
    out.append(
        f'<text x="{(x0 + x1) / 2:.1f}" y="{y + 29}" text-anchor="middle" fill="var(--text-3)">'
        "the single English word, as a share of word and phrase</text>"
    )
    svg = (
        f'<svg viewBox="0 0 640 {y + 36}" width="100%" role="img" aria-label="Single English '
        'words against the Hebrew Bible phrases they replace, by text">' + "".join(out) + "</svg>"
    )
    return (
        '<figure class="fig"><h4>A Hebrew phrase, or one English word?</h4>'
        f'<p class="sub">{n} habits like "father and mother" against "parents", pooled. Right: '
        "single word to phrase.</p>" + svg + "<figcaption>The habits are the words two AI models "
        "(simulated judging) both said the Hebrew Bible puts as a phrase, with the phrase found "
        "in the King James Old Testament at least three times. Source: "
        "data/lab/translation/hebrew_vocabulary/whats_left.json.</figcaption></figure>"
    )
