"""BOM-117: random 2015 sets vs. 2025 showcase — rule compliance and dictionary rivals."""

from __future__ import annotations

import json
from pathlib import Path

HIS_WAY = Path("data/lab/setting/uto_aztecan/his_way.json")
STUBBS2025 = Path("data/lab/setting/uto_aztecan/stubbs2025.json")


def figure() -> str:
    hw = json.loads(HIS_WAY.read_text())
    s25 = json.loads(STUBBS2025.read_text())["showcase"]

    n15 = hw["machine_readable"]
    n25 = s25["machine_readable"]

    left_rows = [
        (
            "First consonant",
            hw["obey_table_first_consonant"] / n15,
            s25["obey_table_first_consonant"] / n25,
        ),
        (
            "Final drop allowed",
            hw["obey_table_final_loss_allowed"] / n15,
            s25["obey_table_final_loss_allowed"] / n25,
        ),
        (
            "Every consonant",
            hw["obey_table_all_positions"] / n15,
            s25["obey_table_all_positions"] / n25,
        ),
        (
            "No rival as close",
            hw["sets_with_no_alternative"] / n15,
            s25["sets_with_no_alternative"] / n25,
        ),
    ]

    right_rows = [
        (
            "Sound rules alone",
            float(hw["alternatives_sound_only_median"]),
            float(s25["alternatives_sound_only_median"]),
        ),
        (
            "Sound + meaning",
            float(hw["alternatives_median"]),
            float(s25["alternatives_median"]),
        ),
    ]

    lx0, lx1 = 128, 308
    rx0, rx1 = 442, 604
    top, rh = 30, 34
    bottom = top + len(left_rows) * rh
    h = bottom + 28

    def lx(v: float) -> float:
        return lx0 + (lx1 - lx0) * v

    def rx(v: float) -> float:
        return rx0 + (rx1 - rx0) * (v / 55.0)

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Random 2015 sets '
        "versus 2025 showcase examples: share following Stubbs's sound table on the left, and "
        'median rival dictionary words per set on the right">',
        f'<text x="{lx0}" y="16" font-weight="700" font-size="11">Follows his table '
        "(share of readable sets)</text>",
        f'<text x="{rx0}" y="16" font-weight="700" font-size="11">Median rival dictionary '
        "words</text>",
    ]

    for tick in (0.0, 0.25, 0.5, 0.75, 1.0):
        tx = lx(tick)
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{top - 4}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{tx:.1f}" y="{bottom + 15}" text-anchor="middle" font-size="10.5" '
            f'fill="var(--text-3)">{tick:.0%}</text>'
        )

    for tick in (0, 20, 40):
        tx = rx(tick)
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{top - 4}" y2="{top + 2 * rh}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{tx:.1f}" y="{top + 2 * rh + 15}" text-anchor="middle" font-size="10.5" '
            f'fill="var(--text-3)">{tick}</text>'
        )

    for idx, (label, v15, v25) in enumerate(left_rows):
        y = top + idx * rh
        out.append(
            f'<text x="{lx0 - 8}" y="{y + 19}" text-anchor="end" font-size="11">{label}</text>'
            f'<rect x="{lx0}" y="{y + 6}" width="{max(lx(v15) - lx0, 1.5):.1f}" height="8" '
            'fill="var(--neutral)"/>'
            f'<text x="{lx(v15) + 4:.1f}" y="{y + 13}" font-size="10" fill="var(--text-2)">'
            f"{v15:.0%}</text>"
            f'<rect x="{lx0}" y="{y + 16}" width="{max(lx(v25) - lx0, 1.5):.1f}" height="8" '
            'fill="var(--s1)"/>'
            f'<text x="{lx(v25) + 4:.1f}" y="{y + 23}" font-size="10" fill="var(--text-2)">'
            f"{v25:.0%}</text>"
        )

    for idx, (label, v15, v25) in enumerate(right_rows):
        y = top + idx * rh
        w15 = max(rx(v15) - rx0, 2.0) if v15 > 0 else 2.0
        w25 = max(rx(v25) - rx0, 2.0) if v25 > 0 else 2.0
        out.append(
            f'<text x="{rx0 - 8}" y="{y + 19}" text-anchor="end" font-size="11">{label}</text>'
            f'<rect x="{rx0}" y="{y + 6}" width="{w15:.1f}" height="8" fill="var(--neutral)"/>'
            f'<text x="{rx0 + w15 + 4:.1f}" y="{y + 13}" font-size="10" fill="var(--text-2)">'
            f"{v15:.0f}</text>"
            f'<rect x="{rx0}" y="{y + 16}" width="{w25:.1f}" height="8" fill="var(--s1)"/>'
            f'<text x="{rx0 + w25 + 4:.1f}" y="{y + 23}" font-size="10" fill="var(--text-2)">'
            f"{v25:.0f}</text>"
        )

    # Note under right panel summarizing Fisher p and meaning effect
    ny = top + 2 * rh + 34
    out.append(
        f'<text x="{rx0}" y="{ny}" font-size="10.5" fill="var(--text-2)">'
        "Showcase vs. random (every consonant):</text>"
        f'<text x="{rx0}" y="{ny + 14}" font-size="10.5" fill="var(--text-2)">'
        f"53% vs. 58% (Fisher p = {s25['fisher_p_all_positions_vs_sample']:.2f}).</text>"
        f'<text x="{rx0}" y="{ny + 32}" font-size="10.5" fill="var(--text-2)">'
        "Meaning does the filtering, not sound.</text>"
    )

    out.append("</svg>")
    return (
        '<figure class="fig"><h4>His 2025 showcase against a random draw of his 2015 sets</h4>'
        '<p class="sub">Left: how often program-readable sets follow his sound table and have no '
        "equally close rival. Right: median number of other Hebrew or Coptic dictionary words "
        "passing the same rules.</p>"
        '<div class="legend">'
        f'<span><i style="background:var(--neutral)"></i>Random 150 from 2015 ({n15} readable)'
        "</span>"
        f'<span><i style="background:var(--s1)"></i>2025 showcase ({n25} readable)</span>'
        "</div>"
        + "".join(out)
        + "<figcaption>His 2025 sound table is cell-for-cell identical to 2015 (79 of 79 cells). "
        "Sound rules alone admit ~45 rival dictionary words per set; requiring a close meaning "
        "drops rivals to 0 or 1. Sources: data/lab/setting/uto_aztecan/his_way.json, "
        "stubbs2025.json.</figcaption></figure>"
    )
