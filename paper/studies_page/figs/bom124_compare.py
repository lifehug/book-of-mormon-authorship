"""BOM-124: New Testament-only phrases per 10,000 words, the book against its comparisons."""

from __future__ import annotations

import json
import statistics
from pathlib import Path

RESULT = Path("data/lab/reruns/new_testament_wording/result.json")
BOM, JS, OTHER = "var(--s3)", "var(--s2)", "var(--s1)"


def _rows(res: dict) -> list[tuple]:
    """(label, value, colour, spread or None) in rising order."""
    r = res["results"][str(res["primary_threshold"])]
    b, h = r["baselines"], r["bom_headline"]
    style = statistics.median(
        b["bible_style"][k]["nt_per_10k"] for k in r["bible_style_counted_in_median"]
    )
    sp, nr = r["placement"]["sermons"], r["placement"]["non_religious"]
    jos = b["translators"]["josephus_antiquities_old_testament_times"]["nt_per_10k"]
    moses = b["moses"]["ot_revision_1"]["nt_per_10k_outside_old_testament_5grams"]
    revs = b["revelations"]["js_revelation_book_1"]["nt_per_10k"]
    after = h["after_outside_quotation"]["nt_per_10k"]
    rows = [
        ("Non-religious books, 1800-1830", nr["p50"], OTHER, nr),
        ("Bible-style books (median of 13)", style, OTHER, None),
        ("Sale's Koran (1734)", b["translators"]["koran_sale"]["nt_per_10k"], OTHER, None),
        ("Sermons, 1800-1830", sp["p50"], OTHER, sp),
        ("Josephus, Old Testament times", jos, OTHER, None),
        ("Book of Mormon before Christ", r["placement"]["pre_christian_nt_per_10k"], BOM, None),
        ("Book of Moses (added to Genesis)", moses, JS, None),
        ("Book of Mormon, 4 Nephi to Moroni", after, BOM, None),
        ("Joseph Smith's revelations", revs, JS, None),
        ("Book of Mormon, 3 Nephi", h["visit_outside_quotation"]["nt_per_10k"], BOM, None),
    ]  # fmt: skip
    return rows


def _svg(res: dict) -> str:
    rows = _rows(res)
    x0, w, top, rh, mx = 236, 340, 8, 24, 300
    h = top + rh * len(rows) + 40

    def x(v: float) -> float:
        return x0 + w * v / mx

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="New Testament-only '
        'phrases per 10,000 words in the Book of Mormon and in the texts compared with it">'
    ]
    bottom = top + rh * len(rows)
    for t in range(0, mx + 1, 50):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" '
            f'stroke="var(--surface-2)"/><text x="{x(t):.1f}" y="{bottom + 16}" '
            f'text-anchor="middle" font-size="11">{t}</text>'
        )
    for k, (label, v, col, spread) in enumerate(rows):
        y = top + k * rh + rh / 2
        bold = ' font-weight="700"' if col == BOM else ""
        out.append(f'<text x="{x0 - 8}" y="{y + 4:.1f}" text-anchor="end"{bold}>{label}</text>')
        if spread:
            out.append(
                f'<line x1="{x(spread["p5"]):.1f}" x2="{x(spread["p95"]):.1f}" y1="{y:.1f}" '
                f'y2="{y:.1f}" stroke="var(--neutral)" stroke-width="2"/>'
                f'<rect x="{x(spread["p25"]):.1f}" y="{y - 4:.1f}" '
                f'width="{x(spread["p75"]) - x(spread["p25"]):.1f}" height="8" '
                'fill="var(--neutral)"/>'
            )
        out.append(
            f'<circle cx="{x(v):.1f}" cy="{y:.1f}" r="5" fill="{col}"/>'
            f'<text x="{x(v) + 9:.1f}" y="{y + 4:.1f}" font-size="11" '
            f'fill="var(--text-2)">{v:.0f}</text>'
        )
    out.append(
        f'<text x="{x0 + w}" y="{bottom + 30}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">phrases per 10,000 words</text></svg>'
    )
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    pl = res["results"][str(res["primary_threshold"])]["placement"]
    return (
        '<figure class="fig"><h4>New Testament wording, measured against other books</h4>'
        '<p class="sub">Four- and five-word phrases found in the King James New Testament and '
        "not in its Old Testament or Apocrypha, per 10,000 words. Long Bible quotations are "
        "set aside.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s2)"></i>Joseph Smith\'s other texts</span>'
        '<span><i style="background:var(--s1)"></i>other books</span>'
        '<span><i style="background:var(--neutral)"></i>spread: middle half, and 5th to 95th '
        "percentile</span></div>"
        + _svg(res)
        + f"<figcaption>Sermons: {pl['sermons']['n']} sampled; non-religious books: "
        f"{pl['non_religious']['n']}. The Book of Mormon before Christ sits at the "
        f"{pl['percentile_among_sermons']:.0f}th percentile of the sermons. Book of Moses: the "
        "words of Joseph Smith's revision of Genesis that are not in Genesis. Revelations: "
        "Revelation Book 1. From data/lab/reruns/new_testament_wording/result.json.</figcaption>"
        "</figure>"
    )
