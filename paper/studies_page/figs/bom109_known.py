"""BOM-109: how firmly each known text sides with its own world (the third design's check)."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/three_worlds3/result.json")
BAR = 0.9  # a text must stay alone in the lead in at least this share of resamples

TEXTS = [
    ("kjv_kings", "1 and 2 Kings"),
    ("josephus_wars_whiston", "Josephus, War"),
    ("view_of_the_hebrews_1825", "View of the Hebrews"),
    ("spalding_manuscript_story", "Spalding's manuscript"),
    ("bernal_diaz_keatinge_1800", "Bernal Díaz"),
    ("brinton_annals_cakchiquels_1885", "Annals of the Cakchiquels"),
    ("mathews_behemoth_1839", "Mathews, Behemoth"),
]
WORLD = {
    "near_east": ("the Bible's Near East", "var(--s1)"),
    "mesoamerica": ("ancient Mexico", "var(--s3)"),
    "america_1820s": ("America as the 1820s pictured it", "var(--s2)"),
}


def _pct(v: float) -> str:
    """Whole percent, halves rounded up; above 99 percent shown as such."""
    return ">99%" if v > 0.99 else f"{int(v * 100 + 0.5)}%"


def _svg(res: dict) -> str:
    known = res["check"]["known"]
    x0, bw, rh, top = 200, 380, 26, 22
    bottom = top + rh * len(TEXTS) + 4
    h = bottom + 40

    def x(v: float) -> float:
        return x0 + bw * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="For each text whose '
        "world is known, the share of resamples in which its own world stays alone in the lead, "
        'against a bar of 90 percent">'
    ]
    out.append(
        f'<rect x="{x(BAR):.1f}" y="{top - 4}" width="{x(1) - x(BAR):.1f}" '
        f'height="{bottom - top + 4}" fill="var(--surface-2)"/>'
        f'<text x="{x(1):.1f}" y="{top - 9}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">pass: 90% or more</text>'
    )
    for k, (key, lab) in enumerate(TEXTS):
        t = known[key]
        own = t["own_world"]
        share = t["resample_lead_share"].get(own, 0.0)
        name, col = WORLD[own]
        y = top + k * rh
        out.append(f'<text x="{x0 - 8}" y="{y + 15}" text-anchor="end">{lab}</text>')
        out.append(
            f'<rect x="{x0}" y="{y + 4}" width="{x(share) - x0:.1f}" height="14" fill="{col}">'
            f"<title>{lab} ({name}): alone in the lead in {share:.0%} of resamples, lead "
            f"{t['lead']}</title></rect>"
        )
        out.append(
            f'<text x="{x(share) + 6:.1f}" y="{y + 15}" fill="var(--text-2)" font-size="11">'
            f"{_pct(share)}</text>"
        )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for v in (0, 0.25, 0.5, 0.75, 1):
        out.append(
            f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(v):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{v:.0%}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">share of 2,000 resamples in which the text\'s own world leads '
        "alone</text>"
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    leg = "".join(
        f'<span><i style="background:{col}"></i>{name}</span>' for name, col in WORLD.values()
    )
    return (
        '<figure class="fig"><h4>Every known text leans the right way; half lean too lightly</h4>'
        '<p class="sub">Texts whose world is known, scored on the features where the three '
        "worlds disagree. Colour is the text's own world.</p>"
        f'<div class="legend">{leg}</div>' + _svg(res) + "<figcaption>Gage's <i>The "
        "English-American</i> (1648), an outsider's account of Mexico, is left out: it only had "
        "to beat the 1820s picture, and did. The Book of Mormon was not scored, because the "
        "check missed. Simulated judging by two AI models. From the three-worlds result file "
        "(data/lab/setting/three_worlds3/result.json).</figcaption></figure>"
    )
