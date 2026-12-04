"""BOM-132: words outside the King James Old Testament, per 10,000, the book against the others."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/translation/hebrew_vocabulary/result3.json")
BIBLE, TRANS, BOOK, JS, OTHER = (
    "var(--neutral)",
    "var(--s2)",
    "var(--s3)",
    "var(--s1)",
    "var(--text-3)",
)


def _rows(r: dict) -> list[tuple[str, dict, str]]:
    """(label, {median, min, max}, colour), in the order shown."""
    blocks: dict[str, list[float]] = {}
    for b in r["known_answer"]["block_rates"]:
        blocks.setdefault(b["section"], []).append(b["per_10k"])

    def kj(section: str) -> dict:
        v = blocks[section]
        med = r["known_answer"]["king_james"]["medians"][section]
        return {"median": med, "min": min(v), "max": max(v)}

    c = r["controls"]
    tr, im, dec = c["translations"], c["imitations"], c["decoys"]
    imitations = [v for v in im.values() if v["blocks"]]
    lowest = min(imitations, key=lambda v: v["median"])
    sermons = r["sermons"]["block_medians_by_work"]
    bom = r["book_of_mormon"]
    return [
        ("King James Old Testament", kj("OT"), BIBLE),
        ("King James New Testament", kj("NT"), BIBLE),
        ("3 Nephi, outside quotations", bom["3_nephi_outside_quotation"], BOOK),
        ("Jasher (1840, from Hebrew)", tr["jasher_1840"], TRANS),
        ("Book of Mormon, before Christ", bom["pre_christian_outside_quotation"], BOOK),
        ("Book of Moses, manuscript 1", c["book_of_moses"]["ot_revision_1"], JS),
        ("Book of Moses, manuscript 2", c["book_of_moses"]["ot_revision_2"], JS),
        ("Thomson's OT (1808, from Greek)", tr["thomson_1808_ot"], TRANS),
        ("Josephus, Antiquities I-XI", tr["josephus_antiquities_old_testament_times"], TRANS),
        ("Closest imitation (Eri, 1822)", lowest, OTHER),
        ("Revelation Book 1 (1828-31)", c["revelations"]["js_revelation_book_1"], JS),
        ("The Late War (1816)", dec["late_war_1816"], OTHER),
        ("300 sermons, 1800-1829", {"median": sermons["p50"], "min": sermons["p5"],
                                    "max": sermons["p95"]}, OTHER),
        ("View of the Hebrews (1825)", dec["view_of_the_hebrews_1825"], OTHER),
    ]  # fmt: skip


def figure() -> str:
    r = json.loads(RESULT.read_text())
    rows = _rows(r)
    x0, x1, top, rh = 222, 620, 10, 22
    lo, hi = 0, math.log10(3000)

    def x(v: float) -> float:
        return x0 + (x1 - x0) * (math.log10(max(v, 1)) - lo) / (hi - lo)

    bottom = top + rh * len(rows)
    out = []
    for t in (1, 10, 100, 1000):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{x(t):.1f}" y="{bottom + 15}" text-anchor="middle" fill="var(--text-3)">'
            f"{t:,}</text>"
        )
    out.append(
        f'<text x="{(x0 + x1) / 2:.1f}" y="{bottom + 30}" text-anchor="middle" '
        'fill="var(--text-3)">words outside the King James Old Testament, per 10,000 (log '
        "scale)</text>"
    )
    for k, (label, v, colour) in enumerate(rows):
        y = top + k * rh + 10
        bold = ' font-weight="700" fill="var(--text)"' if colour == BOOK else ""
        out.append(f'<text x="{x0 - 10}" y="{y + 4}" text-anchor="end"{bold}>{label}</text>')
        out.append(
            f'<line x1="{x(v["min"]):.1f}" x2="{x(v["max"]):.1f}" y1="{y}" y2="{y}" '
            f'stroke="{colour}" stroke-width="2" opacity="0.45"/>'
            f'<circle cx="{x(v["median"]):.1f}" cy="{y}" r="5" fill="{colour}">'
            f"<title>{label}: median {v['median']:g} (range {v['min']:g} to {v['max']:g})"
            "</title></circle>"
        )
    out.append("</svg>")
    svg = (
        f'<svg viewBox="0 0 640 {bottom + 38}" width="100%" role="img" aria-label="Words '
        "outside the King James Old Testament per 10,000 words, median and range over 5,000-word "
        'blocks, for the Book of Mormon and comparison texts">' + "".join(out)
    )
    p_jasher = r["verdict"]["bars"]["jasher"]["mann_whitney_one_sided_p"]
    return (
        '<figure class="fig"><h4>How far from the Old Testament\'s English?</h4>'
        '<p class="sub">Dot: median over 5,000-word blocks. Line: lowest to highest block (for '
        "the sermons, the middle 90 percent of the 300 books).</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s2)"></i>real translations</span>'
        '<span><i style="background:var(--s1)"></i>Joseph Smith\'s other texts</span>'
        '<span><i style="background:var(--neutral)"></i>King James Bible</span>'
        '<span><i style="background:var(--text-3)"></i>imitations and other 1800s writing'
        "</span></div>"
        + svg
        + f"<figcaption>Book of Mormon against Jasher: p = {p_jasher:.2f}, no real "
        "difference. The King James Old Testament is measured block by block against the rest of "
        "itself. Names and the long quotations of Isaiah and the "
        "Sermon on the Mount are left out. Source: "
        "data/lab/translation/hebrew_vocabulary/result3.json.</figcaption></figure>"
    )
