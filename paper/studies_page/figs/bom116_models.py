"""BOM-116: each published model at its own placements, against the same places scattered."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/geography2/result_sourcebook.json")
SORENSON = "sorenson_1955"


def _rows(res: dict) -> list[tuple[str, dict]]:
    got = []
    for eid, m in res["models"].items():
        a = m["first"].get("rotations", {}).get("0", {}).get("book", {}).get("all", {})
        if "share" in a:
            got.append((eid, a))
    return sorted(got, key=lambda r: -r[1]["scattered_percentile"])


def _label(eid: str) -> str:
    parts = eid.split("_")
    return " ".join(p.capitalize() if not p[:1].isdigit() else p for p in parts)


def _svg(res: dict, bar: float) -> str:
    rows = _rows(res)
    x0, x1, h = 190, 600, 16

    def x(p: float) -> float:
        return x0 + (x1 - x0) * p / 100

    top = 22
    out = [
        f'<svg viewBox="0 0 640 {top + len(rows) * h + 30}" width="100%" role="img" '
        'aria-label="Percentile of each model among random placements of its own places">'
    ]
    for p in (0, 25, 50, 75, 100):
        out.append(
            f'<line x1="{x(p):.1f}" y1="{top - 4}" x2="{x(p):.1f}" y2="{top + len(rows) * h}" '
            f'stroke="var(--surface-2)"/><text x="{x(p):.1f}" y="{top - 8}" font-size="10" '
            f'text-anchor="middle" fill="var(--text-3)">{p}</text>'
        )
    out.append(
        f'<line x1="{x(bar):.1f}" y1="{top - 4}" x2="{x(bar):.1f}" y2="{top + len(rows) * h}" '
        'stroke="var(--s3)" stroke-dasharray="3 3"/>'
    )
    for i, (eid, a) in enumerate(rows):
        y = top + i * h + h / 2
        col = "var(--s2)" if eid == SORENSON else "var(--s1)"
        weight = ' font-weight="bold"' if eid == SORENSON else ""
        out.append(
            f'<text x="{x0 - 8}" y="{y + 4}" text-anchor="end" font-size="11"{weight}>'
            f"{_label(eid)}</text>"
            f'<circle cx="{x(a["scattered_percentile"]):.1f}" cy="{y}" r="4" fill="{col}">'
            f"<title>{a['statements_scored']} statements, share {a['share']}, scattered median "
            f"{a['scattered_median']}</title></circle>"
        )
    out.append(
        f'<text x="{x1}" y="{top + len(rows) * h + 20}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">percentile among 1,000 random placements of the same places'
        "</text></svg>"
    )
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    bar = 99
    return (
        '<figure class="fig"><h4>Each published model against the same places scattered at '
        "random</h4>"
        '<p class="sub">Each published model with at least five of the book\'s statements on '
        "places it locates: where its score falls among random placements of those places in "
        "its own region.</p>"
        '<div class="legend"><span style="color:var(--s2)">Sorenson 1955</span> · '
        '<span style="color:var(--s1)">other models</span> · '
        '<span style="color:var(--s3)">the bar, 99th percentile</span></div>'
        + _svg(res, bar)
        + "<figcaption>Placements from Sorenson's <em>Geography of Book of Mormon Events: A "
        "Source Book</em> (1992), read by simulated judging by an AI model and located in "
        "GeoNames; the book's statements from the model's coded reading. North as printed. "
        "From data/lab/setting/geography2/result_sourcebook.json.</figcaption></figure>"
    )
