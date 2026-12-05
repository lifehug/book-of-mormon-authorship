"""BOM-107: Welch's and Parry's published chiasms against library passages of the same length.

For each group of published chiasms (Welch's and Parry's chosen Book of Mormon examples, Parry's
whole index of 360, and the Bible examples the same authors give): the share whose mirror run is
reached by at most 5 percent of library passages of the same length (chance gives 5 percent),
and how many go deeper in mirror order than in plain order, and the other way. Numbers come from
data/lab/reruns/chiasmus/published.json (python -m lab.chiasmus published).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/chiasmus/published.json")
ROWS = [
    ("summary_bom_selected", "Book of Mormon, chosen examples"),
    ("summary_bom_parry2007", "Book of Mormon, Parry's index"),
    ("summary_kjv", "Bible, their examples"),
]


def _plain_deeper(res: dict, key: str) -> int:
    def pick(k: str, v: dict) -> bool:
        if key == "summary_bom_parry2007":
            return k.startswith("parry2007:")
        if key == "summary_kjv":
            return v.get("book") == "kjv"
        return v.get("book") == "bom" and not k.startswith("parry2007:")

    return sum(
        1
        for k, v in res["items"].items()
        if "own_scale" in v and pick(k, v) and v["deepest_parallel"] > v["deepest_inverted"]
    )


def figure() -> str:
    res = json.loads(RESULT.read_text())
    x0, x1, rh, top = 300, 600, 44, 30
    h = top + rh * len(ROWS) + 24

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of published '
        'chiasms rarer than 95 percent of library passages of the same length">'
    ]
    out.append(
        f'<line x1="{x(0.05):.1f}" x2="{x(0.05):.1f}" y1="{top - 10}" y2="{h - 20}" '
        'stroke="var(--text-3)" stroke-dasharray="2 3"/>'
        f'<text x="{x(0.05) + 4:.1f}" y="{top - 14}" font-size="11" fill="var(--text-3)">'
        "chance: 5%</text>"
    )
    y = top
    for key, label in ROWS:
        s = res[key]
        share = s["share_rare"]
        cy = y + 10
        out.append(
            f'<text x="0" y="{cy + 4}">{label}</text>'
            f'<text x="0" y="{cy + 20}" font-size="11" fill="var(--text-3)">{s["items"]} '
            f"passages; mirror deeper than plain in {s['deeper_inverted_than_parallel']}, "
            f"plain deeper in {_plain_deeper(res, key)}</text>"
            f'<rect x="{x0}" y="{cy - 7}" width="{x1 - x0}" height="14" fill="var(--surface-2)"/>'
            f'<rect x="{x0}" y="{cy - 7}" width="{max(x(share) - x0, 2):.1f}" height="14" '
            f'fill="var(--s3)"><title>{s["rare_in_library"]} of {s["items"]}</title></rect>'
            f'<text x="{x(share) + 6:.1f}" y="{cy + 4}" fill="var(--text-2)">{share:.0%}</text>'
        )
        y += rh
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>Published chiasms, with a base rate</h4>'
        '<p class="sub">Share of each group whose mirror pattern, by the fixed rule, is reached '
        "by at most 5 percent of library passages of the same length.</p>"
        + "".join(out)
        + "<figcaption>Library passages: 300 per item, cut at the item's length from 300 library "
        "books of 1650 to 1830. Sources: Welch 1969, 1995 and 2002; Parry 2007 (index of poetic "
        "forms) and 2020. Data: data/lab/reruns/chiasmus/published.json.</figcaption></figure>"
    )
