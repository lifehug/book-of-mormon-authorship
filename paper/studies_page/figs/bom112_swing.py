"""BOM-112: how the Dales' headline odds move when one assumption changes."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/dale_checklist/result.json")

ROWS = [
    ("headline_as_printed", "As they published"),
    ("cap_both", "Every weight capped at 2 to 1"),
    ("cap_positive", "Hits capped at 2 to 1, misses kept at 50"),
    ("drop_near_east", "Drop items also true of the Bible's world"),
    ("drop_generic", "Drop items true of most farming kingdoms"),
    ("drop_either_or_unclear", "Drop both, and the unclear ones"),
    ("one_per_category", "Count each of their six categories once"),
]


def _svg(res: dict) -> str:
    alt = res["alternatives"]
    x0, bw, rh, top = 270, 330, 26, 42
    lo, hi = -120, 40

    def x(v: float) -> float:
        return x0 + bw * (v - lo) / (hi - lo)

    bottom = top + rh * len(ROWS) + 4
    h = bottom + 44
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="The Dales\' odds that '
        'the book is fiction, as a power of ten, under seven different assumptions">'
    ]
    z = x(0)
    out.append(
        f'<line x1="{z:.1f}" x2="{z:.1f}" y1="{top - 8}" y2="{bottom}" stroke="var(--text)" '
        'stroke-dasharray="3 3"/>'
        f'<text x="{z:.1f}" y="{top - 12}" text-anchor="middle" font-size="11">even odds</text>'
        f'<text x="{x0}" y="{top - 30}" font-size="11" fill="var(--text-3)">&#8592; favours an '
        "ancient record</text>"
        f'<text x="{x0 + bw}" y="{top - 30}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">favours fiction &#8594;</text>'
    )
    for k, (key, lab) in enumerate(ROWS):
        a = alt[key]
        v = a["log10_probability_fiction"]
        y = top + k * rh + rh / 2
        col = "var(--s1)" if v < 0 else "var(--s3)"
        out.append(f'<text x="{x0 - 10}" y="{y + 4:.1f}" text-anchor="end">{lab}</text>')
        out.append(
            f'<line x1="{z:.1f}" x2="{x(v):.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{col}" '
            'stroke-width="2"/>'
            f'<circle cx="{x(v):.1f}" cy="{y:.1f}" r="6" fill="{col}"><title>{lab}: 10^'
            f"{v:.1f} ({a['n_positive']} items)</title></circle>"
        )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (-120, -80, -40, 0, 40):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">odds that the book is fiction, as a power of ten</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    n_even = res["alternatives"]["dependence_curve"]["n_eff_for_even_odds"]
    return (
        '<figure class="fig"><h4>One assumption at a time</h4>'
        '<p class="sub">The Dales\' own arithmetic, with one choice changed in each row.</p>'
        + _svg(res)
        + f"<figcaption>The result crosses even odds at about {n_even:.0f} truly independent "
        "items. Which items are also true of the Bible's world, or of farming kingdoms "
        "generally, was coded by an AI model from its own knowledge, with no second reader. "
        "From the checklist result file (data/lab/setting/dale_checklist/result.json)."
        "</figcaption></figure>"
    )
