"""BOM-105: each writer's gap between voices, on common words and on both style encoders."""

from __future__ import annotations

import json
from pathlib import Path

WORDS = Path("data/lab/two_voices/result.json")
ENCODERS = Path("data/lab/two_voices/result_encoders.json")
WRITERS = [
    ("joseph_smith", "Joseph Smith"),
    ("john_wroe", "John Wroe"),
    ("joanna_southcott", "Joanna Southcott"),
    ("anna_trapnel", "Anna Trapnel"),
    ("richard_snowden", "Richard Snowden"),
    ("elias_smith", "Elias Smith"),
]
XMAX = 1.5


def _panel(gaps: dict, x0: float, w: float, top: int, rh: int, title: str) -> list[str]:
    def x(v: float) -> float:
        return x0 + w * min(v, XMAX) / XMAX

    bottom = top + rh * len(WRITERS)
    out = [
        f'<text x="{x0 + w / 2:.1f}" y="14" text-anchor="middle" font-weight="700">{title}</text>',
        f'<line x1="{x0}" x2="{x0 + w}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>',
        f'<line x1="{x(1):.1f}" x2="{x(1):.1f}" y1="{top - 6}" y2="{bottom}" '
        'stroke="var(--text-3)" stroke-dasharray="3 3"/>',
    ]
    for t in (0, 0.5, 1.0):
        out.append(
            f'<text x="{x(t):.1f}" y="{bottom + 15}" text-anchor="middle" font-size="11">'
            f"{t:g}</text>"
        )
    for k, (key, name) in enumerate(WRITERS):
        lo, mid, hi = gaps[key]["gap_index"]
        y = top + k * rh + rh / 2
        col = "var(--s3)" if key == "joseph_smith" else "var(--s1)"
        out.append(
            f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{y:.1f}" y2="{y:.1f}" '
            f'stroke="{col}" stroke-width="2" opacity="0.5"/>'
            f'<circle cx="{x(mid):.1f}" cy="{y:.1f}" r="5" fill="{col}">'
            f"<title>{name}: {mid:.2f} (95% range {lo:.2f} to {hi:.2f})</title></circle>"
        )
    return out


def figure() -> str:
    words = json.loads(WORDS.read_text())["gaps"]["per_writer"]
    enc = json.loads(ENCODERS.read_text())["encoders"]
    lab_w, gap, top, rh = 120, 16, 34, 24
    pw = (640 - lab_w - 2 * gap - 6) / 3
    h = top + rh * len(WRITERS) + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Each writer\'s gap '
        "between their scripture voice and their ordinary voice, on three measures; 1.0 means "
        'as far apart as two different people">'
    ]
    for k, (_, name) in enumerate(WRITERS):
        y = top + k * rh + rh / 2
        weight = ' font-weight="700"' if k == 0 else ""
        out.append(f'<text x="{lab_w - 8}" y="{y + 4:.1f}" text-anchor="end"{weight}>{name}</text>')
    panels = [
        (words, "Common words"),
        (enc["bom30"]["gaps"]["per_writer"], "First encoder"),
        (enc["v2"]["gaps"]["per_writer"], "Second encoder"),
    ]
    for i, (gaps, title) in enumerate(panels):
        out += _panel(gaps, lab_w + i * (pw + gap), pw, top, rh, title)
    out.append(
        f'<text x="{640 - 4}" y="{h - 4}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">gap between the two voices (dashed line: two different people)'
        "</text></svg>"
    )
    return (
        '<figure class="fig"><h4>How far apart each writer\'s two voices are</h4>'
        '<p class="sub">Each dot is one writer: how far their scripture voice sits from their '
        "ordinary voice, measured against the distance between two different writers.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Joseph Smith</span>'
        '<span><i style="background:var(--s1)"></i>the other five writers</span></div>'
        + "".join(out)
        + "<figcaption>At 1.0 a writer's two voices are as far apart as two strangers. Lines "
        "are 95% ranges from resampling the passages. Common words: the 150 commonest words; "
        "the encoders are the first study's two style encoders. From the two-voices result "
        "files (data/lab/two_voices/result.json and result_encoders.json).</figcaption></figure>"
    )
