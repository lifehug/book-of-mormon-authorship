"""BOM-101: finding seven unseen writers across their voices, snapshot by snapshot."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/two_voices/result_voice_encoder_more.json")
LO, HI = 0.5, 0.85


def figure() -> str:
    res = json.loads(RESULT.read_text())
    macro = res["paired"]["macro"]
    steps = list(res["settings"]["snapshots"])
    x0, x1, top, bottom = 60, 600, 20, 200

    def x(step: int) -> float:
        return x0 + (x1 - x0) * step / 1600

    def y(v: float) -> float:
        return bottom - (bottom - top) * (v - LO) / (HI - LO)

    out = [
        '<svg viewBox="0 0 640 250" width="100%" role="img" aria-label="Share of seven unseen '
        "writers' passages matched across their two voices: the second encoder at the start, "
        'then each snapshot of the voice-trained encoder; none is higher">'
    ]
    for t in (0.5, 0.6, 0.7, 0.8):
        out.append(
            f'<line x1="{x0}" x2="{x1}" y1="{y(t):.1f}" y2="{y(t):.1f}" stroke="var(--surface-2)"/>'
            f'<text x="{x0 - 6}" y="{y(t) + 4:.1f}" text-anchor="end" font-size="11">'
            f"{t:.0%}</text>"
        )
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for s in (0, 250, 500, 750, 1000, 1250, 1600):
        out.append(
            f'<text x="{x(s):.1f}" y="{bottom + 16}" text-anchor="middle" font-size="11">{s}</text>'
        )
    lo1, mid1, hi1 = macro["bom30"]["never_seen"]
    out.append(
        f'<line x1="{x0}" x2="{x1}" y1="{y(mid1):.1f}" y2="{y(mid1):.1f}" '
        'stroke="var(--neutral)" stroke-width="2" stroke-dasharray="5 4"/>'
        f'<text x="{x1}" y="{y(mid1) + 16:.1f}" text-anchor="end" font-size="11" '
        f'fill="var(--text-3)">first encoder, {mid1:.0%}</text>'
    )
    pts = [(0, macro["v2"]["never_seen"], "second encoder (start)")]
    pts += [(int(s.split("_")[1]), macro[s]["never_seen"], f"after {int(s.split('_')[1])} steps")
            for s in steps]  # fmt: skip
    line = " ".join(f"{x(s):.1f},{y(m):.1f}" for s, (_, m, _), _ in pts)
    out.append(f'<polyline points="{line}" fill="none" stroke="var(--s1)" stroke-width="1.5"/>')
    for s, (lo, mid, hi), label in pts:
        col = "var(--s3)" if s == 0 else "var(--s1)"
        out.append(
            f'<line x1="{x(s):.1f}" x2="{x(s):.1f}" y1="{y(lo):.1f}" y2="{y(hi):.1f}" '
            f'stroke="{col}" stroke-width="2" opacity="0.45"/>'
            f'<circle cx="{x(s):.1f}" cy="{y(mid):.1f}" r="5" fill="{col}">'
            f"<title>{label}: {mid:.1%} ({lo:.1%} to {hi:.1%})</title></circle>"
        )
    out.append(
        f'<text x="{x(0) + 8:.1f}" y="{y(macro["v2"]["never_seen"][1]) - 8:.1f}" font-size="11">'
        "second encoder, where training started</text>"
        f'<text x="{x1}" y="{bottom + 34}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">training steps against the voice</text></svg>'
    )
    return (
        '<figure class="fig"><h4>Training against the voice did not help</h4>'
        '<p class="sub">Seven writers no encoder had seen: how often each one\'s passages in one '
        "voice are matched to their own writing in the other. Lines are 95% ranges.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>second encoder, before '
        'training</span><span><i style="background:var(--s1)"></i>each saved snapshot of the new '
        "encoder</span></div>" + "".join(out) + "<figcaption>The seven: Joseph Smith, John Wroe, "
        "Anna Trapnel, Richard Snowden, Ellen G. White, Andrew Jackson Davis and William Blake. "
        "Shares are the middle of 1,000 resamples. From data/lab/two_voices/"
        "result_voice_encoder_more.json.</figcaption></figure>"
    )
