"""BOM-126 What's left: Davis's fourteen elements, how many each martyr story shares with Abinadi.

One bar per text: Faithful's trial (Bunyan), Stephen (Acts 6-9) and the 30 drawn Foxe narratives,
sorted, with the second model's count as a tick. Numbers from
data/lab/reruns/claimed_sources/davis.json (python -m lab.claimed_sources_davis score).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/claimed_sources/davis.json")


def figure() -> str:
    res = json.loads(RESULT.read_text())
    a = res["elements_first"]["rows"]
    b = res["elements_second"]["rows"]
    kinds = {k: v["kind"] for k, v in res["texts"].items()}
    names = [k for k in a if kinds[k] in ("named", "comparison", "foxe")]
    names.sort(key=lambda k: (-a[k]["shared_with_abinadi"], k))
    x0, w, rh, top = 150, 420, 11, 6
    h = top + rh * len(names) + 30
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Elements of Davis\'s '
        'fourteen shared with Abinadi, for Faithful, Stephen and 30 Foxe narratives">'
    ]
    for i, k in enumerate(names):
        y = top + rh * i
        n1, n2 = a[k]["shared_with_abinadi"], b.get(k, {}).get("shared_with_abinadi")
        col = {"named": "var(--s3)", "comparison": "var(--s2)"}.get(kinds[k], "var(--neutral)")
        label = {"faithful": "Faithful (Bunyan)", "stephen_acts": "Stephen (Acts)"}.get(k, "")
        if label:
            out.append(
                f'<text x="{x0 - 6}" y="{y + 9}" text-anchor="end" font-size="11">{label}</text>'
            )
        out.append(
            f'<rect x="{x0}" y="{y + 1}" width="{w * n1 / 14:.1f}" height="{rh - 3}" '
            f'fill="{col}"><title>{k}: {n1} of 14 (first model), {n2} (second)</title></rect>'
        )
        if n2 is not None:
            tx = x0 + w * n2 / 14
            out.append(
                f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{y}" y2="{y + rh - 1}" '
                'stroke="var(--text)" stroke-width="1.5"/>'
            )
    y = top + rh * len(names) + 4
    out.append(f'<line x1="{x0}" x2="{x0 + w}" y1="{y}" y2="{y}" stroke="var(--text)"/>')
    for v in (0, 2, 4, 6, 8, 10, 12, 14):
        tx = x0 + w * v / 14
        out.append(
            f'<text x="{tx:.1f}" y="{y + 15}" text-anchor="middle" font-size="11">{v}</text>'
        )
    out.append(
        f'<text x="{x0 - 6}" y="{top + rh * 12}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">30 Foxe narratives</text></svg>'
    )
    ab = res["elements_first"]["known_answer"]["abinadi"]
    return (
        '<figure class="fig"><h4>Davis\'s fourteen, story by story</h4>'
        '<p class="sub">How many of the fourteen elements each story shares with Abinadi\'s '
        f"(Abinadi has {ab}).</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Faithful\'s trial</span>'
        '<span><i style="background:var(--s2)"></i>Stephen</span>'
        '<span><i style="background:var(--neutral)"></i>Foxe, 30 drawn by seed</span>'
        "<span>tick: the second model</span></div>" + "".join(out) + "<figcaption>Simulated "
        "judging by AI models (sonnet, then opus blind). The list was drawn by Davis from these "
        "two stories, so Faithful's count is high by construction; the Foxe bars show how far "
        "ordinary martyr stories go. Hover a bar for its counts.</figcaption></figure>"
    )
