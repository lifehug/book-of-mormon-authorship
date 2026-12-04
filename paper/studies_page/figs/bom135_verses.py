"""BOM-135 What's left: which verses of 2 Nephi 28 each point makes, in order.

Two panels on the same axes: the chapter's own outline (the known answer, a rising line) and
Chapin's ten numbered heads. A dot is a verse a model named for a point; blue for sonnet, green
for opus. Numbers from data/lab/reruns/sermon_outline/verses.json (python -m lab.sermon_verses
score).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/sermon_outline/verses.json")
COL = {"sonnet": "var(--s1)", "opus": "var(--s2)"}


def _panel(
    x0: int, title: str, rows: dict[str, list[list[int]]], labels: list[str], n: int
) -> tuple[str, int]:
    w, top, rh = 260, 34, 18
    out = [f'<text x="{x0}" y="16" font-weight="700">{title}</text>']
    h = top + rh * len(labels)
    for v in (1, 8, 16, 24, 32):
        if v > n:
            continue
        x = x0 + w * (v - 1) / (n - 1)
        out.append(
            f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{top - 6}" y2="{h}" stroke="var(--surface-2)"/>'
            f'<text x="{x:.1f}" y="{h + 14}" text-anchor="middle" font-size="11">{v}</text>'
        )
    for i, lab in enumerate(labels):
        y = top + rh * i + 6
        out.append(
            f'<text x="{x0 - 6}" y="{y + 4}" text-anchor="end" font-size="11" '
            f'fill="var(--text-2)">{lab}</text>'
        )
        for k, (model, per) in enumerate(rows.items()):
            for v in per[i]:
                x = x0 + w * (v - 1) / (n - 1)
                out.append(
                    f'<circle cx="{x:.1f}" cy="{y + (k * 5 - 2.5):.1f}" r="3.2" '
                    f'fill="{COL[model]}"><title>{model}: {lab}, verse {v}</title></circle>'
                )
    out.append(
        f'<text x="{x0 + w / 2}" y="{h + 30}" text-anchor="middle" font-size="11" '
        f'fill="var(--text-3)">verse of 2 Nephi 28</text>'
    )
    return "".join(out), h + 36


def figure() -> str:
    res = json.loads(RESULT.read_text())
    n = res["verses"]
    target = {m: res[f"points_{m}"]["rows"]["target"]["verses"] for m in ("sonnet", "opus")}
    heads = res["chapin_heads"]
    order = list(heads["sonnet"]["by_head"])
    hd = {m: [heads[m]["by_head"][k] or [] for k in order] for m in ("sonnet", "opus")}
    left, h1 = _panel(
        110, "The chapter's own outline", target, [f"point {i}" for i in range(1, 13)], n
    )
    right, h2 = _panel(430, "Chapin's ten heads", hd, order, n)
    svg = (
        f'<svg viewBox="0 0 700 {max(h1, h2)}" width="100%" role="img" aria-label="Verses of '
        "2 Nephi 28 named for each point of the chapter's own outline and of Chapin's heads\">"
        + left
        + right
        + "</svg>"
    )
    s, o = heads["sonnet"], heads["opus"]
    return (
        '<figure class="fig"><h4>Chapin\'s heads, verse by verse</h4>'
        '<p class="sub">Each dot is a verse a model named as making the same point. An outline '
        "that follows the chapter rises from left to right.</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>sonnet</span>'
        '<span><i style="background:var(--s2)"></i>opus (blind second reading)</span></div>'
        + svg
        + f"<figcaption>Chapin's heads in the order he gives them: {s['matched']} of 10 matched "
        f"by sonnet, {s['in_order']} in rising order (chance {s['order_p']:.2f}); opus "
        f"{o['matched']} and {o['in_order']} (chance {o['order_p']:.2f}). Simulated judging by "
        "AI models. Hover a dot for its verse.</figcaption></figure>"
    )
