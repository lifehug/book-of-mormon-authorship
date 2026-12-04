"""BOM-130: how close each book the reader named sits to 2 Nephi 28, beside the Alma decoy."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/reruns/nephi28_sources/result.json")

# (group in the result file, key, label)
ROWS = [
    ("named", "scripture_inquiry", "Scripture Inquiry (1828)"),
    ("outside", "immoral_tendency_of_error", "Chapin, farewell sermon (1809)"),
    ("named", "epicurus_life_and_morals", "Life and Morals of Epicurus (1822)"),
    ("outside", "casse_authentic_narrative", "Casse, prisoner's memoir (1828)"),
    (None, "late", "Universalism works, 1780-1829 *"),
]
TICKS = [0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5]
LO, HI = 0.004, 0.6


def _share(res: dict, target: str, group: str | None, key: str) -> float:
    t = res["targets"][target]
    if group is None:
        return t["controls"][key]["meaning"]["median_top_share"]
    return t[group][key]["best"]["meaning"]["top_share"]


def _rare(res: dict, group: str | None, key: str) -> str:
    if group is None:
        return ""
    n = res["targets"]["target"][group][key]["best"]["rare"]["shared_rare_grams"]
    return str(n)


def _svg(res: dict) -> str:
    x0, x1, top, rh = 236, 560, 34, 30
    n = len(ROWS)
    bottom = top + rh * n

    def x(s: float) -> float:
        return x0 + (x1 - x0) * (math.log10(s) - math.log10(LO)) / (math.log10(HI) - math.log10(LO))

    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="How close each book '
        "the reader named sits to 2 Nephi 28 in meaning, as a share of the library, beside a "
        'war chapter of Alma">'
    ]
    out.append(
        f'<rect x="{x0}" y="{top}" width="{x(0.01) - x0:.1f}" height="{bottom - top}" '
        'fill="var(--surface-2)"/>'
        f'<text x="{x0 + 3}" y="{top - 8}" font-size="11" fill="var(--text-3)">top 1%</text>'
        f'<text x="{(x0 + x1) / 2:.1f}" y="14" text-anchor="middle" font-weight="700">'
        "Nearest in meaning: share of the library closer</text>"
        f'<text x="{x1 + 46}" y="14" text-anchor="middle" font-weight="700">rare</text>'
        f'<text x="{x1 + 46}" y="28" text-anchor="middle" font-size="11" '
        'fill="var(--text-3)">phrases</text>'
    )
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in TICKS:
        tx = x(t)
        lab = f"{t * 100:g}%"
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{tx:.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{lab}</text>'
        )
    out.append(
        f'<text x="{x1}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">further left = nearer (log scale)</text>'
    )
    for k, (group, key, label) in enumerate(ROWS):
        y = top + k * rh + rh / 2
        a = _share(res, "target", group, key)
        d = _share(res, "decoy", group, key)
        out.append(f'<text x="{x0 - 8}" y="{y + 5:.1f}" text-anchor="end">{label}</text>')
        out.append(
            f'<line x1="{x(min(a, d)):.1f}" x2="{x(max(a, d)):.1f}" y1="{y:.1f}" y2="{y:.1f}" '
            'stroke="var(--neutral)" stroke-width="2"/>'
        )
        for s, col, who in ((d, "var(--s3)", "Alma war chapter"), (a, "var(--s1)", "2 Nephi 28")):
            out.append(
                f'<circle cx="{x(s):.1f}" cy="{y:.1f}" r="6" fill="{col}">'
                f"<title>{label}, against {who}: top {s:.1%} of the library</title></circle>"
            )
        out.append(
            f'<text x="{x1 + 46}" y="{y + 5:.1f}" text-anchor="middle">{_rare(res, group, key)}'
            "</text>"
        )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    pops = res["populations"]
    t = res["targets"]["target"]
    return (
        '<figure class="fig"><h4>The named books, against the chapter and a decoy</h4>'
        '<p class="sub">How much of the library sits closer in meaning than each book does. '
        "A source should sit far to the left for 2 Nephi 28 and not for an unrelated chapter."
        "</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>2 Nephi 28</span>'
        '<span><i style="background:var(--s3)"></i>a war chapter of Alma (decoy)</span></div>'
        + _svg(res)
        + f"<figcaption>Meaning: the best-placed copy of each book among "
        f"{pops['meaning_gallery_kept_copies']:,} works. Rare phrases: how many of the chapter's "
        f"{t['rare_grams']} rare four-word runs the book shares. * The middle one of the "
        f"{t['controls']['late']['meaning']['placed']} Universalism works placed. From "
        "data/lab/reruns/nephi28_sources/result.json.</figcaption></figure>"
    )
