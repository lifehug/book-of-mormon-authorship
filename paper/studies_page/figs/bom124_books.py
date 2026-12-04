"""BOM-124: New Testament-only phrases book by book, in the order the books were dictated."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/new_testament_wording/result.json")
DICTATION = ["Mosiah", "Alma", "Helaman", "3 Nephi", "4 Nephi", "Mormon", "Ether", "Moroni",
             "1 Nephi", "2 Nephi", "Jacob", "Enos", "Jarom", "Omni", "Words of Mormon"]  # fmt: skip
AFTER_CHRIST = {"3 Nephi", "4 Nephi", "Mormon", "Moroni"}


def _svg(res: dict) -> str:
    r = res["results"][str(res["primary_threshold"])]
    books = r["bom_by_book"]
    sermon = r["placement"]["sermons"]["p50"]
    x0, bw, top, rh, mx = 120, 300, 22, 20, 350
    h = top + rh * len(DICTATION) + 28

    def x(v: float) -> float:
        return x0 + bw * v / mx

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="New Testament-only '
        'phrase rate for each book of the Book of Mormon in the order dictated">',
        f'<text x="{x0 + bw + 10}" y="14" fill="var(--text-3)" font-size="11">words</text>',
    ]
    bottom = top + rh * len(DICTATION)
    for k, b in enumerate(DICTATION):
        o = books[b]["outside_quotation"]
        y = top + k * rh
        col = "var(--s1)" if b in AFTER_CHRIST else "var(--s3)"
        out.append(
            f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end">{b}</text>'
            f'<rect x="{x0}" y="{y + 3}" width="{x(o["nt_per_10k"]) - x0:.1f}" height="13" '
            f'fill="{col}"><title>{b}: {o["nt_hits"]} phrases in {o["words"]:,} words</title>'
            f'</rect><text x="{x(o["nt_per_10k"]) + 5:.1f}" y="{y + 13}" font-size="11" '
            f'fill="var(--text-2)">{o["nt_per_10k"]:.0f}</text>'
            f'<text x="{x0 + bw + 10}" y="{y + 13}" font-size="11" '
            f'fill="var(--text-3)">{o["words"]:,}</text>'
        )
    s0 = top + DICTATION.index("1 Nephi") * rh
    bx = x0 + bw + 62
    out.append(
        f'<line x1="{x0}" x2="{x0 + bw + 50}" y1="{s0 + 1}" y2="{s0 + 1}" '
        'stroke="var(--text)" stroke-dasharray="3 3"/>'
        f'<line x1="{bx}" x2="{bx}" y1="{s0 + 3}" y2="{bottom - 4}" stroke="var(--neutral)"/>'
        f'<text x="{bx + 8}" y="{s0 + 16}">the small plates,</text>'
        f'<text x="{bx + 8}" y="{s0 + 30}">dictated last,</text>'
        f'<text x="{bx + 8}" y="{s0 + 44}" fill="var(--text-3)">June 1829</text>'
    )
    xs = x(sermon)
    out.append(
        f'<line x1="{xs:.1f}" x2="{xs:.1f}" y1="{top}" y2="{bottom}" stroke="var(--text)" '
        f'stroke-dasharray="2 3"/><text x="{xs:.1f}" y="{bottom + 14}" text-anchor="middle" '
        f'font-size="11">typical sermon ({sermon:.0f})</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    return (
        '<figure class="fig"><h4>Book by book, in the order dictated</h4>'
        '<p class="sub">New Testament-only phrases per 10,000 words, outside the long Bible '
        "quotations.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>set before Christ\'s '
        'visit</span><span><i style="background:var(--s1)"></i>set at or after it</span></div>'
        + _svg(res)
        + "<figcaption>Short books rest on few words (the right-hand column), so their rates "
        "move a lot by chance. 1830 edition. From "
        "data/lab/reruns/new_testament_wording/result.json.</figcaption></figure>"
    )
