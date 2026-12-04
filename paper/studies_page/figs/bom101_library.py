"""BOM-101: the library search on the 727 known books, second encoder against the new one."""

from __future__ import annotations

import json
from pathlib import Path

OLD = Path("data/sweep/coverage_episodes_v2.json")
NEW = Path("data/lab/two_voices/voice_encoder_727/coverage_episodes_voice.json")
ROWS = [
    ("all", "All known books"),
    ("genre_cross", "Author's other writing in another genre"),
    ("genre_same", "Author's other writing in the same genre"),
    ("book_genre_sermon_devotional", "Sermons and devotional books"),
]


def _panel(old: dict, new: dict, k: str, x0: float, w: float, top: int, rh: int, title: str):
    def x(v: float) -> float:
        return x0 + w * v / 0.8

    bottom = top + rh * len(ROWS)
    out = [
        f'<text x="{x0 + w / 2:.1f}" y="14" text-anchor="middle" font-weight="700">{title}</text>',
        f'<line x1="{x0}" x2="{x0 + w}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>',
    ]
    for t in (0, 0.2, 0.4, 0.6):
        out.append(
            f'<text x="{x(t):.1f}" y="{bottom + 15}" text-anchor="middle" font-size="11">'
            f"{t:.0%}</text>"
        )
    for i, (g, _) in enumerate(ROWS):
        y = top + i * rh + rh / 2
        a, b = old[g]["whole"][k], new[g]["whole"][k]
        out.append(
            f'<line x1="{x(a):.1f}" x2="{x(b):.1f}" y1="{y:.1f}" y2="{y:.1f}" '
            'stroke="var(--neutral)" stroke-width="2"/>'
            f'<circle cx="{x(a):.1f}" cy="{y:.1f}" r="5" fill="var(--s3)">'
            f"<title>second encoder: {a:.1%}</title></circle>"
            f'<circle cx="{x(b):.1f}" cy="{y:.1f}" r="4" fill="var(--s1)">'
            f"<title>new encoder: {b:.1%}</title></circle>"
        )
    return out


def figure() -> str:
    old = json.loads(OLD.read_text())["groups"]
    new = json.loads(NEW.read_text())
    authors = new["gallery"]["all"]
    new = new["groups"]
    lab_w, gap, top, rh = 250, 20, 30, 34
    pw = (640 - lab_w - gap - 10) / 2
    h = top + rh * len(ROWS) + 26
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="How often each known '
        "book's true author comes first, or in the top ten, under the second encoder and the "
        'new one">'
    ]
    for i, (g, label) in enumerate(ROWS):
        y = top + i * rh + rh / 2
        out.append(
            f'<text x="{lab_w - 8}" y="{y:.1f}" text-anchor="end">{label}</text>'
            f'<text x="{lab_w - 8}" y="{y + 13:.1f}" text-anchor="end" font-size="11" '
            f'fill="var(--text-3)">{old[g]["n"]} books</text>'
        )
    out += _panel(old, new, "1", lab_w, pw, top, rh, "True author first")
    out += _panel(old, new, "10", lab_w + pw + gap, pw, top, rh, "In the top ten")
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>The whole library search, before and after</h4>'
        f'<p class="sub">Each known book\'s author searched for among {authors:,} authors.</p>'
        '<div class="legend"><span><i style="background:var(--s3)"></i>second encoder</span>'
        '<span><i style="background:var(--s1)"></i>new encoder, trained against the voice</span>'
        "</div>" + "".join(out) + "<figcaption>The cross-genre row is the one training against "
        "the voice was meant to help. From data/sweep/coverage_episodes_v2.json and "
        "data/lab/two_voices/voice_encoder_727/coverage_episodes_voice.json.</figcaption>"
        "</figure>"
    )
