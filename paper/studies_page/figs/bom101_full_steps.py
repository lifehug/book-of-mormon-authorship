"""BOM-101 full size: seven never-seen writers across their voices, all 80 snapshots."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/two_voices/result_voice_encoder_full.json")
LO, HI = 0.55, 0.9
LAST = 20000


def figure() -> str:
    res = json.loads(RESULT.read_text())
    macro = res["writers"]["paired"]["macro"]
    kept = res["kept_snapshot"]
    snaps = sorted(k for k in macro if k.startswith("full_step_"))
    x0, x1, top, bottom = 60, 600, 20, 200

    def x(step: int) -> float:
        return x0 + (x1 - x0) * step / LAST

    def y(v: float) -> float:
        return bottom - (bottom - top) * (v - LO) / (HI - LO)

    out = [
        '<svg viewBox="0 0 640 250" width="100%" role="img" aria-label="Share of seven never-seen '
        "writers' passages matched across their two voices, for each of 80 snapshots of the "
        'full-size encoder, against the second encoder">'
    ]
    for t in (0.6, 0.7, 0.8, 0.9):
        out.append(
            f'<line x1="{x0}" x2="{x1}" y1="{y(t):.1f}" y2="{y(t):.1f}" stroke="var(--surface-2)"/>'
            f'<text x="{x0 - 6}" y="{y(t) + 4:.1f}" text-anchor="end" font-size="11">'
            f"{t:.0%}</text>"
        )
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for s in range(0, LAST + 1, 5000):
        out.append(
            f'<text x="{x(s):.1f}" y="{bottom + 16}" text-anchor="middle" font-size="11">'
            f"{s:,}</text>"
        )
    lo2, mid2, hi2 = macro["v2"]["never_seen"]
    out.append(
        f'<rect x="{x0}" y="{y(hi2):.1f}" width="{x1 - x0}" height="{y(lo2) - y(hi2):.1f}" '
        'fill="var(--s3)" opacity="0.12"/>'
        f'<line x1="{x0}" x2="{x1}" y1="{y(mid2):.1f}" y2="{y(mid2):.1f}" stroke="var(--s3)" '
        'stroke-width="2" stroke-dasharray="5 4"/>'
        f'<text x="{x1}" y="{y(lo2) + 14:.1f}" text-anchor="end" font-size="11" '
        f'fill="var(--text-3)">second encoder, {mid2:.0%} (shaded: 95% range)</text>'
    )
    pts = [(int(s.split("_")[-1]), s, macro[s]["never_seen"]) for s in snaps]
    line = " ".join(f"{x(st):.1f},{y(m[1]):.1f}" for st, _, m in pts)
    out.append(f'<polyline points="{line}" fill="none" stroke="var(--s1)" stroke-width="1.5"/>')
    for st, s, (lo, mid, hi) in pts:
        big = s == kept
        out.append(
            f'<circle cx="{x(st):.1f}" cy="{y(mid):.1f}" r="{5 if big else 2.5}" '
            f'fill="{"var(--s2)" if big else "var(--s1)"}">'
            f"<title>after {st:,} steps: {mid:.1%} ({lo:.1%} to {hi:.1%})</title></circle>"
        )
    kst = int(kept.split("_")[-1])
    out.append(
        f'<text x="{x(kst) + 8:.1f}" y="{y(macro[kept]["never_seen"][1]) + 16:.1f}" '
        f'font-size="11">kept snapshot ({kst:,} steps), chosen on validation</text>'
        f'<text x="{x1}" y="{bottom + 34}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">training steps against the voice</text></svg>'
    )
    return (
        '<figure class="fig"><h4>At full size, the snapshots scatter around the second '
        "encoder</h4>"
        '<p class="sub">Seven writers no encoder had seen: how often each one\'s passages in one '
        "voice are matched to their own writing in the other, for all 80 saved snapshots.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>second encoder, where '
        'training started</span><span><i style="background:var(--s1)"></i>each snapshot of the '
        'full-size encoder</span><span><i style="background:var(--s2)"></i>the kept snapshot'
        "</span></div>" + "".join(out) + "<figcaption>The seven: Joseph Smith, John Wroe, Anna "
        "Trapnel, Richard Snowden, Ellen G. White, Andrew Jackson Davis and William Blake. Shares "
        "are the middle of 1,000 resamples. From data/lab/two_voices/"
        "result_voice_encoder_full.json.</figcaption></figure>"
    )
