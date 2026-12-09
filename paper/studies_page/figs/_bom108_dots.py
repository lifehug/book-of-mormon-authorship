"""BOM-108 helper (not a figure): two dot-and-range panels side by side, one row per name set.

Used by ``bom108_kjvdress`` and ``bom108_lateperiod``. Each row has a label, a sub-label and,
for each panel, (middle, low, high) shares; an optional band per panel shades a span.
"""

from __future__ import annotations

LAB_W, P1, P2, RH, TOP = 196, (204, 396), (446, 616), 34, 34


def pct(v: float) -> str:
    """10% and up to whole percents, below that one decimal."""
    return f"{v:.0%}" if v >= 0.095 else f"{v:.1%}"


def _x(v: float, panel: tuple[int, int], hi: float) -> float:
    return panel[0] + (panel[1] - panel[0]) * min(v, hi) / hi


def panels(rows, heads, limits, ticks, bands=(None, None), aria: str = "") -> str:
    """rows: (label, sub, colour, (mid, lo, hi), (mid, lo, hi), bold); heads: two panel titles;
    limits: each panel's top value; ticks: each panel's tick values; bands: (lo, hi, label)."""
    bottom = TOP + RH * len(rows)
    h = bottom + 26
    out = [f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="{aria}">']
    for panel, head, top, tks, band in zip((P1, P2), heads, limits, ticks, bands, strict=True):
        mid = (panel[0] + panel[1]) / 2
        out.append(
            f'<text x="{mid:.1f}" y="12" text-anchor="middle" font-weight="700" '
            f'fill="var(--text)">{head[0]}</text>'
            f'<text x="{mid:.1f}" y="26" text-anchor="middle" font-size="11" '
            f'fill="var(--text-3)">{head[1]}</text>'
        )
        if band:
            lo, hi, label = band
            out.append(
                f'<rect x="{_x(lo, panel, top):.1f}" y="{TOP}" '
                f'width="{_x(hi, panel, top) - _x(lo, panel, top):.1f}" height="{bottom - TOP}" '
                f'fill="var(--surface-2)"><title>{label}</title></rect>'
            )
        for t in tks:
            out.append(
                f'<line x1="{_x(t, panel, top):.1f}" x2="{_x(t, panel, top):.1f}" y1="{TOP}" '
                f'y2="{bottom}" stroke="var(--line)"/>'
                f'<text x="{_x(t, panel, top):.1f}" y="{bottom + 14}" text-anchor="middle" '
                f'font-size="11">{t:.0%}</text>'
            )
    for k, (label, sub, col, a, b, bold) in enumerate(rows):
        y = TOP + k * RH + RH / 2
        weight = ' font-weight="700" fill="var(--text)"' if bold else ""
        out.append(
            f'<text x="{LAB_W - 6}" y="{y - 1:.1f}" text-anchor="end"{weight}>{label}</text>'
            f'<text x="{LAB_W - 6}" y="{y + 11:.1f}" text-anchor="end" font-size="10" '
            f'fill="var(--text-3)">{sub}</text>'
        )
        for panel, top, (m, lo, hi) in zip((P1, P2), limits, (a, b), strict=True):
            out.append(
                f"<g><title>{label}: {m:.1%} (95% range {lo:.1%} to {hi:.1%})</title>"
                f'<rect x="{_x(lo, panel, top) - 2:.1f}" y="{y - 9:.1f}" '
                f'width="{_x(hi, panel, top) - _x(lo, panel, top) + 4:.1f}" height="18" '
                'fill="transparent"/>'
                f'<line x1="{_x(lo, panel, top):.1f}" x2="{_x(hi, panel, top):.1f}" '
                f'y1="{y:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="3" '
                'stroke-linecap="round"/>'
                f'<circle cx="{_x(m, panel, top):.1f}" cy="{y:.1f}" r="5.5" fill="{col}" '
                'stroke="var(--surface)" stroke-width="2"/>'
                f'<text x="{_x(m, panel, top):.1f}" y="{y - 9:.1f}" text-anchor="middle" '
                f'font-size="10.5" fill="var(--text-2)">{pct(m)}</text></g>'
            )
    out.append("</svg>")
    return "".join(out)
