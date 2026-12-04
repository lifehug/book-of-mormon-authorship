"""BOM-128: the joined saying by decade, beside how much the library holds from each decade."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/joined_phrases/pair_table.json")
PAIR = ("eat drink and be merry", "for to morrow we die")


def _svg(res: dict) -> str:
    lib = res["works_by_decade"]
    decs = sorted(lib, key=int)
    pair = next(p for p in res["pairs"] if (p["a"], p["b"]) == PAIR)
    held = {d: pair["by_decade"][d]["works"] for d in decs}
    x0, x1 = 70, 630
    bw = (x1 - x0) / len(decs)
    t1, h1 = 34, 80  # library panel
    t2, h2 = t1 + h1 + 40, 90  # saying panel
    base1, base2 = t1 + h1, t2 + h2
    mx1 = max(lib.values())
    mx2 = max(held.values())
    h = base2 + 34
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Works in the library '
        "by decade, 1640s to 1820s, and the works that print eat, drink and be merry joined to "
        'for to-morrow we die">',
        f'<text x="{x0}" y="{t1 - 12}" font-weight="700">Works in the library</text>',
        f'<text x="{x0}" y="{t2 - 12}" font-weight="700">Works printing the joined saying</text>',
    ]
    for k, d in enumerate(decs):
        bx = x0 + k * bw + 3
        hh = h1 * lib[d] / mx1
        out.append(
            f'<rect x="{bx:.1f}" y="{base1 - hh:.1f}" width="{bw - 6:.1f}" height="{hh:.1f}" '
            f'fill="var(--neutral)"><title>{d}s: {lib[d]:,} works</title></rect>'
        )
        n = held[d]
        hh = h2 * n / mx2
        if n:
            out.append(
                f'<rect x="{bx:.1f}" y="{base2 - hh:.1f}" width="{bw - 6:.1f}" '
                f'height="{hh:.1f}" fill="var(--s1)"><title>{d}s: {n} of {lib[d]:,} works'
                "</title></rect>"
                f'<text x="{bx + (bw - 6) / 2:.1f}" y="{base2 - hh - 4:.1f}" '
                f'text-anchor="middle" font-size="11">{n}</text>'
            )
        if k % 2 == 0:
            out.append(
                f'<text x="{bx + (bw - 6) / 2:.1f}" y="{base2 + 16}" text-anchor="middle" '
                f'font-size="11">{d}s</text>'
            )
    for base in (base1, base2):
        out.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    out.append(
        f'<text x="{x0 - 6}" y="{base1 - h1 + 10}" text-anchor="end" font-size="11" '
        f'fill="var(--text-3)">{mx1:,}</text>'
        f'<text x="{x0 - 6}" y="{base1}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">0</text>'
    )
    first = pair["earliest"]["year"]
    k = decs.index(str(first // 10 * 10))
    fx = x0 + k * bw + bw / 2
    out.append(
        f'<line x1="{fx:.1f}" x2="{fx:.1f}" y1="{base2 - 44}" y2="{base2 - 22}" '
        'stroke="var(--text)"/>'
        f'<text x="{fx - 4:.1f}" y="{base2 - 50}" font-size="11">first in print here, '
        f"{first}</text>"
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    pair = next(p for p in res["pairs"] if (p["a"], p["b"]) == PAIR)
    others = [p for p in res["pairs"] if (p["a"], p["b"]) != PAIR]
    none = all(p["works"] == 0 for p in others)
    return (
        '<figure class="fig"><h4>"Eat, drink, and be merry, for to-morrow we die" in print</h4>'
        '<p class="sub">Top: how many works the library holds from each decade. Bottom: how many '
        "of them print the two King James phrases within 25 words of each other.</p>"
        + _svg(res)
        + f"<figcaption>{pair['works']} works in all, of {res['library_works']:,}, Book of Mormon "
        'copies left out. Word-for-word match, so spellings such as "tomorrow" are not counted. '
        + (
            f"The chapter's other {len(others)} joined pairs counted the same way are in no work. "
            if none
            else ""
        )
        + "From data/lab/reruns/joined_phrases/pair_table.json.</figcaption></figure>"
    )
