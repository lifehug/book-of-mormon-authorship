"""BOM-131: the judge's check, then each commentary's answers (reported, not scored)."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/luke12_commentaries/result.json")
NAMES = {
    "henry": "Henry",
    "clarke": "Clarke",
    "poole": "Poole",
    "burkitt": "Burkitt",
    "baxter": "Baxter",
    "hammond": "Hammond",
    "pitman": "Pitman",
    "brown": "Brown",
    "macknight": "Macknight",
    "wesley": "Wesley",
    "guyse": "Guyse",
    "scott": "Scott",
    "doddridge": "Doddridge",
}
PARTS = [("yes", "var(--s3)"), ("no", "var(--s1)"), ("unclear", "var(--neutral)")]


def _svg(res: dict) -> str:
    x0, x1, rh = 200, 470, 20
    ka = res["known_answer"]
    items = ka["items"]
    scale = (x1 - x0) / items
    out = []
    y = 16
    out.append(
        f'<text x="{x0}" y="{y}" font-weight="700">The check: {items} made-up uses that follow '
        "one note and not the other</text>"
    )
    y += 12
    check = [
        ("right: yes for the note followed", ka["yes_right"], "var(--s3)"),
        ("wrong: yes for the other note", items - ka["no_right"], "var(--s3)"),
    ]
    for label, n, col in check:
        out.append(
            f'<text x="{x0 - 8}" y="{y + 14}" text-anchor="end">{label}</text>'
            f'<rect x="{x0}" y="{y + 3}" width="{n * scale:.1f}" height="14" fill="{col}"/>'
            f'<text x="{x0 + n * scale + 6:.1f}" y="{y + 14}" font-size="11">{n} of {items}'
            "</text>"
        )
        y += rh + 4
    y += 22
    real = res["real_reported"]
    mx = max(v["asked"] for v in real.values())
    scale = (x1 - x0) / mx
    out.append(
        f'<text x="{x0}" y="{y}" font-weight="700">The real questions: does the book use the '
        "verse as this note reads it?</text>"
    )
    y += 10
    order = sorted(real, key=lambda k: (-real[k]["asked"], list(NAMES).index(k)))
    for key in order:
        v = real[key]
        out.append(f'<text x="{x0 - 8}" y="{y + 14}" text-anchor="end">{NAMES[key]}</text>')
        bx = x0
        for part, col in PARTS:
            n = v.get(part, 0)
            if n:
                out.append(
                    f'<rect x="{bx:.1f}" y="{y + 4}" width="{n * scale - 1:.1f}" height="13" '
                    f'fill="{col}"><title>{NAMES[key]}: {part} {n}</title></rect>'
                )
                bx += n * scale
        yes = v.get("yes", 0)
        out.append(
            f'<text x="{bx + 6:.1f}" y="{y + 14}" font-size="11">{yes} of {v["asked"]} yes, '
            f"{v['verses']} verses</text>"
        )
        y += rh
    return (
        f'<svg viewBox="0 0 640 {y + 8}" width="100%" role="img" aria-label="The judge\'s '
        "check, which it failed by saying yes too easily, and each commentary's yes, no and "
        'unclear answers on the Luke 12 passages">' + "".join(out) + "</svg>"
    )


def figure() -> str:
    res = json.loads(RESULT.read_text())
    real = res["real_reported"]
    yes = sum(v.get("yes", 0) for v in real.values())
    asked = sum(v["asked"] for v in real.values())
    return (
        '<figure class="fig"><h4>Thirteen commentaries on Luke 12</h4>'
        '<p class="sub">Top: the check the judge had to pass, and failed. Bottom: its answers on '
        "the real passages, reported without a verdict.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>yes</span>'
        '<span><i style="background:var(--s1)"></i>no</span>'
        '<span><i style="background:var(--neutral)"></i>unclear (note cut off)</span></div>'
        + _svg(res)
        + f"<figcaption>{yes} yes in {asked} questions. Judging by an AI model (simulated). "
        "From data/lab/reruns/luke12_commentaries/result.json.</figcaption></figure>"
    )
