"""BOM-113: Roper's items by when the criticism was first raised, as he counts them and as read."""

from __future__ import annotations

import json
from pathlib import Path

JUDGED = Path("data/lab/setting/anachronisms/judged.json")

ERAS = [
    ("1830-1844", "raised 1830-1844"),
    ("1845-1965", "raised 1845-1965"),
    ("1966-2024 (by elimination: absent from figures 64-67)", "raised 1966-2024"),
]
SERIES = [
    ("roper", "Roper: confirmed", "var(--neutral)"),
    ("loose", "read: attested anywhere (loose)", "var(--s1)"),
    ("strict", "read: Mesoamerica, in period (strict)", "var(--s3)"),
]


def _svg(j: dict) -> str:
    era = j["book_of_mormon"]["by_era_first_raised"]
    gw, bw, x0, base, top = 190, 44, 60, 190, 20

    def y(v: float) -> float:
        return base - (base - top) * v

    out = [
        '<svg viewBox="0 0 640 240" width="100%" role="img" aria-label="Share of Roper\'s items '
        "confirmed, by when the criticism was first raised: Roper's count, the loose reading and "
        'the strict reading">'
    ]
    for t in (0, 0.25, 0.5, 0.75, 1):
        out.append(
            f'<line x1="{x0}" x2="{x0 + gw * 3}" y1="{y(t):.1f}" y2="{y(t):.1f}" '
            f'stroke="var(--neutral)" stroke-opacity="0.4"/><text x="{x0 - 6}" '
            f'y="{y(t) + 4:.1f}" text-anchor="end" font-size="11">{t:.0%}</text>'
        )
    for g, (key, lab) in enumerate(ERAS):
        e = era[key]
        vals = {
            "roper": e["roper_confirmed"] / e["n"],
            "loose": e["loose_share"],
            "strict": e["strict_share"],
        }
        gx = x0 + g * gw + (gw - 3 * bw - 8) / 2
        for s, (sk, _name, col) in enumerate(SERIES):
            v = vals[sk]
            bx = gx + s * (bw + 4)
            out.append(
                f'<rect x="{bx:.1f}" y="{y(v):.1f}" width="{bw}" height="{base - y(v):.1f}" '
                f'fill="{col}"/><text x="{bx + bw / 2:.1f}" y="{y(v) - 4:.1f}" '
                f'text-anchor="middle" font-size="11">{v:.0%}</text>'
            )
        out.append(
            f'<text x="{x0 + g * gw + gw / 2:.1f}" y="{base + 18}" text-anchor="middle">{lab}'
            f'</text><text x="{x0 + g * gw + gw / 2:.1f}" y="{base + 32}" text-anchor="middle" '
            f'font-size="11" fill="var(--text-3)">{e["n"]} items</text>'
        )
    out.append(f'<line x1="{x0}" x2="{x0 + gw * 3}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    j = json.loads(JUDGED.read_text())
    leg = "".join(
        f'<span><i style="background:{col}"></i>{name}</span>' for _k, name, col in SERIES
    )
    return (
        '<figure class="fig"><h4>Later criticisms are met more often</h4>'
        '<p class="sub">Roper\'s 227 items, grouped by when the criticism was first raised.</p>'
        f'<div class="legend">{leg}</div>' + _svg(j) + "<figcaption>The newest group is found "
        "by elimination from Roper's charts, so its edges are approximate. Simulated judging by "
        "an AI model. From the anachronism reading "
        "(data/lab/setting/anachronisms/judged.json).</figcaption></figure>"
    )
