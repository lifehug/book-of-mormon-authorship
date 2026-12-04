"""BOM-129: does print move toward the book's new senses after 1780? Three sources, two phrases."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/new_senses/result.json")
SOURCES = [
    ("book_of_mormon", "Book of Mormon"),
    ("late_war_1816", "The Late War (1816), decoy"),
    ("sermons_1650s", "20 sermons of the 1650s, decoy"),
]
LO, HI = -10.0, 20.0


def _forest(res: dict) -> tuple[list[str], int]:
    x0, x1, top, rh = 230, 610, 44, 30

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (v - LO) / (HI - LO)

    bottom = top + rh * len(SOURCES)
    out = [
        f'<rect x="{x(15):.1f}" y="{top}" width="{x1 - x(15):.1f}" height="{bottom - top}" '
        'fill="var(--surface-2)"/>',
        f'<text x="{x(15) + 4:.1f}" y="{top - 6}" font-size="11" fill="var(--text-3)">'
        "1820s sense</text>",
        f'<text x="{x(-5) + 2:.1f}" y="{top - 6}" font-size="11" fill="var(--text-3)">'
        "older sense</text>",
        f'<line x1="{x(5):.1f}" x2="{x(5):.1f}" y1="{top}" y2="{bottom}" stroke="var(--neutral)" '
        'stroke-dasharray="3 3"/>',
        f'<line x1="{x(0):.1f}" x2="{x(0):.1f}" y1="{top}" y2="{bottom}" stroke="var(--text)"/>',
        f'<text x="{x0}" y="16" font-weight="700">Shift in the book\'s new senses, '
        "after 1780 minus before</text>",
        f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>',
    ]
    for t in (-10, -5, 0, 5, 10, 15, 20):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t:+d}</text>'.replace(">+0<", ">0<")
        )
    out.append(
        f'<text x="{x1}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">percentage points</text>'
    )
    for k, (key, label) in enumerate(SOURCES):
        v = res["verdicts"][key]
        y = top + k * rh + rh / 2
        lo, hi = (100 * c for c in v["ci95"])
        m = 100 * v["mean_difference"]
        col = "var(--s2)" if key == "book_of_mormon" else "var(--neutral)"
        out.append(
            f'<text x="{x0 - 8}" y="{y + 5:.1f}" text-anchor="end">{label}</text>'
            f'<line x1="{x(lo):.1f}" x2="{x(hi):.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{col}" '
            'stroke-width="3"/>'
            f'<circle cx="{x(m):.1f}" cy="{y:.1f}" r="6" fill="{col}"><title>{label}: '
            f"{m:+.1f} points ({lo:+.1f} to {hi:+.1f}), {v['phrases']} phrases</title></circle>"
        )
    return out, bottom + 56


def _named(res: dict, top: int) -> tuple[list[str], int]:
    x0, x1, rh = 230, 610, 24
    named = {p["phrase"]: p for p in res["named"]}
    rows = [
        ("few stripes", '"a few stripes"'),
        ("eat drink and be merry", '"eat, drink, and be merry"'),
    ]
    out = [
        f'<text x="{x0}" y="{top + 10}" font-weight="700">The two phrases the reader named: '
        "uses in the book's sense</text>"
    ]
    y = top + 24
    for key, label in rows:
        p = named[key]
        out.append(f'<text x="{x0 - 8}" y="{y + rh + 2}" text-anchor="end">{label}</text>')
        for k, (era, col, name) in enumerate(
            (("early", "var(--s1)", "1640-1779"), ("late", "var(--s3)", "1780-1829"))
        ):
            e = p["by_era"][era]
            yes = e.get("YES", 0)
            share = yes / e["answered"]
            by = y + k * (rh - 6)
            w = (x1 - x0) * share
            out.append(
                f'<rect x="{x0}" y="{by + 4}" width="{max(w, 2):.1f}" height="14" fill="{col}">'
                f"<title>{label}, {name}: {yes} of {e['answered']}</title></rect>"
                f'<text x="{x0 + max(w, 2) + 6:.1f}" y="{by + 16}" font-size="11">'
                f"{yes} of {e['answered']} ({name})</text>"
            )
        y += 2 * (rh - 6) + 14
    return out, y + 6


def _svg(res: dict) -> str:
    a, y = _forest(res)
    b, h = _named(res, y)
    return (
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="For the Book of Mormon '
        "and two decoys, the change in how often print uses each new sense after 1780 compared "
        "with before, with its 95 percent range; and the two phrases the reader named, by era"
        '">' + "".join(a + b) + "</svg>"
    )


def figure() -> str:
    res = json.loads(RESULT.read_text())
    return (
        '<figure class="fig"><h4>Did print move toward the book\'s new senses?</h4>'
        '<p class="sub">Top: the average change, with its 95% range. A sense taken from the '
        "1820s debate should sit in the shaded area. Bottom: library uses, 20 an era, read for "
        "the book's sense.</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>1640-1779</span>'
        '<span><i style="background:var(--s3)"></i>1780-1829</span></div>'
        + _svg(res)
        + "<figcaption>Every reading by an AI model (simulated judging), which passed a "
        'known-answer check first. "Eat, drink, and be merry" was judged to keep Luke\'s sense, '
        "so it is not in the average above. From data/lab/reruns/new_senses/result.json."
        "</figcaption></figure>"
    )
