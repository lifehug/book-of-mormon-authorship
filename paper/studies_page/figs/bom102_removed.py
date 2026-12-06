"""BOM-102: four Hebrew constructions the KJV mostly drops — translator rates and rule precision."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/translation/whats_left.json")
ROWS = [
    ("doubled_verb", "Doubled verb"),
    ("possessive_infinitive", '"In his eating"'),
    ("casus_pendens", "Casus pendens"),
    ("if_and_v2", '"If ... and"'),
]


def figure() -> str:
    data = json.loads(RESULT.read_text())
    k1 = data["K1"]["features"]
    k3 = data["k3_second_reading"]["by_feature"]

    lx0, lx1 = 136, 336
    rx0, rx1 = 408, 588
    top, rh = 28, 34
    bottom = top + rh * len(ROWS)
    h = bottom + 28

    lo, hi = math.log10(0.5), math.log10(150.0)

    def lx(v: float) -> float:
        clamped = max(v, 0.5)
        return lx0 + (lx1 - lx0) * (math.log10(clamped) - lo) / (hi - lo)

    def rx(v: float) -> float:
        return rx0 + (rx1 - rx0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Four Hebrew '
        "constructions mostly dropped by the King James Bible: literal translator multiple over "
        'KJV on the left, and blind second-model rule accuracy on the right">',
        f'<text x="{lx0}" y="15" font-weight="700" font-size="11">Literal translators vs. KJV '
        "(bar: 3&#215;)</text>",
        f'<text x="{rx0}" y="15" font-weight="700" font-size="11">Rule accuracy, 2nd reading '
        "(bar: 80%)</text>",
    ]

    for tick in (1, 3, 10, 100):
        tx = lx(tick)
        style = (
            'stroke="var(--text)" stroke-dasharray="3 3"'
            if tick == 3
            else 'stroke="var(--surface-2)"'
        )
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{top - 4}" y2="{bottom}" {style}/>'
            f'<text x="{tx:.1f}" y="{bottom + 15}" text-anchor="middle" font-size="11" '
            f'fill="var(--text-3)">{tick}&#215;</text>'
        )

    for tick in (0.0, 0.4, 0.8, 1.0):
        tx = rx(tick)
        style = (
            'stroke="var(--text)" stroke-dasharray="3 3"'
            if tick == 0.8
            else 'stroke="var(--surface-2)"'
        )
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{top - 4}" y2="{bottom}" {style}/>'
            f'<text x="{tx:.1f}" y="{bottom + 15}" text-anchor="middle" font-size="11" '
            f'fill="var(--text-3)">{tick:.0%}</text>'
        )

    for idx, (key, label) in enumerate(ROWS):
        y = top + idx * rh
        lit = k1[key]["literal"]
        ains = float(lit["ainsworth_1627"]["ratio"])
        young = float(lit["young_ot"]["ratio"])
        best = max(ains, young)
        prec = float(k3[key]["precision"])
        best_lbl = f"{best:.0f}&#215;" if best >= 10 else f"{best:.1f}&#215;"

        out.append(
            f'<text x="{lx0 - 10}" y="{y + 19}" text-anchor="end">{label}</text>'
            f'<rect x="{lx0}" y="{y + 6}" width="{max(lx(ains) - lx0, 1.5):.1f}" height="8" '
            'fill="var(--s1)"/>'
            f'<rect x="{lx0}" y="{y + 16}" width="{max(lx(young) - lx0, 1.5):.1f}" height="8" '
            'fill="var(--s2)"/>'
            f'<text x="{lx1 + 6}" y="{y + 19}" font-size="11" fill="var(--text-2)">'
            f"{best_lbl}</text>"
            f'<rect x="{rx0}" y="{y + 9}" width="{max(rx(prec) - rx0, 1.5):.1f}" height="12" '
            'fill="var(--s3)"/>'
            f'<text x="{rx1 + 6}" y="{y + 19}" font-size="11" fill="var(--text-2)">'
            f"{prec:.0%}</text>"
        )

    out.append("</svg>")
    return (
        '<figure class="fig"><h4>Why the "King James removed" test failed its check</h4>'
        '<p class="sub">Left: how much more often two literal Hebrew translators use each '
        "construction than the KJV (log scale; needed 3&#215;). Right: share of each rule's hits "
        "confirmed real by a second AI reading (needed 80%).</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>Ainsworth (1627)</span>'
        '<span><i style="background:var(--s2)"></i>Young\'s Literal</span>'
        '<span><i style="background:var(--s3)"></i>Rule accuracy (2nd reading)</span></div>'
        + "".join(out)
        + "<figcaption>Simulated judging by two AI models (kappa 0.90 on the first three, "
        "0.62 on the revised rules). None of the four clears both bars, so the Book of Mormon was "
        "not scored. Source: data/lab/translation/whats_left.json.</figcaption></figure>"
    )
