"""BOM-108: where King James names in scholarly Hebrew transcription go, letters and sounds."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/names/result.json")
SOUNDS = Path("data/lab/names/sounds.json")


def _rows() -> list[tuple[str, list[float], list[float]]]:
    letters = json.loads(RESULT.read_text())["spelling_check"]
    snd = json.loads(SOUNDS.read_text())["designs"]
    rows = [
        (
            "Letters",
            letters["kjv_names_in_scholarly_dress_sent_to_kjv"],
            letters["sent_to_hebrew_inscr"],
        )
    ]
    for key, label in (("sounds", "Sounds"), ("sound_classes", "Sound classes")):
        sent = snd[key]["spelling_check"]["kjv_names_scholarly_sent_to"]
        rows.append((label, sent["kjv"], sent["hebrew_inscr"]))
    return rows


def figure() -> str:
    rows = _rows()
    lab_w, x0, x1, top, gh = 120, 124, 600, 6, 44
    h = top + gh * len(rows) + 22

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of King James '
        "names in scholarly Hebrew transcription sent to the King James list and to the Hebrew "
        'inscriptions, in letters, sounds and sound classes">'
    ]
    bottom = top + gh * len(rows)
    for t in (0, 0.25, 0.5):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{x(t):.1f}" y="{bottom + 14}" text-anchor="middle" font-size="11">'
            f"{t:.0%}</text>"
        )
    for k, (label, kjv, heb) in enumerate(rows):
        y = top + k * gh
        out.append(f'<text x="{lab_w - 8}" y="{y + 24}" text-anchor="end">{label}</text>')
        for j, (v, col) in enumerate(((kjv, "var(--s1)"), (heb, "var(--s3)"))):
            yy = y + 4 + j * 18
            mid, lo, hi = v
            out.append(
                f'<rect x="{x0}" y="{yy}" width="{max(x(mid) - x0, 1):.1f}" height="14" '
                f'fill="{col}"/>'
                f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{yy + 7}" y2="{yy + 7}" '
                'stroke="var(--text)"/>'
                f'<text x="{max(x(hi), x(mid)) + 6:.1f}" y="{yy + 11}" font-size="11" '
                f'fill="var(--text-2)">{mid:.0%}</text>'
            )
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>Bible names in Hebrew dress go to Hebrew</h4>'
        '<p class="sub">King James names written as scholars transcribe the Hebrew: the share '
        "the model sends back to the King James list, and the share it sends to the Hebrew "
        "inscriptions, in each design.</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>to the King James list'
        '</span><span><i style="background:var(--s3)"></i>to the Hebrew inscriptions</span>'
        "</div>" + "".join(out) + "<figcaption>Black lines are 95% ranges. From "
        "data/lab/names/result.json and data/lab/names/sounds.json.</figcaption></figure>"
    )
