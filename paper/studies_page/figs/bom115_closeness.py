"""BOM-115: how close each text's war vocabulary is to each war tradition."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/warfare/result.json")

TRAD = [
    ("near_east", "Bible and Josephus", "var(--s1)"),
    ("mound_builder", "Mound-builder and Indian-war writing", "var(--s2)"),
    ("conquest_mexico", "Conquest of Mexico", "var(--s3)"),
    ("american_wars", "American wars, 1775-1815", "var(--neutral)"),
]


def _rows(res: dict) -> list[tuple[str, dict]]:
    c = res["book_of_mormon"]["controls_placement"]
    return [
        ("Book of Mormon", res["book_of_mormon"]["placement"]["whole"]["similarity"]),
        ("The Late War (1816)", c["late_war_1816"]["whole"]["similarity"]),
        ("Spalding's manuscript", c["spalding_manuscript_story_1885"]["whole"]["similarity"]),
    ]


def _svg(res: dict) -> str:
    rows = _rows(res)
    x0, bw, rh, top = 170, 440, 46, 12
    lo, hi = 0.3, 0.75

    def x(v: float) -> float:
        return x0 + bw * (v - lo) / (hi - lo)

    bottom = top + rh * len(rows)
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Closeness of the war '
        "vocabulary of the Book of Mormon, The Late War and Spalding's manuscript to four war "
        'traditions">'
    ]
    for k, (lab, sim) in enumerate(rows):
        y = top + k * rh + rh / 2
        out.append(f'<text x="{x0 - 10}" y="{y + 4:.1f}" text-anchor="end" '
                   f'font-weight="{700 if k == 0 else 400}">{lab}</text>')  # fmt: skip
        out.append(
            f'<line x1="{x0}" x2="{x0 + bw}" y1="{y:.1f}" y2="{y:.1f}" stroke="var(--neutral)" '
            'stroke-dasharray="2 3"/>'
        )
        for j, (key, name, col) in enumerate(TRAD):
            v = sim[key]
            cy = y + (j - 1.5) * 4  # a small vertical offset so near-equal values both show
            out.append(
                f'<circle cx="{x(v):.1f}" cy="{cy:.1f}" r="6" fill="{col}" fill-opacity="0.9">'
                f"<title>{lab} to {name}: {v:.2f}</title></circle>"
            )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (0.3, 0.4, 0.5, 0.6, 0.7):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t:.1f}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">closeness of war vocabulary (1.0 = identical)</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    leg = "".join(f'<span><i style="background:{col}"></i>{name}</span>' for _k, name, col in TRAD)
    return (
        '<figure class="fig"><h4>Whose wars does it sound like?</h4>'
        '<p class="sub">Closeness of each text\'s war passages to four traditions, by the '
        "terms they use. Further right is closer.</p>"
        f'<div class="legend">{leg}</div>' + _svg(res) + "<figcaption>The Late War is a "
        "Bible-style account of the War of 1812; Spalding's manuscript is a novel about ancient "
        "America. Both ride along as controls. From the warfare result file "
        "(data/lab/setting/warfare/result.json).</figcaption></figure>"
    )
