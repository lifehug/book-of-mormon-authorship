"""BOM-115 round 2: months of war, Sorenson's count beside the book's own named months."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/warfare/result_round2.json")
ROMAN = "I II III IV V VI VII VIII IX X XI XII".split()


def figure() -> str:
    s = json.loads(RESULT.read_text())["seasons"]
    rows = [
        ("Sorenson's count of military actions", s["sorenson_table_7_1"], "var(--s1)"),
        ("Months the book names in war passages", s["all_mentions"]["war_windows"], "var(--s3)"),
    ]
    x0, cw, ph, gap, top = 40, 48, 90, 40, 16
    h = top + len(rows) * (ph + gap) + 4
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Counts by month, I to '
        "XII: Sorenson's assigned months of war, and the months the book itself names in its "
        'war passages">'
    ]
    for r, (label, d, col) in enumerate(rows):
        y0 = top + r * (ph + gap)
        counts = d["by_month_I_to_XII"]
        peak = max(max(counts), 1)
        out.append(
            f'<text x="{x0}" y="{y0 - 4}" font-size="12">{label} (n = {d["n"]}; even-spread '
            f"p = {d['monte_carlo_p']:g})</text>"
        )
        for k, c in enumerate(counts):
            bh = ph * c / peak
            x = x0 + k * cw
            out.append(
                f'<rect x="{x + 6}" y="{y0 + ph - bh:.1f}" width="{cw - 12}" height="{bh:.1f}" '
                f'fill="{col}"/>'
                f'<text x="{x + cw / 2}" y="{y0 + ph + 13}" text-anchor="middle" font-size="11" '
                f'fill="var(--text-2)">{ROMAN[k]}</text>'
            )
            if c:
                out.append(
                    f'<text x="{x + cw / 2}" y="{y0 + ph - bh - 3:.1f}" text-anchor="middle" '
                    f'font-size="11">{c}</text>'
                )
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>Months of war</h4>'
        '<p class="sub">Above, the months Sorenson assigned to Nephite military actions; below, '
        "every month the 1830 text names inside a war passage.</p>"
        + "".join(out)
        + "<figcaption>Sorenson's counts as read from his Table 7.1 (1997 reprint); the book's "
        "months found by rule. Even-spread p values from Monte Carlo draws. From "
        "data/lab/setting/warfare/result_round2.json.</figcaption></figure>"
    )
