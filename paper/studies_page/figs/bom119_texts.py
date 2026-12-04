"""BOM-119: the "did" rate of the Book of Mormon beside named texts and groups."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/emode_syntax/result.json")

# (label, key in "named", colour); a None key starts a new section with that label.
ROWS = [
    ("Bible-style books and the Bible", None, None),
    ("Book of Mormon (1830)", "book_of_mormon", "var(--s3)"),
    ("Chronicles of Eri, vol. 2 (1822)", "eri/institutional_books:32044090306911", "var(--s1)"),
    ("Chronicles of Andrew (1815)", "wordtree/Chronicles of Andrew - Jesse Denson - 1815",
     "var(--s1)"),
    ("Chronicles of Eri, vol. 1 (1822)", "eri/internet_archive:chronicleserior01ocogoog",
     "var(--s1)"),
    ("American Chronicles (1775)",
     "wordtree/The First Book of the American Chronicles - John Leacock - 1775", "var(--s1)"),
    ("King James Bible", "kjv", "var(--neutral)"),
    ("The Late War (1816)", "wordtree/The Late War - Gilbert Hunt - 1816", "var(--s1)"),
    ("First Book of Napoleon (1809)", "wordtree/The First Book of Napoleon - 1809", "var(--s1)"),
    ("Joseph Smith's other texts", None, None),
    ("Revelations, 1831", "revelations-later-1831", "var(--s2)"),
    ("Book of Moses manuscript 2", "dictated-ot_revision_2", "var(--s2)"),
    ("Book of Moses manuscript 1", "dictated-ot_revision_1", "var(--s2)"),
    ("Revelations, 1828-1829", "js-1828-1829-revelations", "var(--s2)"),
    ("Book of Abraham (1842)", "dictated-abraham_1842", "var(--s2)"),
    ("Letters, 1829-1833", "js-letters-1829-1833-all", "var(--s2)"),
    ("1832 history", "js-1832-history", "var(--s2)"),
]  # fmt: skip


def figure() -> str:
    res = json.loads(RESULT.read_text())
    named = res["named"]
    groups = res["library"]["groups"]
    x0, x1, rh, top_rate = 210, 560, 20, 0.2

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v / top_rate

    out, y = [], 8
    for label, key, colour in ROWS:
        if key is None:
            y += 8
            out.append(f'<text x="8" y="{y + 12}" font-weight="700">{label}</text>')
            y += rh
            continue
        v = named[key]["rates"]["did_rate"]
        past = named[key]["counts"]["past"]
        weight = ' font-weight="700" fill="var(--text)"' if key == "book_of_mormon" else ""
        out.append(f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end"{weight}>{label}</text>')
        out.append(
            f'<rect x="{x0}" y="{y + 3}" width="{max(x(v) - x0, 1.5):.1f}" height="13" '
            f'fill="{colour}"><title>{label}: {v:.1%} of {past:,} simple past tenses plus '
            '"did"</title></rect>'
            f'<text x="{max(x(v), x0 + 1.5) + 5:.1f}" y="{y + 13}" fill="var(--text-3)">'
            f"{v:.1%}</text>"
        )
        y += rh
    y += 6
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="var(--text-3)"/>')
    for t in (0, 0.05, 0.10, 0.15, 0.20):
        out.append(
            f'<text x="{x(t):.1f}" y="{y + 16}" text-anchor="middle" fill="var(--text-3)">'
            f"{t:.0%}</text>"
        )
    bom = named["book_of_mormon"]["rates"]["did_rate"]
    out.append(
        f'<line x1="{x(bom):.1f}" x2="{x(bom):.1f}" y1="8" y2="{y}" stroke="var(--s3)" '
        'stroke-dasharray="3 3"/>'
    )
    h = y + 26
    svg = (
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of past tenses '
        "with did in the Book of Mormon, Bible-style books, the King James Bible and Joseph "
        "Smith's other texts\">" + "".join(out) + "</svg>"
    )
    bs, tr, se = (
        groups["bible_style_list"]["did_rate"],
        groups["translation_marked_1780_1830"]["did_rate"],
        groups["sermons_1780_1830"]["did_rate"],
    )
    return (
        '<figure class="fig"><h4>Who else says "they did go"?</h4>'
        '<p class="sub">Share of past tenses written with "did", the Book of Mormon beside '
        "Bible-style books and Joseph Smith's other texts.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s1)"></i>Bible-style books</span>'
        '<span><i style="background:var(--neutral)"></i>King James Bible</span>'
        '<span><i style="background:var(--s2)"></i>Joseph Smith\'s other texts</span></div>'
        + svg
        + f"<figcaption>For scale: the {bs['n']} Bible-style books in the library list have a "
        f"median of {bs['median']:.1%}, none reaching the Book of Mormon; {tr['n']} books marked "
        f"as translations (1780-1830), {tr['median']:.1%}, none reaching it; {se['n']:,} sermons "
        f"(1780-1830), {se['median']:.1%}, {se['at_or_above']} reaching it. Source: "
        "data/lab/reruns/emode_syntax/result.json.</figcaption></figure>"
    )
