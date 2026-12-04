"""BOM-114 round 2: Alma 11's ratios against each cited system of weights, coins or measures."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/numbers/result_round2.json")
FIRST = Path("data/lab/setting/numbers/result.json")
SETTING = {
    "near_east": ("Ancient Old World", "var(--s1)"),
    "united_states_1820s": ("Britain and America", "var(--s3)"),
    "mesoamerica": ("Mesoamerica", "var(--s2)"),
}
LABEL = {
    "egyptian_heqat_fractions": "Egyptian grain fractions",
    "english_measure": "English corn and wine measure",
    "roman_coins": "Roman coins",
    "avoirdupois_weights": "Avoirdupois weights",
    "hebrew_shekel_pieces": "Hebrew shekel pieces",
    "roman_weights_greek_additions": "Roman weights (Greek units)",
    "roman_as_and_twelfths": "Roman as and twelfths",
    "phoenician_weights": "Phoenician weights",
    "spanish_plate_money": "Spanish plate money",
    "aztec_cacao_counts": "Aztec cacao counts",
    "persian_weights": "Persian weights",
    "phoenician_capacity": "Phoenician capacity",
    "sterling_money": "British sterling",
    "troy": "Troy weight",
    "us_coins_1792": "US coins, 1792",
    "aeginetan_weights": "Aeginetan weights",
    "attic_weights": "Attic weights",
    "roman_weights": "Roman weights",
    "babylonian_weights": "Babylonian weights",
    "egyptian_kat": "Egyptian kat weights",
    "hebrew_weights": "Hebrew weights",
}


def figure() -> str:
    alma = json.loads(RESULT.read_text())["alma_11"]
    fits = alma["fits"]
    n_vals = len(json.loads(FIRST.read_text())["alma_11"]["alma_values"])
    lab_w, x0, x1, top, rh = 196, 200, 470, 8, 19
    h = top + rh * len(fits) + 26

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v / 0.8

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Fit of the Alma 11 '
        "ratios to each cited system, ranked; the Egyptian grain fractions fit best, then "
        'English measure and Roman coins">'
    ]
    bottom = top + rh * len(fits)
    for t in (0, 0.2, 0.4, 0.6):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{x(t):.1f}" y="{bottom + 14}" text-anchor="middle" font-size="11">'
            f"{t:g}</text>"
        )
    out.append(
        f'<text x="{x1}" y="{h - 2}" text-anchor="end" font-size="11" fill="var(--text-3)">'
        "fit score (values shared / values in either)</text>"
    )
    for k, f in enumerate(fits):
        y = top + k * rh
        _, col = SETTING[f["setting"]]
        out.append(
            f'<text x="{lab_w - 6}" y="{y + 13}" text-anchor="end" font-size="12">'
            f"{LABEL.get(f['system'], f['system'])}</text>"
            f'<rect x="{x0}" y="{y + 3}" width="{x(f["score"]) - x0:.1f}" height="13" '
            f'fill="{col}"><title>{f["source"]}</title></rect>'
            f'<text x="{x(f["score"]) + 6:.1f}" y="{y + 13}" font-size="11" '
            f'fill="var(--text-2)">{f["in_common"]} of {n_vals} shared, '
            f"{f['units']} units</text>"
        )
    out.append("</svg>")
    base = alma["baseline"]
    a, b = base["A_catalogue_steps"], base["B_free_small_ratios"]
    legend = "".join(
        f'<span><i style="background:{c}"></i>{name}</span>' for name, c in SETTING.values()
    )
    return (
        '<figure class="fig"><h4>Alma 11 against cited systems of measure</h4>'
        f'<p class="sub">The {n_vals} values of Alma 11 written as ratios, matched against '
        "each system on one scale. Longer bars fit better.</p>"
        f'<div class="legend">{legend}</div>' + "".join(out) + "<figcaption>Made-up systems for "
        f"comparison: built from the steps real systems use, {a['share']:.0%} of "
        f"{a['random_systems']:,} fit some real system as well as Alma 11 does; built from any "
        f"small ratios, {b['fit_as_well']} of {b['random_systems']:,}. Every system is cited to "
        "a source and checked against it. From data/lab/setting/numbers/result_round2.json."
        "</figcaption></figure>"
    )
