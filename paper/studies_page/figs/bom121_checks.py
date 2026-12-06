"""BOM-121: letter-novel speaker lift and four-instrument comparison against one playwright."""

from __future__ import annotations

import html
import json
from pathlib import Path

BASE = Path("data/lab/reruns/voice_diversity")
NOVEL_LABELS = {
    "humphry_clinker": "Humphry Clinker (Smollett)",
    "coquette": "The Coquette (Foster)",
    "emily_montague": "Emily Montague (Brooke)",
    "clarissa": "Clarissa (Richardson)",
    "barford_abbey": "Barford Abbey (Gunning)",
}


def figure() -> str:
    res = json.loads((BASE / "result.json").read_text())
    let = json.loads((BASE / "letters.json").read_text())["by_k"]["5"]
    enc = json.loads((BASE / "encoders.json").read_text())["encoders"]
    am = json.loads((BASE / "author_models.json").read_text())["by_k"]["3"]

    # Left panel: percentage lift of named speakers over random stretches (5 voices, common words)
    left_rows = [
        (
            NOVEL_LABELS[k],
            (v["ratio"] - 1.0) * 100.0,
            False,
            f"{NOVEL_LABELS[k]}: writers {v['spread']['median']:.2f} vs. random stretches "
            f"{v['random_stretches']['median']:.2f} (+{(v['ratio'] - 1.0) * 100:.1f}%)",
        )
        for k, v in let["per_novel"].items()
    ]
    bom_let = let["book"]
    left_rows.append(
        (
            "Book of Mormon (5 speakers)",
            (bom_let["ratio"] - 1.0) * 100.0,
            True,
            f"Book of Mormon (5 speakers): {bom_let['spread']['median']:.2f} vs. random stretches "
            f"{bom_let['random_stretches']['median']:.2f} "
            f"(+{(bom_let['ratio'] - 1.0) * 100:.1f}%)",
        )
    )
    left_rows.sort(key=lambda r: -r[1])

    # Right panel: share of one playwright's leads below the Book of Mormon across 4 instruments
    delta_s = res["main"]["verdict"]["delta"]["share_of_single_author_sets_below_book"]
    b30_s = enc["bom30"]["book"]["share_of_single_author_sets_below_book"]
    v2_s = enc["v2"]["book"]["share_of_single_author_sets_below_book"]
    am_s = am["book"]["share_of_single_author_sets_below_book"]

    right_rows = [
        ("Common words (5)", delta_s["same_author"], delta_s["within_play"], True),
        ("Style encoder 1 (5)", b30_s["same_author"], b30_s["within_play"], False),
        ("Style encoder 2 (5)", v2_s["same_author"], v2_s["within_play"], False),
        ("Author models (3)", am_s["same_author"], am_s["within_play"], False),
    ]

    lx0, lx1 = 166, 304
    rx0, rx1 = 466, 608
    top, rh = 32, 26
    n_rows = len(left_rows)
    bottom = top + n_rows * rh
    h = bottom + 30

    def lx(v: float) -> float:
        return lx0 + (lx1 - lx0) * (v / 12.0)

    def rx(v: float) -> float:
        return rx0 + (rx1 - rx0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Left: speaker lift over '
        "random stretches in five single-author letter novels versus the Book of Mormon. Right: "
        "share of one playwright's lead sets below the Book of Mormon across four instruments\">",
        f'<text x="{lx0}" y="16" font-weight="700" font-size="11">Speaker lift over random '
        "stretches</text>",
        f'<text x="{rx0}" y="16" font-weight="700" font-size="11">One playwright\'s leads '
        "below BOM</text>",
    ]

    for tick in (0, 5, 10):
        tx = lx(tick)
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{top - 4}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{tx:.1f}" y="{bottom + 15}" text-anchor="middle" font-size="10.5" '
            f'fill="var(--text-3)">+{tick}%</text>'
        )

    for tick in (0.0, 0.5, 1.0):
        tx = rx(tick)
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{top - 4}" y2="{top + len(right_rows) * 34}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{tx:.1f}" y="{top + len(right_rows) * 34 + 15}" text-anchor="middle" '
            f'font-size="10.5" fill="var(--text-3)">{tick:.0%}</text>'
        )

    for idx, (label, pct, is_bom, tip_txt) in enumerate(left_rows):
        y = top + idx * rh
        col = "var(--s3)" if is_bom else "var(--s1)"
        weight = ' font-weight="700"' if is_bom else ""
        tip = html.escape(tip_txt, quote=True)
        w = max(lx(pct) - lx0, 2.0)
        out.append(
            f'<text x="{lx0 - 8}" y="{y + 15}" text-anchor="end" font-size="10.5"{weight}>'
            f"{html.escape(label)}</text>"
            f'<rect class="sq" x="{lx0}" y="{y + 5}" width="{w:.1f}" height="13" fill="{col}" '
            f'tabindex="0" data-tip="{tip}" aria-label="{tip}"><title>{tip}</title></rect>'
            f'<text x="{lx0 + w + 4:.1f}" y="{y + 15}" font-size="10" fill="var(--text-2)">'
            f"+{pct:.0f}%</text>"
        )

    for idx, (label, leads, chars, is_beyond) in enumerate(right_rows):
        y = top + idx * 34
        col = "var(--s3)" if is_beyond else "var(--s2)"
        verdict = "beyond one author" if is_beyond else "within one author's range"
        tip = html.escape(
            f"{label}: beats {leads:.0%} of one playwright's leads across plays and "
            f"{chars:.0%} of one play's characters ({verdict})",
            quote=True,
        )
        w = max(rx(leads) - rx0, 2.0)
        out.append(
            f'<text x="{rx0 - 8}" y="{y + 18}" text-anchor="end" font-size="10.5">'
            f"{html.escape(label)}</text>"
            f'<rect class="sq" x="{rx0}" y="{y + 7}" width="{w:.1f}" height="14" fill="{col}" '
            f'tabindex="0" data-tip="{tip}" aria-label="{tip}"><title>{tip}</title></rect>'
            f'<text x="{rx0 + w + 4:.1f}" y="{y + 18}" font-size="10" fill="var(--text-2)">'
            f"{leads:.0%}</text>"
        )

    out.append(
        f'<text x="{rx0}" y="{bottom + 15}" font-size="10" fill="var(--text-3)">'
        'Only common words say "beyond".</text></svg>'
    )
    return (
        '<figure class="fig"><h4>Two reality checks: letter novels and other style '
        "instruments</h4>"
        '<p class="sub">Left: how much knowing the speaker adds over random stretches in five '
        "single-author letter novels vs. the Book of Mormon. Right: share of one playwright's "
        "leads below the Book of Mormon on four instruments.</p>"
        '<div class="legend">'
        '<span><i style="background:var(--s1)"></i>Single-author letter novels</span>'
        '<span><i style="background:var(--s3)"></i>Book of Mormon / "beyond"</span>'
        '<span><i style="background:var(--s2)"></i>Within one author\'s range</span>'
        "</div>"
        + "".join(out)
        + "<figcaption>Hover any bar for exact values. Left: 5 voices on common words. Right: "
        "style encoders (5 voices) and author language models (3 voices) place the book's speakers "
        "inside a single playwright's range. Sources: data/lab/reruns/voice_diversity/result.json, "
        "letters.json, encoders.json, author_models.json.</figcaption></figure>"
    )
