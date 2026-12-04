"""BOM-110: how many of the book's 57 non-biblical place names find a match near each centre."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/placenames/result.json")

# (key in named_regions, label); Palmyra and the typical region come from the book's own set
NAMED = [
    ("jerusalem", "Jerusalem"),
    ("dublin", "Dublin"),
    ("guatemala_city", "Guatemala City"),
    ("merida", "Mérida, Yucatán"),
    ("edinburgh", "Edinburgh"),
    ("london", "London"),
    ("mexico_city", "Mexico City"),
]


def _rows(res: dict) -> list[tuple[str, float, str]]:
    m = res["by_threshold"]["strict"]["modern"]["500"]
    b = m["sets"]["book_of_mormon"]
    rows = [
        ("Palmyra, New York", b["local_share"], "var(--s3)"),
        (
            f"Typical region (median of {b['regions_compared']})",
            b["median_region_share"],
            "var(--neutral)",
        ),
    ]
    rows += [(lab, m["named_regions"][k]["book_of_mormon_share"], "var(--s1)") for k, lab in NAMED]
    return rows


def _svg(res: dict) -> str:
    rows = _rows(res)
    n = len(res["book_of_mormon_list"]["places"])
    x0, bw, rh, top = 200, 330, 24, 10
    vmax = 0.2
    h = top + rh * len(rows) + 34
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of the Book of '
        "Mormon's non-biblical place names that match a place name near Palmyra, near a typical "
        'region, and near seven named cities">'
    ]
    for k, (lab, share, col) in enumerate(rows):
        y = top + k * rh
        w = bw * share / vmax
        out.append(f'<text x="{x0 - 8}" y="{y + 15}" text-anchor="end">{lab}</text>')
        out.append(f'<rect x="{x0}" y="{y + 4}" width="{w:.1f}" height="14" fill="{col}"/>')
        out.append(
            f'<text x="{x0 + w + 6:.1f}" y="{y + 15}" fill="var(--text-2)">'
            f"{round(share * n)} of {n}</text>"
        )
    base = top + rh * len(rows) + 4
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    for t in (0, 0.05, 0.1, 0.15, 0.2):
        tx = x0 + bw * t / vmax
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{base}" y2="{base + 4}" stroke="var(--text)"/>'
            f'<text x="{tx:.1f}" y="{base + 17}" text-anchor="middle" font-size="11">'
            f"{t:.0%}</text>"
        )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    b = res["by_threshold"]["strict"]["modern"]["500"]["sets"]["book_of_mormon"]
    return (
        '<figure class="fig"><h4>Palmyra is not special for these names</h4>'
        '<p class="sub">Share of the book\'s 57 non-biblical place names that match a place name '
        "near each centre, by the strict spelling rule.</p>"
        + _svg(res)
        + f"<figcaption>Palmyra: within 500 km. {b['regions_at_or_above_local']} of the "
        f"{b['regions_compared']} English-speaking comparison regions do as well or better. Each "
        "named city's region is drawn to hold as many place names as the circle around Palmyra, "
        "so it reaches further where names are sparse. Today's place names (GeoNames). From "
        "the place-names result file (data/lab/setting/placenames/result.json).</figcaption>"
        "</figure>"
    )
