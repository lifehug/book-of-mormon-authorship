"""BOM-113: how often Roper's items count as confirmed, strictly and loosely, for the book and
for nineteenth-century books set in antiquity."""

from __future__ import annotations

import json
from pathlib import Path

JUDGED = Path("data/lab/setting/anachronisms/judged.json")

CONTROLS = [
    ("ss-manuscript-story-1885", "Spalding's manuscript"),
    ("mathews_behemoth_1839", "Mathews, Behemoth (1839)"),
    ("hale_genius_of_oblivion_1823", "Hale, Genius of Oblivion (1823)"),
    ("oconnor_chronicles_of_eri_1822", "Chronicles of Eri (1822)"),
    ("ilive_book_of_jasher_1751", "Book of Jasher (1751)"),
]
LOOSE, MESO, OWN = "var(--s1)", "var(--s3)", "var(--s2)"


def _rows(j: dict) -> list[tuple[str, float, float | None, float | None]]:
    rc = j["book_of_mormon"]["all_items"]["roper_confirmed"]
    bk = j["book_items_compared"]
    rows = [
        (f"Book of Mormon: Roper's {rc['n']} confirmed", rc["loose_share"], rc["strict_share"],
         None),
        (f"Book of Mormon: the {bk['n']} countable items", bk["loose_share"], bk["strict_share"],
         None),
    ]  # fmt: skip
    for key, lab in CONTROLS:
        c, o = j["controls"][key], j["controls_own_region"][key]
        meso = c["strict_share"] if key in j["settings"]["strict_defined_for"] else None
        rows.append((lab, c["loose_share"], meso, o["strict_share"]))
    return rows


def _svg(j: dict) -> str:
    rows = _rows(j)
    x0, bw, rh, top = 270, 340, 28, 6

    def x(v: float) -> float:
        return x0 + bw * v

    bottom = top + rh * len(rows) + 4
    h = bottom + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of items confirmed '
        "loosely and strictly, for the Book of Mormon and five nineteenth-century books set in "
        'antiquity">'
    ]
    for k, (lab, loose, meso, own) in enumerate(rows):
        y = top + k * rh + rh / 2
        if k == 2:
            out.append(
                f'<line x1="0" x2="640" y1="{y - rh / 2:.1f}" y2="{y - rh / 2:.1f}" '
                'stroke="var(--neutral)"/>'
            )
        out.append(f'<text x="{x0 - 10}" y="{y + 4:.1f}" text-anchor="end">{lab}</text>')
        vals = [v for v in (loose, meso, own) if v is not None]
        out.append(
            f'<line x1="{x(min(vals)):.1f}" x2="{x(max(vals)):.1f}" y1="{y:.1f}" y2="{y:.1f}" '
            'stroke="var(--neutral)" stroke-width="2"/>'
        )
        for v, col, name in ((own, OWN, "strict, own region"), (meso, MESO, "strict, Mesoamerica"),
                             (loose, LOOSE, "loose")):  # fmt: skip
            if v is not None:
                out.append(
                    f'<circle cx="{x(v):.1f}" cy="{y:.1f}" r="6" fill="{col}"><title>{lab}, '
                    f"{name}: {v:.0%}</title></circle>"
                )
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{bottom}" y2="{bottom}" stroke="var(--text)"/>')
    for t in (0, 0.25, 0.5, 0.75, 1):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{bottom}" y2="{bottom + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{bottom + 17}" text-anchor="middle" '
            f'font-size="11">{t:.0%}</text>'
        )
    out.append(
        f'<text x="{x0 + bw}" y="{bottom + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">share of the items coded as attested</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    j = json.loads(JUDGED.read_text())
    return (
        '<figure class="fig"><h4>Confirmed, strictly and loosely</h4>'
        '<p class="sub">Each item coded for where and when the thing is attested. Loose: '
        "anywhere before the story's period ends, in any sense of the word. Strict: in the "
        "story's own region and period.</p>"
        f'<div class="legend"><span><i style="background:{LOOSE}"></i>loose</span>'
        f'<span><i style="background:{MESO}"></i>strict, in Mesoamerica</span>'
        f'<span><i style="background:{OWN}"></i>strict, in the book\'s own claimed region</span>'
        "</div>" + _svg(j) + "<figcaption>Eri and Jasher are set in the Old World, so they have "
        "no Mesoamerica score. Simulated judging by an AI model. From the anachronism reading "
        "(data/lab/setting/anachronisms/judged.json).</figcaption></figure>"
    )
