"""BOM-116: how much of one reading of the book's map another reading also states."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/geography2/result_scholars.json")


def _rows(res: dict) -> list[tuple[str, dict, str]]:
    sc, vs = res["scores"], res["scholar_vs_scholar"]["agreed"]
    return [
        ("Sorenson's, found in the model's", sc["sorenson_2000"]["agreed"][
            "scholar_in_model_on_model_places"], "var(--s1)"),
        ("Clark's, found in the model's", sc["clark_1989"]["agreed"][
            "scholar_in_model_on_model_places"], "var(--s1)"),
        ("The model's, found in Sorenson's", sc["sorenson_2000"]["agreed"]["model_in_scholar"],
         "var(--s1)"),
        ("The model's, found in Clark's", sc["clark_1989"]["agreed"]["model_in_scholar"],
         "var(--s1)"),
        ("Sorenson's, found in Clark's", vs["sorenson_2000_in_clark_1989"], "var(--s2)"),
        ("Clark's, found in Sorenson's", vs["clark_1989_in_sorenson_2000"], "var(--s2)"),
    ]  # fmt: skip


def _svg(res: dict) -> str:
    rows = _rows(res)
    x0, x1, h = 250, 560, 30
    out = [
        f'<svg viewBox="0 0 640 {len(rows) * h + 50}" width="100%" role="img" aria-label="Share '
        "of one reading's relations that the other reading also states, for the model and two "
        'scholars">'
    ]
    for i, (lab, s, col) in enumerate(rows):
        y = 10 + i * h
        cov = s["coverage"] or 0
        c = s["counts"]
        w = (x1 - x0) * cov
        out.append(
            f'<text x="{x0 - 8}" y="{y + 15}" text-anchor="end" font-size="12">{lab}</text>'
            f'<rect x="{x0}" y="{y + 3}" width="{x1 - x0}" height="16" fill="var(--surface-2)"/>'
            f'<rect x="{x0}" y="{y + 3}" width="{w:.1f}" height="16" fill="{col}">'
            f"<title>{c.get('stated', 0)} of {s['relations']} stated; "
            f"{c.get('contradicted', 0)} contradicted</title></rect>"
            f'<text x="{x0 + w + 6:.1f}" y="{y + 15}" font-size="12">{round(100 * cov)}% '
            f"of {s['relations']}; {c.get('contradicted', 0)} contradicted</text>"
        )
    base = 10 + len(rows) * h + 8
    out.append(
        f'<text x="{x1}" y="{base + 14}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">relations on places both readings name</text></svg>'
    )
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    return (
        '<figure class="fig"><h4>The model reads the map about as the scholars read each other'
        '</h4><p class="sub">Of one reading\'s relations between places both readings name, '
        "the share the other reading also states.</p>"
        '<div class="legend"><span style="color:var(--s1)">model against a scholar</span> · '
        '<span style="color:var(--s2)">scholar against scholar</span></div>'
        + _svg(res)
        + "<figcaption>Scholars' relations as keyed from Sorenson's <em>Mormon's Map</em> (2000) "
        "and Clark's 1989 key by two models (relations both keyed). The model's: its reading of "
        "the book. All readings are simulated judging by an AI model, and the check on the "
        "keying missed its bar, so this is a reading, not a result. From "
        "data/lab/setting/geography2/result_scholars.json.</figcaption></figure>"
    )
