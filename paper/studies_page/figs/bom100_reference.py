"""BOM-100: what subtracting a scripture-voice reference changes, with its 95% range."""

from __future__ import annotations

import json
from pathlib import Path

LIGHT = Path("data/lab/two_voices/result_voice_reference.json")
FULL = Path("data/lab/two_voices/result_voice_reference_converged.json")
LO, HI = -0.15, 0.10


def _rows() -> list[tuple[str, str, float, float, float, str]]:
    light = json.loads(LIGHT.read_text())["runs"]
    full = json.loads(FULL.read_text())
    rows = []
    for run, dose in (("masked_small", "small dose"), ("masked_larger", "four times larger")):
        base = light[run]["scorings"]["base_scaled"]["cross_voice"]["macro"]
        for key, src, label in (
            ("voice_out_scaled", light[run]["scorings"], "light reference"),
            ("voice_loo_scaled", light[run]["scorings"], "light, leaving out the writer"),
            ("voice_conv_scaled", full["two_voices"]["runs"][run]["scorings"], "fully trained"),
        ):
            cv = src[key]["cross_voice"]
            lo, hi = cv["minus_base_scaled_ci"]
            rows.append((dose, label, cv["minus_base_scaled"], lo, hi, f"from {base:.1%}"))
    bench = full["benchmark_55"]
    for key, label in (("full_list", "all 55"), ("decision_list", "12 similar names")):
        b = bench[key]
        lo, hi = b["interval"]
        rows.append(
            (
                "55 known authors",
                label,
                b["voice_minus_base_scaled"],
                lo,
                hi,
                f"from {b['base_scaled']:.1%}",
            )  # fmt: skip
        )
    return rows


def figure() -> str:
    rows = _rows()
    lab_w, x0, x1, top, rh = 230, 236, 560, 40, 22
    groups = []
    for r in rows:
        if r[0] not in groups:
            groups.append(r[0])
    h = top + rh * (len(rows) + len(groups)) + 30

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (v - LO) / (HI - LO)

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Change in how often '
        "the right writer is found when a scripture-voice reference is subtracted; every range "
        'crosses zero">'
    ]
    bottom = h - 30
    out.append(
        f'<line x1="{x(0):.1f}" x2="{x(0):.1f}" y1="{top - 8}" y2="{bottom}" '
        'stroke="var(--text)" stroke-dasharray="3 3"/>'
        f'<text x="{x(0):.1f}" y="{top - 14}" text-anchor="middle" font-size="11">no change'
        "</text>"
        f'<text x="{x(LO) + 2:.1f}" y="{top - 14}" font-size="11" fill="var(--text-3)">'
        "&#8592; worse</text>"
        f'<text x="{x(HI) - 2:.1f}" y="{top - 14}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">better &#8594;</text>'
        f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>'
        f'<text x="{x1 + 8}" y="{top - 14}" font-size="11" fill="var(--text-3)">'
        "study's rule</text>"
    )
    for t in (-0.15, -0.10, -0.05, 0, 0.05, 0.10):
        tick = f"{t * 100:+.0f}" if t else "0"
        out.append(
            f'<text x="{x(t):.1f}" y="{bottom + 15}" text-anchor="middle" font-size="11">'
            f"{tick}</text>"
        )
    y = top
    group = None
    for dose, label, mid, lo, hi, base in rows:
        if dose != group:
            group = dose
            what = "Across the voice, " if dose != "55 known authors" else ""
            out.append(f'<text x="8" y="{y + 15}" font-weight="700">{what}{dose}</text>')
            y += rh
        cy = y + rh / 2
        out.append(
            f'<text x="{lab_w - 4}" y="{cy + 4:.1f}" text-anchor="end">{label}</text>'
            f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{cy:.1f}" y2="{cy:.1f}" '
            'stroke="var(--s1)" stroke-width="2" opacity="0.5"/>'
            f'<circle cx="{x(mid):.1f}" cy="{cy:.1f}" r="5" fill="var(--s1)">'
            f"<title>{label}: {mid * 100:+.1f} points ({lo * 100:+.1f} to {hi * 100:+.1f})"
            "</title></circle>"
            f'<text x="{x1 + 8}" y="{cy + 4:.1f}" font-size="11" fill="var(--text-3)">{base}'
            "</text>"
        )
        y += rh
    out.append(
        f'<text x="{x1}" y="{h - 2}" text-anchor="end" font-size="11" fill="var(--text-3)">'
        "change in share of passages sent to the right writer, in points</text></svg>"
    )
    return (
        '<figure class="fig"><h4>Subtracting the scripture voice changes nothing</h4>'
        '<p class="sub">How much more often the right writer is found when a model of '
        "scripture voice is subtracted, compared with the study's rule. Lines are 95% "
        "ranges.</p>" + "".join(out) + "<figcaption>Across the voice: a writer's scripture "
        "passages scored by models of six writers' ordinary writing. The 55 known authors are "
        "the first study's benchmark. From data/lab/two_voices/result_voice_reference.json and "
        "result_voice_reference_converged.json.</figcaption></figure>"
    )
