"""BOM-123: how often "secret combination" meant Freemasonry, by period; the book's own uses."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/secret_combinations/result_judged.json")
PERIODS = ["1780-1799", "1800-1819", "1820-1825", "1826", "1827", "1828", "1829", "1830"]
LABELS = ["1780-99", "1800-19", "1820-25", "1826", "1827", "1828", "1829", "1830"]
SERIES = [("pooled", "books and newspapers", "var(--s2)"), ("books", "books", "var(--s1)"),
          ("newspapers", "newspapers", "var(--s3)")]  # fmt: skip
KINDS = [("crime", "crime, robber bands", "var(--s1)"), ("other_society", "another society",
         "var(--s2)"), ("political", "political", "var(--neutral)"),
         ("freemasonry", "Freemasonry", "var(--s3)")]  # fmt: skip


def _share_svg(res: dict) -> str:
    bp = res["by_period"]
    x0, x1, top, base = 60, 600, 20, 210
    step = (x1 - x0) / (len(PERIODS) - 1)

    def y(v: float) -> float:
        return base - (base - top) * v

    out = [
        '<svg viewBox="0 0 640 250" width="100%" role="img" aria-label="Share of uses of '
        'secret combination that refer to Freemasonry, by period, in books and newspapers">'
    ]
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<line x1="{x0}" x2="{x1}" y1="{y(v):.1f}" y2="{y(v):.1f}" '
            f'stroke="var(--surface-2)"/><text x="{x0 - 8}" y="{y(v) + 4:.1f}" '
            f'text-anchor="end" font-size="11">{v:.0%}</text>'
        )
    out.append(
        f'<line x1="{x0}" x2="{x1}" y1="{y(0.9):.1f}" y2="{y(0.9):.1f}" stroke="var(--text)" '
        f'stroke-dasharray="4 3"/><text x="{x0 + 4}" y="{y(0.9) - 5:.1f}" font-size="11">'
        "Vogel's claim: 9 in 10 or more</text>"
    )
    mx = x0 + step * PERIODS.index("1826") - step / 2
    out.append(
        f'<line x1="{mx:.1f}" x2="{mx:.1f}" y1="{top}" y2="{base}" stroke="var(--neutral)"/>'
        f'<text x="{mx - 4:.1f}" y="{y(0.62):.1f}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">Morgan vanishes,</text>'
        f'<text x="{mx - 4:.1f}" y="{y(0.62) + 13:.1f}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">September 1826</text>'
    )
    for key, name, col in SERIES:
        pts = []
        for k, p in enumerate(PERIODS):
            v = bp[key][p]
            if v["judged"]:
                pts.append((x0 + k * step, y(v["share_freemasonry"]), v, p))
        out.append(
            '<polyline fill="none" stroke-width="2" stroke="'
            + col
            + '" points="'
            + " ".join(f"{a:.1f},{b:.1f}" for a, b, _, _ in pts)
            + '"/>'
        )
        for a, b, v, p in pts:
            out.append(
                f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4" fill="{col}"><title>{name}, {p}: '
                f"{v['labels']['freemasonry']} of {v['judged']} Masonic</title></circle>"
            )
    for k, lab in enumerate(LABELS):
        out.append(
            f'<text x="{x0 + k * step:.1f}" y="{base + 18}" text-anchor="middle" '
            f'font-size="11">{lab}</text>'
        )
    out.append("</svg>")
    return "".join(out)


def _uses_svg(res: dict) -> str:
    rows = [("Book of Mormon", res["book_of_mormon"]),
            ("Joseph Smith's other texts", res["controls"]["control_js"])]  # fmt: skip
    x0, bw = 200, 380
    out = [
        '<svg viewBox="0 0 640 66" width="100%" role="img" aria-label="What the uses of secret '
        "combination in the Book of Mormon and Joseph Smith's other texts refer to\">"
    ]
    for k, (name, r) in enumerate(rows):
        y = 6 + k * 28
        n = r["judged"]
        out.append(f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end">{name} ({n})</text>')
        cx = x0
        for key, lab, col in KINDS:
            c = r["labels"][key]
            if not c:
                continue
            w = bw * c / n
            out.append(
                f'<rect x="{cx:.1f}" y="{y + 2}" width="{w:.1f}" height="15" fill="{col}">'
                f"<title>{lab}: {c}</title></rect>"
            )
            cx += w
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    v = res["verdict"]
    legend = "".join(f'<span><i style="background:{c}"></i>{n}</span>' for _, n, c in SERIES)
    kinds = "".join(f'<span><i style="background:{c}"></i>{n}</span>' for _, n, c in KINDS)
    bom = res["book_of_mormon"]["labels"]
    counts = ", ".join(f"{bom[k]} {n}" for k, n, _ in KINDS if bom[k])
    return (
        '<figure class="fig"><h4>How often "secret combination" meant the Masons</h4>'
        '<p class="sub">Top: the share of sampled uses that refer to Freemasonry, by period. '
        "Bottom: what the uses in the Book of Mormon and Joseph Smith's other texts refer "
        "to.</p>"
        f'<div class="legend">{legend}</div>'
        + _share_svg(res)
        + f'<div class="legend">{kinds}</div>'
        + _uses_svg(res)
        + f"<figcaption>Book of Mormon: {counts}; none Freemasonry. 1827 to 1830, "
        f"books and newspapers together: {v['judged_1827_1830']} "
        f"uses read, {v['weighted_share_1827_1830']:.0%} Masonic. The newspapers after 1826 "
        "are few, and most come from one anti-Masonic weekly. Labels are simulated judging by "
        "an AI model, which read 150 words each side of each use. Hover a dot for its count. "
        "From data/lab/reruns/secret_combinations/result_judged.json.</figcaption></figure>"
    )
