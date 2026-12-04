"""BOM-103: the shape of the religious library by decade, which sank the first design."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/debates/check.json")


def _svg(by: dict) -> str:
    decades = sorted(by, key=int)
    top_v = max(by.values())
    x0, x1, base, hmax = 40, 630, 170, 140
    bw = (x1 - x0) / len(decades)
    out = [
        '<svg viewBox="0 0 640 200" width="100%" role="img" aria-label="Religious passages in '
        'the library by decade, 1640s to 1820s">'
    ]
    for v in (1_000_000, 2_000_000, 3_000_000):
        y = base - hmax * v / top_v
        out.append(
            f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="var(--surface-2)"/>'
            f'<text x="{x0 - 4}" y="{y + 4:.1f}" text-anchor="end" font-size="11" '
            f'fill="var(--text-3)">{v // 1_000_000}M</text>'
        )
    for k, d in enumerate(decades):
        v = by[d]
        h = hmax * v / top_v
        x = x0 + k * bw
        out.append(
            f'<rect x="{x + 3:.1f}" y="{base - h:.1f}" width="{bw - 6:.1f}" height="{h:.1f}" '
            f'fill="var(--s1)"><title>{d}s: {v:,} passages</title></rect>'
        )
        if k % 2 == 0 or d == decades[-1]:
            out.append(
                f'<text x="{x + bw / 2:.1f}" y="{base + 16}" text-anchor="middle" '
                f'font-size="11">{d}s</text>'
            )
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    g = json.loads(RESULT.read_text())["gallery"]
    by = g["passages_by_decade"]
    mid = [by[d] for d in ("1710", "1720", "1730", "1740", "1750", "1760", "1770")]
    return (
        '<figure class="fig"><h4>The library is lopsided</h4>'
        '<p class="sub">Passages of religious print in the library, by decade printed.</p>'
        + _svg(by)
        + f"<figcaption>{g['passages']:,} passages from {g['works']:,} religious works. The "
        f"1820s hold {by['1820']:,}; each decade from the 1710s to the 1770s holds "
        f"{min(mid):,} to {max(mid):,}. Hover a bar for its count. Source: "
        "data/lab/debates/check.json.</figcaption></figure>"
    )
