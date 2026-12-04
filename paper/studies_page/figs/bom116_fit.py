"""BOM-116: how much of the earth each known text's map fits (the second design's check)."""

from __future__ import annotations

import json
from pathlib import Path

CHECK = Path("data/lab/setting/geography2/check.json")

TEXTS = [
    ("kjv_narrative", "The Bible's narrative books"),
    ("josephus_war", "Josephus, The Jewish War"),
    ("hunt_late_war_1816", "The Late War (1816)"),
    ("xenophon_1813", "Xenophon's march"),
    ("lewis_clark_1814", "Lewis and Clark"),
]
BAR = 0.05  # the check's bar: a text may fit at most this share of the earth's circles


def _svg(chk: dict) -> str:
    x0, bw, rh, top = 290, 290, 26, 22
    bottom = top + rh * len(TEXTS) + 4
    h = bottom + 40

    def x(v: float) -> float:
        return x0 + bw * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of the earth\'s '
        "circles on which each known text's map holds, against a bar of 5 percent\">"
    ]
    out.append(
        f'<rect x="{x0}" y="{top - 4}" width="{x(BAR) - x0:.1f}" height="{bottom - top + 4}" '
        'fill="var(--surface-2)"/>'
        f'<text x="{x0 + 2}" y="{top - 9}" font-size="11" fill="var(--text-3)">bar: 5% or less'
        "</text>"
    )
    for k, (key, lab) in enumerate(TEXTS):
        c = chk["part_a"][key]["count"]
        lit = c["readings"]["literal"]
        share = lit["pass"] / lit["windows"]
        y = top + k * rh
        out.append(
            f'<text x="{x0 - 8}" y="{y + 15}" text-anchor="end">{lab} '
            f'<tspan fill="var(--text-3)">({c["diameter_km"]:,} km)</tspan></text>'
        )
        out.append(
            f'<rect x="{x0}" y="{y + 4}" width="{max(x(share) - x0, 1.5):.1f}" height="14" '
            'fill="var(--s1)"/>'
        )
        out.append(
            f'<text x="{x(share) + 6:.1f}" y="{y + 15}" fill="var(--text-2)" font-size="11">'
            f"{lit['pass']} of {lit['windows']}</text>"
        )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (0, 0.25, 0.5, 0.75, 1):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t:.0%}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">share of the earth\'s circles on which the whole map holds</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    chk = json.loads(CHECK.read_text())
    return (
        '<figure class="fig"><h4>A map that fits everywhere tells you nothing</h4>'
        '<p class="sub">Texts whose setting is known, read the same way as the Book of Mormon '
        "was to be read. To pass, a text had to fit its own region and at most 5 percent of the "
        "earth.</p>"
        + _svg(chk)
        + "<figcaption>Each text's statements laid out on real coastlines, rivers and elevation, "
        "on circles of land the size its story covers. Xenophon and Lewis and Clark fail even on "
        "their own regions. Simulated reading by an AI model. From "
        "the geography check file (data/lab/setting/geography2/check.json).</figcaption>"
        "</figure>"
    )
