"""BOM-108: Paanchi, Pahoran and Korihor beside their nearest Late Period Egyptian names, as edits
apart in letters and in sounds. A near match (one edit) is shaded. Piye's record date comes from
the timeline's date file."""

from __future__ import annotations

import json
from pathlib import Path

FINAL = Path("data/lab/names/late_period.json")
PROVISIONAL = Path("data/lab/names/late_period_provisional.json")
DATES = Path("data/lab/names/dates.json")
X0, X1, TOP_D = 120, 330, 4  # plot area and the largest distance drawn
RH, TOP = 44, 30


def _x(d: float) -> float:
    return X0 + (X1 - X0) * d / TOP_D


def _nearest(found: list[dict]) -> tuple[int, list[dict]]:
    d = min(m["distance"] for m in found)
    return d, [m for m in found if m["distance"] == d]


def figure() -> str:
    path = FINAL if FINAL.exists() else PROVISIONAL
    res = json.loads(path.read_text())
    cases = res["wide"]["named_cases"]
    piye = json.loads(DATES.read_text())["late_period"]["piye"]
    bottom = TOP + RH * len(cases)
    out = [
        f'<svg viewBox="0 0 640 {bottom + 30}" width="100%" role="img" aria-label="Paanchi, '
        "Pahoran and Korihor are each two or three letters and three sounds from their nearest "
        'Late Period Egyptian names; a near match is one">',
        f'<rect x="{_x(0) - 6}" y="{TOP - 6}" width="{_x(1) - _x(0) + 6:.1f}" '
        f'height="{bottom - TOP + 6}" fill="var(--surface-2)"/>',
        f'<text x="{(_x(0) + _x(1)) / 2:.1f}" y="{TOP - 12}" text-anchor="middle" font-size="11" '
        'fill="var(--text-3)">near match</text>',
        f'<text x="{X1 + 16}" y="{TOP - 12}" font-size="11" fill="var(--text-3)">nearest '
        "Late Period names in letters</text>",
    ]
    for t in range(TOP_D + 1):
        out.append(
            f'<line x1="{_x(t):.1f}" x2="{_x(t):.1f}" y1="{TOP}" y2="{bottom}" '
            'stroke="var(--line)"/>'
            f'<text x="{_x(t):.1f}" y="{bottom + 14}" text-anchor="middle" font-size="11">{t}'
            "</text>"
        )
    out.append(
        f'<text x="{(X0 + X1) / 2:.1f}" y="{bottom + 28}" text-anchor="middle" font-size="11" '
        'fill="var(--text-3)">edits apart (0 = the same name)</text>'
    )
    for k, (name, c) in enumerate(cases.items()):
        y = TOP + k * RH + RH / 2
        dl, by_letters = _nearest(c["nearest_in_letters"])
        ds, by_sounds = _nearest(c["nearest_in_sounds"])
        shown = []
        for m in by_letters:
            if piye and m["tm_person_id"] == piye["tm_person_id"]:
                cents = "–".join(f"{x}th" for x in sorted(piye["centuries_bc"], reverse=True))
                shown.append(f"{piye['name']}, {cents} century BC")
            else:
                shown.append(m["form"])
        out.append(
            f'<text x="{X0 - 14}" y="{y + 4:.1f}" text-anchor="end" font-weight="700" '
            f'fill="var(--text)">{name.capitalize()}</text>'
            f"<g><title>{name.capitalize()}: {dl} letters from {', '.join(shown)}</title>"
            f'<circle cx="{_x(dl):.1f}" cy="{y - 6:.1f}" r="6" fill="var(--s1)" '
            'stroke="var(--surface)" stroke-width="2"/></g>'
            f"<g><title>{name.capitalize()} ({c['sounds']}): {ds} sounds from "
            f"{', '.join(m['form'] for m in by_sounds)}</title>"
            f'<circle cx="{_x(ds):.1f}" cy="{y + 7:.1f}" r="5" fill="var(--surface)" '
            'stroke="var(--s3)" stroke-width="2.5"/></g>'
        )
        for j, s in enumerate(shown[:3]):
            out.append(f'<text x="{X1 + 16}" y="{y - 8 + 13 * j:.1f}" font-size="11.5">{s}</text>')
    out.append("</svg>")
    legend = (
        '<div class="legend"><span><i style="background:var(--s1)"></i>letters apart</span>'
        '<span><i style="background:var(--s3)"></i>sounds apart</span></div>'
    )
    return (
        '<figure class="fig"><h4>Nibley\'s Egyptian names, measured</h4>'
        '<p class="sub">How many letters or sounds must change to turn each name into its '
        "nearest Late Period Egyptian name.</p>" + legend + "".join(out) + "<figcaption>"
        "One edit adds, drops or changes one letter (or sound). Herihor is not among "
        "Trismegistos's 500,000 people. Piye's dates are his Trismegistos record's. "
        f"From {path.as_posix()} "
        "and data/lab/names/dates.json.</figcaption></figure>"
    )
