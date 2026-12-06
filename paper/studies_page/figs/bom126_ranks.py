"""BOM-126: where each claimed source ranks among the library's volumes, on both measures."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/reruns/claimed_sources/result.json")

# (key in the result file, label, role)
ROWS = [
    ("warren_history", "Warren, History of the Revolution", "claimed"),
    ("ramsay_american_revolution", "Ramsay, History of the Am. Revolution", "claimed"),
    ("ramsay_south_carolina_revolution", "Ramsay, Revolution of S. Carolina", "claimed"),
    ("ramsay_life_of_washington", "Ramsay, Life of Washington", "claimed"),
    ("ramsay_other_histories", "Ramsay, other histories", "claimed"),
    ("bunyan_pilgrims_progress", "Bunyan, The Pilgrim's Progress", "claimed"),
    ("foxe_martyrs", "Foxe, Book of Martyrs", "compare"),
    ("milton_paradise_lost", "Milton, Paradise Lost", "compare"),
    ("westminster_confession", "Westminster Confession", "compare"),
    ("apocrypha", "The Apocrypha", "compare"),
    ("the_late_war", "The Late War (for scale)", "scale"),
    ("first_book_of_napoleon", "First Book of Napoleon (for scale)", "scale"),
]
COLOUR = {"claimed": "var(--s3)", "compare": "var(--s1)", "scale": "var(--neutral)"}


def _ranks(src: dict) -> tuple[int | None, int | None]:
    """Best rank of any copy: rare phrases (None if none shared), meaning (None if unranked)."""
    rb = src["rare_best"]
    rare = None if rb is None or rb["tied_at_zero"] else rb["rank"]
    m = [c["meaning"]["rank"] for c in src["copies"] if c["meaning"].get("rank")]
    return rare, (min(m) if m else None)


def _panel(x0: float, w: float, top: int, rh: int, n: int, total: int, title: str) -> tuple:
    def x(r: float) -> float:
        return x0 + w * math.log10(r) / math.log10(total)

    bottom = top + rh * n
    out = [
        f'<rect x="{x0}" y="{top}" width="{x(total / 100) - x0:.1f}" height="{bottom - top}" '
        'fill="var(--surface-2)"/>',
        f'<text x="{x0 + 3}" y="{top - 8}" font-size="11" fill="var(--text-3)">top 1%</text>',
        f'<text x="{x0 + w / 2:.1f}" y="14" text-anchor="middle" font-weight="700">{title}</text>',
        f'<line x1="{x0}" x2="{x0 + w}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>',
    ]
    for t in (1, 10, 100, 1000, 10000, 100000):
        if t <= total:
            tx = x(t)
            lab = f"{t // 1000}k" if t >= 1000 else str(t)
            out.append(
                f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{bottom}" y2="{bottom + 4}" '
                f'stroke="var(--text)"/><text x="{tx:.1f}" y="{bottom + 16}" '
                f'text-anchor="middle" font-size="11">{lab}</text>'
            )
    out.append(
        f'<text x="{x0 + w:.1f}" y="{bottom + 30}" text-anchor="end" font-size="11" '
        f'fill="var(--text-3)">rank, of {total:,} (1 = nearest)</text>'
    )
    return out, x


def _svg(res: dict) -> str:
    rare_total = res["populations"]["rare_phrases"]
    mean_total = res["populations"]["meaning_ranked_volumes"]
    lab_w, gap, top, rh = 228, 26, 40, 22
    pw = (640 - lab_w - gap - 10) / 2
    n = len(ROWS)
    h = top + rh * n + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Rank of each claimed '
        "source among the library's volumes, on shared rare phrases and on closeness in "
        'meaning">'
    ]
    p1, x1 = _panel(lab_w, pw, top, rh, n, rare_total, "Shared rare phrases")
    p2, x2 = _panel(lab_w + pw + gap, pw, top, rh, n, mean_total, "Closeness in meaning")
    out += p1 + p2
    for k, (key, label, role) in enumerate(ROWS):
        y = top + k * rh + rh / 2
        rare, mean = _ranks(res["sources"][key])
        col = COLOUR[role]
        out.append(f'<text x="{lab_w - 8}" y="{y + 4:.1f}" text-anchor="end">{label}</text>')
        for r, xf, x0 in ((rare, x1, lab_w), (mean, x2, lab_w + pw + gap)):
            if r is None:
                out.append(
                    f'<text x="{x0 + pw - 2:.1f}" y="{y + 4:.1f}" text-anchor="end" '
                    'font-size="11" fill="var(--text-3)">none</text>'
                )
            else:
                tip = f"{label}: rank {r:,}"
                out.append(
                    f'<circle class="sq" cx="{xf(r):.1f}" cy="{y:.1f}" r="5" fill="{col}" '
                    f'tabindex="0" data-tip="{tip}" aria-label="{tip}">'
                    f"<title>{tip}</title></circle>"
                )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    return (
        '<figure class="fig"><h4>Where the claimed sources rank in the library</h4>'
        '<p class="sub">Each book\'s best-placed copy, among every volume scored. Further left '
        "is nearer to the Book of Mormon.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>claimed as a source</span>'
        '<span><i style="background:var(--s1)"></i>other widely read books</span>'
        '<span><i style="background:var(--neutral)"></i>known borrowing claims, for scale</span>'
        "</div>" + _svg(res) + '<figcaption>"None": shares no rare phrase with the book, or has '
        "no passage among the nearest to any passage of it. Ranks on a log scale. From "
        "the claimed-sources result file (data/lab/reruns/claimed_sources/result.json)."
        "</figcaption>"
        "</figure>"
    )
