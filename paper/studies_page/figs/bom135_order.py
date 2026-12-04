"""BOM-135: can the method see order (the check), and does Chapin's order match (the result)."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/reruns/sermon_outline/result.json")
LO, HI = 0.0005, 1.0
TICKS = [(0.001, "1 in 1,000"), (0.01, "1 in 100"), (0.1, "1 in 10"), (1.0, "always")]


def _rows(res: dict) -> list[tuple]:
    """(section, label, [(p, colour, hover)], note)."""
    v = res["variants"]
    rows = []
    names = [
        ("blocks", "2,000-word blocks"),
        ("whole", "whole text"),
        ("anchored", "whole text, page markers"),
    ]
    for key, label in names:
        c = v[key]["check"]
        rows.append(
            (
                "check",
                label,
                [
                    (c["same"]["order_p"], "var(--s1)", "reworded copy"),
                    (c["scrambled"]["order_p"], "var(--s3)", "scrambled copy"),
                ],
                "passed" if c["passed"] else "failed",
            )
        )
    t = v[res["deciding_variant"]]["targets"]["target"]
    best = t["baseline_top"][0]
    for label, d in (
        ("Chapin's sermon", t["named"]["chapin"]),
        ("Scripture Inquiry", t["named"]["scripture_inquiry"]),
        ("best of the other 60", best),
    ):
        rows.append(
            (
                "result",
                label,
                [(d["order_p"], "var(--s2)", label)],
                f"{d['matched']} of 12",
            )
        )
    return rows


def _svg(res: dict) -> str:
    x0, x1, rh = 200, 540, 26
    rows = _rows(res)

    def x(p: float) -> float:
        return x0 + (x1 - x0) * (math.log10(max(p, LO)) - math.log10(LO)) / (
            math.log10(HI) - math.log10(LO)
        )

    y = 22
    out_rows = []
    heads = {"check": "The check: a sermon reworded", "result": "2 Nephi 28 against"}
    seen = set()
    for sec, label, pts, note in rows:
        if sec not in seen:
            seen.add(sec)
            y += 10 if sec == "result" else 0
            out_rows.append(
                f'<text x="{x0 - 8}" y="{y + 4}" text-anchor="end" font-weight="700">'
                f"{heads[sec]}</text>"
            )
            if sec == "result":
                out_rows.append(
                    f'<text x="{x1 + 50}" y="{y + 4}" text-anchor="middle" font-size="11" '
                    'fill="var(--text-3)">points lined up</text>'
                )
            y += rh
        cy = y - rh / 2 + 6
        out_rows.append(f'<text x="{x0 - 8}" y="{cy + 5:.1f}" text-anchor="end">{label}</text>')
        out_rows.append(
            f'<line x1="{x0}" x2="{x1}" y1="{cy:.1f}" y2="{cy:.1f}" stroke="var(--line)"/>'
        )
        for p, col, hover in pts:
            out_rows.append(
                f'<circle cx="{x(p):.1f}" cy="{cy:.1f}" r="6" fill="{col}">'
                f"<title>{label}, {hover}: chance {p:.3g}</title></circle>"
            )
        weight = ' font-weight="700"' if note == "failed" else ""
        out_rows.append(
            f'<text x="{x1 + 50}" y="{cy + 5:.1f}" text-anchor="middle"{weight}>{note}</text>'
        )
        y += rh
    bottom = y
    h = bottom + 40
    bar = x(0.01)
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Chance that each '
        "outline's order lines up this well by luck: the known-answer check in three versions, "
        'then 2 Nephi 28 against Chapin, Scripture Inquiry and the best comparison sermon">',
        f'<rect x="{x0}" y="22" width="{bar - x0:.1f}" height="{bottom - 22}" '
        'fill="var(--surface-2)"/>',
        f'<text x="{x0 + 3}" y="14" font-size="11" fill="var(--text-3)">order shown '
        "(1 in 100 or rarer)</text>",
        f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>',
    ]
    for p, lab in TICKS:
        tx = x(p)
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{tx:.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{lab}</text>'
        )
    out.append(
        f'<text x="{x1}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">chance of lining up this well by luck (log scale)</text>'
    )
    out += out_rows
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    n = res["variants"][res["deciding_variant"]]["baseline"]
    return (
        '<figure class="fig"><h4>Does the order of argument match?</h4>'
        '<p class="sub">Top: a test sermon reworded in the same order must match its original; '
        "the same copy scrambled must not. Bottom: 2 Nephi 28 against the sermon the reader "
        "named, in the version that passed with whole texts.</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>reworded copy, order '
        'kept</span><span><i style="background:var(--s3)"></i>same copy, scrambled</span>'
        '<span><i style="background:var(--s2)"></i>2 Nephi 28 against</span></div>'
        + _svg(res)
        + "<figcaption>The plain whole-text version failed: the scrambled copy still matched, "
        "so it could not see order and was not used. Outlines by an AI model (simulated "
        f"reading); comparison group of {n} sermons and Universalism pieces of 1780-1829. From "
        "data/lab/reruns/sermon_outline/result.json.</figcaption></figure>"
    )
