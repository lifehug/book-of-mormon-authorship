"""BOM-105: the small author models, nine runs: which slice of text, and how much of it."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/two_voices/result_author_models.json")
DOSES = [
    ("masked_small", "about 2,000 tokens"),
    ("masked_mid", "about 4,000 tokens"),
    ("masked_larger", "about 8,000 tokens"),
]
SLICES = [("", "start"), ("_sl33", "1/3 in"), ("_sl67", "2/3 in")]
NAMES = {
    "joseph_smith": "Joseph Smith",
    "john_wroe": "John Wroe",
    "joanna_southcott": "Joanna Southcott",
    "anna_trapnel": "Anna Trapnel",
    "richard_snowden": "Richard Snowden",
    "elias_smith": "Elias Smith",
}


def figure() -> str:
    runs = json.loads(RESULT.read_text())["runs"]
    x0, x1, top, bottom = 44, 630, 30, 220
    col_w = (x1 - x0) / 9

    def y(v: float) -> float:
        return bottom - (bottom - top) * v

    out = [
        '<svg viewBox="0 0 640 290" width="100%" role="img" aria-label="Nine runs of the small '
        "author models: for each writer, the share of their scripture passages that the model "
        "trained on their ordinary writing recognises; Joseph Smith ranges from first to "
        'last">'
    ]
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<line x1="{x0}" x2="{x1}" y1="{y(t):.1f}" y2="{y(t):.1f}" stroke="var(--surface-2)"/>'
            f'<text x="{x0 - 6}" y="{y(t) + 4:.1f}" text-anchor="end" font-size="11">'
            f"{t:.0%}</text>"
        )
    for d, (dose, dose_lab) in enumerate(DOSES):
        gx = x0 + d * 3 * col_w
        if d:
            out.append(
                f'<line x1="{gx:.1f}" x2="{gx:.1f}" y1="{top - 10}" y2="{bottom + 40}" '
                'stroke="var(--text-3)"/>'
            )
        out.append(
            f'<text x="{gx + 1.5 * col_w:.1f}" y="{bottom + 44}" text-anchor="middle" '
            f'font-weight="700">{dose_lab}</text>'
        )
        for s, (suffix, slice_lab) in enumerate(SLICES):
            cx = gx + (s + 0.5) * col_w
            per = runs[dose + suffix]["raw"]["cross_voice"]["ordinary_models_on_scripture_chunks"]
            rates = {w: v["rate"] for w, v in per["per_writer"].items()}
            rank = sorted(rates.values(), reverse=True).index(rates["joseph_smith"]) + 1
            for w, r in rates.items():
                if w == "joseph_smith":
                    continue
                out.append(
                    f'<circle cx="{cx:.1f}" cy="{y(r):.1f}" r="4" fill="var(--neutral)">'
                    f"<title>{NAMES[w]}: {r:.0%}</title></circle>"
                )
            js = rates["joseph_smith"]
            out.append(
                f'<circle cx="{cx:.1f}" cy="{y(js):.1f}" r="6" fill="var(--s3)">'
                f"<title>Joseph Smith: {js:.0%}, {rank} of {len(rates)}</title></circle>"
            )
            out.append(
                f'<text x="{cx:.1f}" y="{bottom + 18}" text-anchor="middle" font-size="11">'
                f"{slice_lab}</text>"
                f'<text x="{cx:.1f}" y="{bottom + 30}" text-anchor="middle" font-size="11" '
                f'fill="var(--text-3)">{rank} of {len(rates)}</text>'
            )
    out.append(
        f'<text x="{x0}" y="14" font-size="11" fill="var(--text-3)">share of a writer\'s '
        "scripture passages recognised by the model of their ordinary writing</text></svg>"
    )
    return (
        '<figure class="fig"><h4>The small author models move with the text they learn</h4>'
        '<p class="sub">Nine runs: three amounts of training text, each taken from three places '
        "in the writer's ordinary writing (the start, a third of the way in, two thirds in). "
        "Under each column, Joseph Smith's place among the writers.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Joseph Smith</span>'
        '<span><i style="background:var(--neutral)"></i>the other writers</span></div>'
        + "".join(out)
        + "<figcaption>At about 8,000 tokens John Wroe has too little ordinary text and is left "
        "out, so those columns rank five writers. Every run passed its own check within one "
        "voice. Smallest model size (125M). From the author-model result file "
        "(data/lab/two_voices/result_author_models.json).</figcaption></figure>"
    )
