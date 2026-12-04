"""BOM-111: how close the book's inventory of things is to each world, with resampling ranges."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/inventory/result.json")

WORLDS = [
    ("near_east", "Bible and Josephus", "var(--s1)"),
    ("background", "Ordinary English books, 1790-1830", "var(--neutral)"),
    ("american", "American writing on Indians and antiquities", "var(--s2)"),
    ("mesoamerica", "Mesoamerica (native texts, Spanish chronicles)", "var(--s3)"),
]


def _svg(res: dict) -> str:
    p = res["book_of_mormon"]["placed"]["all_text/as_is"]
    ci = p["resampled"]["cosine_2.5_97.5"]
    x0, bw, rh, top = 300, 300, 30, 8
    hi = 0.7

    def x(v: float) -> float:
        return x0 + bw * v / hi

    bottom = top + rh * len(WORLDS) + 4
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Closeness of the Book '
        "of Mormon's inventory of things to four worlds, with the range over resampled item "
        'lists">'
    ]
    for k, (key, lab, col) in enumerate(WORLDS):
        y = top + k * rh
        v = p["scores"][key]
        lo, up = ci[key]
        out.append(f'<text x="{x0 - 8}" y="{y + 17}" text-anchor="end">{lab}</text>')
        out.append(f'<rect x="{x0}" y="{y + 5}" width="{x(v) - x0:.1f}" height="16" fill="{col}"/>')
        out.append(
            f'<line x1="{x(lo):.1f}" x2="{x(up):.1f}" y1="{y + 13}" y2="{y + 13}" '
            'stroke="var(--text)" stroke-width="1.5"/>'
            f'<line x1="{x(lo):.1f}" x2="{x(lo):.1f}" y1="{y + 8}" y2="{y + 18}" '
            'stroke="var(--text)"/>'
            f'<line x1="{x(up):.1f}" x2="{x(up):.1f}" y1="{y + 8}" y2="{y + 18}" '
            'stroke="var(--text)"/>'
        )
        out.append(f'<text x="{x(up) + 6:.1f}" y="{y + 17}" fill="var(--text-2)">{v:.2f}</text>')
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (0, 0.2, 0.4, 0.6):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t:.1f}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">closeness of inventory (1.0 = identical)</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    p = res["book_of_mormon"]["placed"]["all_text/as_is"]
    share = p["resampled"]["closest_share"]["near_east"]
    n = res["settings"]["bootstrap"]
    return (
        '<figure class="fig"><h4>Whose things does it name?</h4>'
        '<p class="sub">Closeness of the book\'s inventory of things to each world. The black '
        "line is the range over resampled item lists (middle 95 percent).</p>"
        + _svg(res)
        + f"<figcaption>The Bible's world is closest in {share:.1%} of {n:,} resamples of the "
        f"{res['lexicon']['items']:,}-item list. Whole 1830 text. From the inventory result "
        "file (data/lab/setting/inventory/result.json).</figcaption></figure>"
    )
