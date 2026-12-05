"""BOM-109: the fourth design's rules on held-out texts of known world: per world, how many pass
the known-text rule, side with their own world without passing, or do not."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/three_worlds4/held_out.json")
WORLDS = (
    ("near_east", "Near East (Bible world)"),
    ("mesoamerica", "Mesoamerica"),
    ("america_1820s", "1820s picture"),
)


def _svg(by: dict) -> str:
    x0, bw, rh, top = 200, 380, 36, 6
    most = max(r["scored"] for r in by.values()) or 1
    bottom = top + rh * len(WORLDS) + 4
    out = [
        f'<svg viewBox="0 0 640 {bottom + 40}" width="100%" role="img" aria-label="Held-out '
        'texts per world: passed, own world ahead without passing, not">'
    ]
    for k, (w, lab) in enumerate(WORLDS):
        r = by[w]
        y = top + k * rh
        lean = r["sides_with_own"] - r["passed"]
        rest = r["scored"] - r["sides_with_own"]
        out.append(f'<text x="{x0 - 8}" y="{y + 19}" text-anchor="end">{lab}</text>')
        x = x0
        for n, col, name in (
            (r["passed"], "var(--s2)", "passed"),
            (lean, "var(--s1)", "own world ahead, not passing"),
            (rest, "var(--neutral)", "another world ahead or tie"),
        ):
            wd = bw * n / most
            if n:
                out.append(
                    f'<rect x="{x:.1f}" y="{y + 6}" width="{wd:.1f}" height="18" fill="{col}">'
                    f"<title>{lab}: {n} {name}</title></rect>"
                )
            x += wd
        out.append(
            f'<text x="{x + 6:.1f}" y="{y + 19}" font-size="11" fill="var(--text-2)">'
            f"{r['passed']} of {r['scored']} pass</text>"
        )
    out.append(
        f'<text x="{x0}" y="{bottom + 20}" font-size="11" fill="var(--text-3)">held-out texts, '
        "each scored against its world's profile rebuilt without it</text>"
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    v = res["variants"][res["deciding"]]
    return (
        '<figure class="fig"><h4>The fourth design on texts it had never been checked on</h4>'
        '<p class="sub">Each reference text taken out of its own world\'s profile and placed by '
        "the known-text rule (own world ahead by 2, alone in the lead in 90% of resamples).</p>"
        '<div class="legend"><span><i style="background:var(--s2)"></i>passed</span>'
        '<span><i style="background:var(--s1)"></i>own world ahead, not enough to pass</span>'
        '<span><i style="background:var(--neutral)"></i>another world ahead, or a tie</span></div>'
        + _svg(v["by_world"])
        + "<figcaption>Simulated judging by an AI model. From the held-out result file "
        "(data/lab/setting/three_worlds4/held_out.json), deciding variant "
        + res["deciding"]
        + ".</figcaption></figure>"
    )
