"""BOM-117: Stubbs's sound rules on Near Eastern vs. eight never-met languages."""

from __future__ import annotations

import json
from pathlib import Path

FULL = Path("data/lab/setting/uto_aztecan/vocabulary.json")
RERUN = Path("data/lab/setting/uto_aztecan/vocabulary_rerun.json")

SEMITIC_ROWS = [
    ("nel:heb", "Modern Hebrew", True),
    ("nel:arb", "Arabic", True),
    ("oshl:heb", "Biblical Hebrew", True),
    ("wold:ImbaburaQuechua", "Quechua", False),
    ("nel:hun", "Hungarian", False),
    ("nel:eus", "Basque", False),
    ("nel:jpn", "Japanese", False),
    ("nel:fin", "Finnish", False),
    ("nel:tam", "Tamil", False),
    ("nel:kor", "Korean", False),
    ("nel:kat", "Georgian", False),
]

EGYPTIAN_ROWS = [
    ("cdo:cop", "Coptic (late Egyptian)", True),
    ("nel:hun", "Hungarian", False),
    ("nel:kor", "Korean", False),
    ("wold:ImbaburaQuechua", "Quechua", False),
    ("nel:eus", "Basque", False),
    ("nel:jpn", "Japanese", False),
    ("nel:kat", "Georgian", False),
    ("nel:fin", "Finnish", False),
    ("nel:tam", "Tamil", False),
]


def figure() -> str:
    full = json.loads(FULL.read_text())["rules_on_meaning_matched_words"]["scores"]
    rerun = json.loads(RERUN.read_text())["scores"]

    # Two side-by-side panels: Semitic (left, 11 rows) and Egyptian (right, 9 rows)
    lx0, lx1 = 114, 302
    rx0, rx1 = 442, 622
    top, rh = 30, 22
    n_rows = max(len(SEMITIC_ROWS), len(EGYPTIAN_ROWS))
    bottom = top + n_rows * rh
    h = bottom + 30

    lo, hi = -1.0, 2.3  # excess in percentage points

    def px(v_pp: float, x0: float, x1: float) -> float:
        return x0 + (x1 - x0) * (v_pp - lo) / (hi - lo)

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Excess match rate above '
        "shuffled chance under Stubbs's Semitic and Egyptian sound rules, comparing Near Eastern "
        'languages against eight languages that never met Uto-Aztecan">',
        f'<text x="{lx0}" y="16" font-weight="700" font-size="11">His Semitic rules '
        "(excess over shuffled)</text>",
        f'<text x="{rx0}" y="16" font-weight="700" font-size="11">His Egyptian rules '
        "(excess over shuffled)</text>",
    ]

    for x0, x1 in ((lx0, lx1), (rx0, rx1)):
        for tick in (-1, 0, 1, 2):
            tx = px(tick, x0, x1)
            style = (
                'stroke="var(--text)" stroke-dasharray="3 3"'
                if tick == 0
                else 'stroke="var(--surface-2)"'
            )
            lbl = f"+{tick}" if tick > 0 else f"{tick}"
            out.append(
                f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{top - 4}" y2="{bottom}" {style}/>'
                f'<text x="{tx:.1f}" y="{bottom + 15}" text-anchor="middle" font-size="10.5" '
                f'fill="var(--text-3)">{lbl} pp</text>'
            )

    def draw_panel(
        rows: list[tuple[str, str, bool]],
        strand: str,
        x0: float,
        x1: float,
    ) -> None:
        z = px(0.0, x0, x1)
        for idx, (key, label, is_target) in enumerate(rows):
            y = top + idx * rh + 11
            f_pp = full[strand][key]["excess"] * 100.0
            r_pp = rerun[strand][key]["excess"] * 100.0
            fx = px(f_pp, x0, x1)
            rx = px(r_pp, x0, x1)
            color = "var(--s1)" if is_target else "var(--neutral)"
            weight = ' font-weight="600"' if is_target else ""
            # Subtle divider between Near Eastern targets and never-met controls
            if idx > 0 and rows[idx - 1][2] and not is_target:
                dy = top + idx * rh - 1
                out.append(
                    f'<line x1="{x0}" x2="{x1}" y1="{dy}" y2="{dy}" '
                    'stroke="var(--surface-2)" stroke-width="1"/>'
                )
            # Guide line from 0 to furthest point
            x_min = min(z, fx, rx)
            x_max = max(z, fx, rx)
            out.append(
                f'<text x="{x0 - 8}" y="{y + 3.5}" text-anchor="end" font-size="11"{weight}>'
                f"{label}</text>"
                f'<line x1="{x_min:.1f}" x2="{x_max:.1f}" y1="{y}" y2="{y}" '
                f'stroke="{color}" stroke-width="1.5" opacity="0.45"/>'
                # Full list (1,888 pairs): open ring
                f'<circle cx="{fx:.1f}" cy="{y}" r="4" fill="var(--surface-2)" '
                f'stroke="{color}" stroke-width="1.8"/>'
                # Clean rerun (2+ branches, 1 per meaning): solid dot
                f'<circle cx="{rx:.1f}" cy="{y}" r="3.8" fill="{color}"/>'
            )

    draw_panel(SEMITIC_ROWS, "semitic", lx0, lx1)
    draw_panel(EGYPTIAN_ROWS, "egyptian", rx0, rx1)
    out.append("</svg>")

    return (
        '<figure class="fig"><h4>His sound rules on Hebrew and Coptic vs. eight never-met '
        "languages</h4>"
        '<p class="sub">Percentage points above each language\'s own 10,000-shuffle baseline on '
        "Stubbs's 2020 Comparative Vocabulary. Open circle: all 1,888 pairs. Solid dot: strict "
        "rerun (2+ branches, one pair per meaning, 578 meanings).</p>"
        '<div class="legend">'
        '<span><i style="background:var(--s1)"></i>Near Eastern (solid = strict rerun, '
        "open = all pairs)</span>"
        '<span><i style="background:var(--neutral)"></i>Eight never-met languages</span>'
        "</div>"
        + "".join(out)
        + "<figcaption>Biblical Hebrew (+0.58 pp all / +0.73 pp strict) and Coptic (+0.23 / "
        "+0.47 pp) sit inside the pack of eight never-met languages. Modern Hebrew leads "
        "(+1.88 / +1.99 pp) mostly from a low shuffled floor, misses p &lt; 0.01 on the strict "
        "rerun (p = 0.0117), and 9 of its 16 matches are absent from Biblical Hebrew. "
        "Sources: data/lab/setting/uto_aztecan/vocabulary.json, vocabulary_rerun.json."
        "</figcaption></figure>"
    )
