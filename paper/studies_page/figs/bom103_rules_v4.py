"""BOM-103: each topic rule's precision before and after its one rewrite (post hoc)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from bom103_rules import LABELS  # noqa: E402

RESULT = Path("data/lab/debates/precision_v4.json")


def _svg(res: dict) -> str:
    t = res["topics"]
    bar = res["precision_min"]
    order = sorted(t, key=lambda k: -(t[k]["precision_v4"] or 0))
    x0, x1, rh, top = 200, 560, 15, 26
    h = top + rh * len(order) + 26

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Each of 39 topic '
        'rules: the share of its catches really about the topic, before and after its rewrite">'
    ]
    for k, key in enumerate(order):
        r = t[key]
        y = top + k * rh + 7
        old, new = r["precision_v3"], r["precision_v4"]
        c = "var(--s1)" if r["passes"] else "var(--neutral)"
        out.append(
            f'<text x="{x0 - 8}" y="{y + 4}" text-anchor="end" font-size="11">'
            f"{LABELS.get(key, key.replace('_', ' '))}</text>"
        )
        if new is not None and old is not None and r["rewritten"]:
            out.append(
                f'<line x1="{x(old):.1f}" x2="{x(new):.1f}" y1="{y}" y2="{y}" '
                'stroke="var(--text-3)"/>'
                f'<circle cx="{x(old):.1f}" cy="{y}" r="3" fill="none" stroke="var(--text-2)"/>'
            )
        if new is not None:
            out.append(
                f'<circle cx="{x(new):.1f}" cy="{y}" r="4" fill="{c}"><title>'
                f"{old:.2f} then {new:.2f}; hits {r['hits_v3']:,} then {r['hits_v4']:,}"
                "</title></circle>"
                f'<text x="{x1 + 30}" y="{y + 4}" font-size="11" fill="var(--text-2)" '
                f'text-anchor="end">{new:.2f}</text>'
            )
    end = top + rh * len(order)
    out.append(
        f'<line x1="{x(bar):.1f}" x2="{x(bar):.1f}" y1="{top - 8}" y2="{end}" '
        'stroke="var(--text)" stroke-dasharray="3 3"/>'
        f'<text x="{x(bar):.1f}" y="{top - 12}" text-anchor="middle" font-size="11">'
        f"bar, {bar}</text>"
    )
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<text x="{x(v):.1f}" y="{end + 16}" text-anchor="middle" fill="var(--text-2)">'
            f"{v:g}</text>"
        )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    n = len(res["topics"])
    return (
        '<figure class="fig"><h4>The topic rules, rewritten once</h4>'
        '<p class="sub">Share of each rule\'s catches really about the topic: open circle before '
        "the rewrite, filled circle after (a fresh sample of up to 120 for each rewritten "
        "rule).</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>passes (0.8 and at least '
        f"{res['min_rule_hits']} hits)</span>"
        '<span><i style="background:var(--neutral)"></i>dropped</span></div>'
        + _svg(res)
        + f"<figcaption>{len(res['passing'])} of {n} rules pass. Post hoc: the rules were "
        "rewritten after the first reading was seen. Simulated judging: "
        f"{res['counts']['answered']:,} new passages read by one AI model. Sources: "
        "data/lab/debates/precision_v3.json and precision_v4.json.</figcaption></figure>"
    )
