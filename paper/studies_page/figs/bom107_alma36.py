"""BOM-107: Alma 36 by the fixed rule, at four window sizes, against library passages.

For each window: how deep Alma 36's deepest mirror run goes, how deep its deepest plain-order run
goes, and the share of 300 library passages of the same length whose mirror run is at least as
deep. Numbers come from data/lab/reruns/chiasmus/result.json (python -m lab.chiasmus run).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/chiasmus/result.json")
NAMES = {"15": "15", "40": "40", "150": "150", "400": "400"}


def figure() -> str:
    res = json.loads(RESULT.read_text())
    sc = res["famous_cases"]["alma_36"]["by_scale"]
    ed = res["edwards"]["alma_36"]
    x0, x1, rh, top = 250, 560, 34, 34
    h = top + rh * len(sc) + 30

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Alma 36 at four window '
        'sizes: its deepest mirror run and the share of library passages that match it">'
    ]
    out.append(
        f'<text x="0" y="14" font-weight="700">Window each side</text>'
        f'<text x="{x0 - 20}" y="14" text-anchor="end" font-weight="700">deepest: mirror / plain'
        "</text>"
        f'<text x="{x0}" y="14" font-weight="700">library passages as deep</text>'
    )
    y = top
    for k, d in sc.items():
        share = d["library"]["inverted_at_least_as_deep"]
        cy = y + 10
        out.append(
            f'<text x="0" y="{cy + 4}">{NAMES.get(k, k)}</text>'
            f'<text x="{x0 - 20}" y="{cy + 4}" text-anchor="end">{d["deepest_inverted"]} / '
            f"{d['deepest_parallel']} levels</text>"
            f'<rect x="{x0}" y="{cy - 7}" width="{x1 - x0}" height="14" fill="var(--surface-2)"/>'
            f'<rect x="{x0}" y="{cy - 7}" width="{max(x(share) - x0, 2):.1f}" height="14" '
            f'fill="var(--s3)"><title>{share:.1%} of {d["library"]["blocks"]} library passages'
            "</title></rect>"
            f'<text x="{x(share) + 6:.1f}" y="{cy + 4}" fill="var(--text-2)">{share:.1%}</text>'
        )
        y += rh
    out.append(
        f'<text x="0" y="{y + 10}" font-size="11" fill="var(--text-3)">For comparison, Edwards '
        f"and Edwards's formula gives Alma 36's eight levels a chance of {ed['published_P']}."
        "</text></svg>"
    )
    return (
        '<figure class="fig"><h4>Alma 36 by one fixed rule</h4>'
        '<p class="sub">How deep the chapter\'s mirror pattern goes at each window size, how deep '
        "the same words go in plain order, and how often a library passage of the same length "
        "goes as deep.</p>"
        + "".join(out)
        + "<figcaption>At the tightest window, "
        + f"{sc['15']['library']['inverted_at_least_as_deep']:.0%} of library passages go as deep "
        + "as Alma 36, but the same chapter repeats as deeply in plain order. At the widest, "
        + f"{sc['400']['library']['inverted_at_least_as_deep']:.0%} of library passages go as deep "
        + f"as its {sc['400']['deepest_inverted']} mirror levels. "
        "Window: content words each side of the centre, small words such "
        "as &#8220;the&#8221; and &#8220;and&#8221; left out. Library passages: 300 drawn at the "
        "chapter's length."
        "</figcaption></figure>"
    )
