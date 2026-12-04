"""BOM-104: how often each man wins each Lecture on Faith when the texts are resampled."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/lectures_theirway/result_interval.json")
MEN = {
    "sidney_rigdon": ("Rigdon", "var(--s1)"),
    "parley_pratt": ("Pratt", "var(--s2)"),
    "joseph_smith": ("Smith", "var(--s3)"),
    "oliver_cowdery": ("Cowdery", "var(--neutral)"),
}


def figure() -> str:
    r = json.loads(RESULT.read_text())
    lec = r["lectures"]
    names = sorted(lec, key=int)
    lab_w, top, rh, bar_w = 74, 24, 26, 640 - 74 - 50
    h = top + rh * len(names) + 22
    bar = r["clear_share"]
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of '
        f"{r['resamples']} resamples each man wins, per lecture: no lecture reaches the "
        f'{bar:.2f} bar">'
    ]
    for q in (0, 0.5, 1):
        x = lab_w + q * bar_w
        out.append(
            f'<text x="{x:.1f}" y="14" text-anchor="middle" font-size="11" '
            f'fill="var(--text-3)">{q:.0%}</text>'
        )
    for i, n in enumerate(names):
        y = top + i * rh
        out.append(f'<text x="{lab_w - 8}" y="{y + 17}" text-anchor="end">Lecture {n}</text>')
        x = lab_w
        shares = lec[n]["both"]["win_share"]
        for m, (_label, fill) in MEN.items():
            s = shares.get(m, 0)
            if not s:
                continue
            w = s * bar_w
            out.append(
                f'<rect x="{x:.1f}" y="{y + 3}" width="{w:.1f}" height="{rh - 6}" '
                f'fill="{fill}" fill-opacity="{0.85 if m == lec[n]["winner"] else 0.35}"/>'
            )
            if w > 34:
                out.append(
                    f'<text x="{x + w / 2:.1f}" y="{y + 17}" text-anchor="middle" '
                    f'font-size="11" fill="var(--text)">{s:.0%}</text>'
                )
            x += w
        out.append(
            f'<text x="{lab_w + bar_w + 6}" y="{y + 17}" font-size="11" '
            f'fill="var(--text-2)">{MEN[lec[n]["winner"]][0]}</text>'
        )
    bx = lab_w + bar * bar_w
    out.append(
        f'<line x1="{bx:.1f}" x2="{bx:.1f}" y1="{top - 2}" y2="{top + rh * len(names)}" '
        'stroke="var(--text)" stroke-dasharray="3 3"/>'
        f'<text x="{bx:.1f}" y="{h - 4}" text-anchor="middle" font-size="11" '
        f'fill="var(--text-2)">bar: {bar:.0%}</text>'
    )
    out.append("</svg>")
    legend = "".join(
        f'<span><i style="background:{fill}"></i>{name}</span>' for name, fill in MEN.values()
    )
    return (
        '<figure class="fig"><h4>How firm is each lecture\'s winner?</h4>'
        f'<p class="sub">{r["resamples"]:,} redraws of each man\'s training text and of the '
        "lecture's own words; the dark part of each bar is the winner on the real text.</p>"
        f'<div class="legend">{legend}</div>' + "".join(out) + "<figcaption>Common words, "
        "Burrows's Delta, the one measure that passed the check. A winner counts as firm only "
        "past the dashed line. From data/lab/reruns/lectures_theirway/result_interval.json."
        "</figcaption></figure>"
    )
