"""BOM-119: agentive "of" as a share of living agents, read case by case, beside Carmack's."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/emode_syntax/two_features.json")
ROWS = [
    ("kjv", "King James Bible", "var(--neutral)"),
    ("book_of_mormon", "Book of Mormon (1830)", "var(--s3)"),
    ("linning", "First Book of Napoleon (1809)", "var(--s1)"),
    ("snowden", "The American Revolution (1793)", "var(--s1)"),
    ("hunt", "The Late War (1816)", "var(--s1)"),
    ("leacock", "American Chronicles (1775)", "var(--s1)"),
]


def figure() -> str:
    res = json.loads(RESULT.read_text())
    ours = res["second_reading"]["texts"]
    pub = {r["text"]: r["published"] for r in res["carmack"] if r["feature"] == "agent_of_share"}
    lab_w, x0, x1, top, rh = 216, 220, 600, 6, 26
    h = top + rh * len(ROWS) + 22

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of passives '
        "with a living agent that name it with of rather than by, by text, with Carmack's "
        'published estimates">'
    ]
    bottom = top + rh * len(ROWS)
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{x(t):.1f}" y="{bottom + 14}" text-anchor="middle" font-size="11">'
            f"{t:.0%}</text>"
        )
    for k, (key, label, col) in enumerate(ROWS):
        a = ours[key]["agent"]
        mid, (lo, hi) = a["agent_of_share"] or 0.0, a["agent_of_share_ci"] or (0.0, 0.0)
        y = top + k * rh
        n = a["agent_of"] + a["agent_by"]
        out.append(
            f'<text x="{lab_w - 8}" y="{y + 17}" text-anchor="end">{label}</text>'
            f'<rect x="{x0}" y="{y + 6}" width="{max(x(mid) - x0, 1):.1f}" height="14" '
            f'fill="{col}"/>'
            f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{y + 13}" y2="{y + 13}" '
            'stroke="var(--text)"/>'
            f'<text x="{max(x(hi), x(mid)) + 6:.1f}" y="{y + 17}" font-size="11" '
            f'fill="var(--text-2)">{mid:.0%} of {n}</text>'
        )
        if key in pub:
            px = x(pub[key])
            out.append(
                f'<path d="M{px:.1f} {y + 2} l-4 -4 h8 z" fill="var(--text)"/>'
                f'<line x1="{px:.1f}" x2="{px:.1f}" y1="{y + 2}" y2="{y + 22}" '
                'stroke="var(--text)" stroke-dasharray="2 2"/>'
            )
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>"Commanded of the Lord": how often "of" names the doer</h4>'
        '<p class="sub">Of the passives whose doer is a living being, the share that name it '
        'with "of" rather than "by". Counted where two model readings agree; the dashed mark is '
        "Carmack's published figure.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s1)"></i>Carmack\'s four Bible-style books</span>'
        '<span><i style="background:var(--neutral)"></i>King James Bible</span></div>'
        + "".join(out)
        + "<figcaption>Black lines are 95% ranges. Simulated judging by two AI models. From "
        "data/lab/reruns/emode_syntax/two_features.json.</figcaption></figure>"
    )
