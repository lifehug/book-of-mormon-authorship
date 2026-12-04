"""BOM-118: the 48 "dead" words and phrases, by outcome, and how often the found ones occur."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/reruns/archaic_vocabulary/full.json")
OUTCOMES = [  # (verdict prefix, label, colour)
    ("persists", "still in use 1740-1830", "var(--s2)"),
    ("attested once", "found once", "var(--s1)"),
    ("not found", "not found", "var(--s3)"),
    ("cannot test", "could not be tested", "var(--neutral)"),
]


def _outcome(verdict: str) -> int:
    return next(i for i, (p, _, _) in enumerate(OUTCOMES) if verdict.startswith(p))


def figure() -> str:
    items = json.loads(RESULT.read_text())["items"].values()
    counts = [0] * len(OUTCOMES)
    for it in items:
        counts[_outcome(it["verdict"])] += 1
    total = sum(counts)

    # Top strip: one square per item, grouped by outcome.
    out, sq, gap, x, y0 = [], 10, 2, 8.0, 26
    out.append(f'<text x="8" y="14" font-weight="700">All {total} items, by outcome</text>')
    for k, n in enumerate(counts):
        _, label, colour = OUTCOMES[k]
        start = x
        for _ in range(n):
            out.append(f'<rect x="{x:.1f}" y="{y0}" width="{sq}" height="{sq}" fill="{colour}"/>')
            x += sq + gap
        out.append(
            f'<text x="{start:.1f}" y="{y0 + sq + 14}" fill="var(--text-2)">{n}<title>{label}'
            "</title></text>"
        )
        x += 10

    # Below: the found items, ranked by separate passages in the writer's own words.
    found = sorted(
        (it for it in items if _outcome(it["verdict"]) in (0, 1)),
        key=lambda it: -it["own_words_passages"],
    )
    x0, x1, rh, top = 150, 560, 17, y0 + sq + 48
    hi = math.log10(max(it["own_words_passages"] for it in found))

    def bx(n: int) -> float:
        return x0 + 4 + (x1 - x0 - 4) * math.log10(n) / hi if n > 1 else x0 + 4

    out.append(
        f'<text x="8" y="{top - 12}" font-weight="700">The {len(found)} found: separate passages '
        "in a writer's own words, 1740-1830</text>"
    )
    for k, it in enumerate(found):
        y = top + k * rh
        colour = OUTCOMES[_outcome(it["verdict"])][2]
        n = it["own_words_passages"]
        out.append(
            f'<text x="{x0 - 8}" y="{y + 11}" text-anchor="end">{it["item"]}</text>'
            f'<rect x="{x0}" y="{y + 2}" width="{bx(n) - x0:.1f}" height="11" fill="{colour}">'
            f"<title>{it['item']} ({it['reference']}): {n} passages, latest in the "
            f"{it['latest_decade']}s</title></rect>"
            f'<text x="{bx(n) + 5:.1f}" y="{y + 11}" fill="var(--text-3)">{n}</text>'
        )
    bottom = top + rh * len(found) + 4
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text-3)"/>')
    for t in (1, 10, 100):
        out.append(
            f'<text x="{bx(t):.1f}" y="{bottom + 15}" text-anchor="middle" '
            f'fill="var(--text-3)">{t}</text>'
        )
    out.append(
        f'<text x="{(x0 + x1) / 2:.1f}" y="{bottom + 29}" text-anchor="middle" '
        'fill="var(--text-3)">passages (log scale)</text>'
    )
    h = bottom + 36
    svg = (
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="The 48 listed words and '
        'phrases by outcome, and the number of passages found for each item still in use">'
        + "".join(out)
        + "</svg>"
    )
    legend = "".join(f'<span><i style="background:{c}"></i>{lab}</span>' for _, lab, c in OUTCOMES)
    return (
        '<figure class="fig"><h4>Were the "dead" words dead by 1740?</h4>'
        '<p class="sub">Each item from Skousen\'s 2018 list, searched in the library of 1740 to '
        "1830 and read by two AI models (simulated judging).</p>"
        f'<div class="legend">{legend}</div>'
        + svg
        + '<figcaption>A passage reprinted in several books counts once. "Still in use" needs '
        "two separate passages. Hover a bar for the verse and the latest decade found. Source: "
        "data/lab/reruns/archaic_vocabulary/full.json.</figcaption></figure>"
    )
