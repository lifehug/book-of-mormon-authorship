"""BOM-122: the book's real Isaiah changes against made-up ones, found in print before 1830."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/isaiah_variants/result_v2.json")
REAL, FAKE = "var(--s1)", "var(--neutral)"


def figure() -> str:
    res = json.loads(RESULT.read_text())["book_of_mormon"]
    bom = res["strict"]["groups"]
    ser = res["controls"]["sermons_1820s"]["strict"]["groups"]
    rows = [
        ("Book of Mormon", "in any book", bom["any_work"]),
        ("", "in any printing of Lowth", bom["lowth"]),
        ("", "in Clarke's commentary", bom["clarke_isaiah"]),
        ("60 sermons of the 1820s", "in any book", ser["any_work"]),
    ]
    x0, bw, top, gh, gap = 230, 300, 22, 40, 26
    ys, y = [], top
    for k, (who, _, _) in enumerate(rows):
        y += gap if who and k else 0
        ys.append(y)
        y += gh
    h = y + 32

    def x(v: float) -> float:
        return x0 + bw * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of real and '
        "made-up Isaiah changes found in print before 1830, for the Book of Mormon and for 1820s "
        'sermons">'
    ]
    for k, (who, where, g) in enumerate(rows):
        y = ys[k]
        if who:
            out.append(f'<text x="8" y="{y - 4}" font-weight="700">{who}</text>')
        out.append(f'<text x="{x0 - 8}" y="{y + 16}" text-anchor="end">{where}</text>')
        for j, (share, n, of, col) in enumerate(
            [
                (g["reading_share"], g["readings_found"], g["of_readings"], REAL),
                (g["decoy_share"], g["decoys_found"], g["of_decoys"], FAKE),
            ]
        ):
            yy = y + 4 + j * 13
            out.append(
                f'<rect x="{x0}" y="{yy}" width="{max(bw * share, 1):.1f}" height="11" '
                f'fill="{col}"/>'
                f'<text x="{x(share) + 6:.1f}" y="{yy + 10}" font-size="11" '
                f'fill="var(--text-2)">{share:.0%} ({n:,} of {of:,})</text>'
            )
    base = ys[-1] + gh - 4
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{base}" y2="{base + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{base + 17}" text-anchor="middle" '
            f'font-size="11">{t:.0%}</text>'
        )
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>Were the book\'s Isaiah changes already in print?</h4>'
        '<p class="sub">Each change the book makes to the King James Isaiah, searched in every '
        "book printed before 1830, beside made-up changes searched the same way.</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>real changes</span>'
        '<span><i style="background:var(--neutral)"></i>made-up changes (what chance gives)'
        "</span></div>"
        + "".join(out)
        + "<figcaption>A source would show as real changes found far more often than made-up "
        "ones. Clarke matches the two at the same rate. The sermons are a comparison: preachers "
        "quoting Isaiah loosely, whose changes are mostly already in print. Readings of six words "
        "or more. Source: data/lab/reruns/isaiah_variants/result_v2.json.</figcaption></figure>"
    )
