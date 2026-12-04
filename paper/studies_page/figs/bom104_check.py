"""BOM-104: the known-answer check, first design against second, for each measure."""

from __future__ import annotations

import json
from pathlib import Path

FIRST = Path("data/lab/dictations/result.json")
SECOND = Path("data/lab/dictations/result_v2.json")
BAR = 0.8
ROWS = [
    ("function_words_burrows", None, "Common words"),
    ("function_words_cosine", None, "Common words, second way"),
    ("encoder_bom30", None, "First style encoder"),
    ("encoder_v2", None, "Second style encoder"),
    ("author_models", "small", "Author models, light tuning"),
    ("author_models", "larger", "Author models, heavier tuning"),
]


def _score(res: dict, key: str, dose: str | None) -> float:
    m = res["measures"][key]
    ka = m["doses"][dose]["known_answer"] if dose else m["known_answer"]
    return ka["macro"]


def figure() -> str:
    first = json.loads(FIRST.read_text())
    second = json.loads(SECOND.read_text())
    lab_w, x0, x1, top, rh = 200, 200, 620, 24, 26
    h = top + rh * len(ROWS) + 30

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of known '
        "pieces each measure gave to the right man, in the first design and the second, against "
        'the bar of 0.8">'
    ]
    bottom = top + rh * len(ROWS)
    out.append(
        f'<line x1="{x(BAR):.1f}" x2="{x(BAR):.1f}" y1="{top - 10}" y2="{bottom}" '
        'stroke="var(--text)" stroke-dasharray="3 3"/>'
        f'<text x="{x(BAR) + 4:.1f}" y="{top - 12}" font-size="11">the bar, 0.8</text>'
        f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>'
    )
    for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        out.append(
            f'<text x="{x(t):.1f}" y="{bottom + 15}" text-anchor="middle" font-size="11">'
            f"{t:g}</text>"
        )
    for k, (key, dose, label) in enumerate(ROWS):
        y = top + k * rh + rh / 2
        a, b = _score(first, key, dose), _score(second, key, dose)
        out.append(f'<text x="{lab_w - 10}" y="{y + 4:.1f}" text-anchor="end">{label}</text>')
        out.append(
            f'<line x1="{x(a):.1f}" x2="{x(b):.1f}" y1="{y:.1f}" y2="{y:.1f}" '
            'stroke="var(--neutral)" stroke-width="2"/>'
            f'<circle cx="{x(a):.1f}" cy="{y:.1f}" r="5" fill="var(--neutral)">'
            f"<title>{label}, first design: {a:.2f}</title></circle>"
            f'<circle cx="{x(b):.1f}" cy="{y:.1f}" r="5" fill="var(--s1)">'
            f"<title>{label}, second design: {b:.2f}</title></circle>"
        )
    out.append(
        f'<text x="{x1}" y="{h - 2}" text-anchor="end" font-size="11" fill="var(--text-3)">'
        "share of known pieces given to the right man</text></svg>"
    )
    return (
        '<figure class="fig"><h4>Could any measure tell the candidates apart?</h4>'
        '<p class="sub">Held-back pieces of writing whose author is known: the share each '
        "measure gave to the right man, before and after more text was added.</p>"
        '<div class="legend"><span><i style="background:var(--neutral)"></i>first design, five '
        'men</span><span><i style="background:var(--s1)"></i>second design, four men</span>'
        "</div>" + "".join(out) + "<figcaption>Guessing gets 0.2 with five men and 0.25 with four. "
        "Only common words reach the bar in the second design, at exactly 0.8. From the "
        "dictated-texts result files (data/lab/dictations/result.json and result_v2.json)."
        "</figcaption></figure>"
    )
