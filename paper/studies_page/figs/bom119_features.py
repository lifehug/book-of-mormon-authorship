"""BOM-119: Carmack's eight share features in the Book of Mormon, KJV, and Bible-style books."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/emode_syntax/carmack_features.json")
FOUR = ("leacock", "snowden", "linning", "hunt")

FEATURES = [
    ("did_adjacent_rate", '"Did" next to verb'),
    ("personal_which_his", 'Personal "which"'),
    ("cause_finite", '"Cause that ..."'),
    ("command_finite", '"Command that ..."'),
    ("suffer_finite", '"Suffer that ..."'),
    ("desirous_finite", '"Desirous that ..."'),
    ("desire_finite", '"Desire that ..."'),
    ("make_finite", '"Make that ..."'),
]


def _four_share(data: dict, feat: str, by_key: dict[tuple[str, str], dict]) -> float:
    if (feat, "pseudo_biblical") in by_key:
        return float(by_key[(feat, "pseudo_biblical")]["ours"])
    raw = data["raw"]
    if feat == "personal_which_his":
        num = sum(raw[t]["his_which"] for t in FOUR)
        den = sum(raw[t]["his_which"] + raw[t]["his_that"] + raw[t]["his_who"] for t in FOUR)
        return num / den if den else 0.0
    if feat == "did_adjacent_rate":
        num = sum(raw[t]["did_adjacent"] for t in FOUR)
        den = sum(
            by_key[(feat, t)]["ours_n"]
            for t in ("leacock", "linning", "snowden_hunt")
            if (feat, t) in by_key
        )
        return num / den if den else 0.0
    return 0.0


def figure() -> str:
    data = json.loads(RESULT.read_text())
    by_key = {(r["feature"], r["text"]): r for r in data["rows"]}

    lab_w, x0, x1, top, rh = 152, 158, 544, 8, 34
    h = top + rh * len(FEATURES) + 24

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Carmack\'s eight '
        "share features in the Book of Mormon, King James Bible, and four Bible-style books "
        'of 1775 to 1816">'
    ]
    bottom = top + rh * len(FEATURES)
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{x(t):.1f}" y="{bottom + 15}" text-anchor="middle" font-size="11">'
            f"{t:.0%}</text>"
        )

    for k, (feat, label) in enumerate(FEATURES):
        bom = float(by_key[(feat, "book_of_mormon")]["ours"])
        pub = by_key[(feat, "book_of_mormon")]["published"]
        kjv = float(by_key[(feat, "kjv")]["ours"])
        four = _four_share(data, feat, by_key)
        y = top + k * rh

        out.append(
            f'<text x="{lab_w}" y="{y + 18}" text-anchor="end">{label}</text>'
            f'<rect x="{x0}" y="{y + 4}" width="{max(x(bom) - x0, 1.5):.1f}" height="8" '
            'fill="var(--s3)"/>'
            f'<rect x="{x0}" y="{y + 13}" width="{max(x(kjv) - x0, 1.5):.1f}" height="6" '
            'fill="var(--neutral)"/>'
            f'<rect x="{x0}" y="{y + 20}" width="{max(x(four) - x0, 1.5):.1f}" height="6" '
            'fill="var(--s1)"/>'
            f'<text x="{x1 + 8}" y="{y + 18}" font-size="11" fill="var(--text-2)">'
            f"{bom:.0%} / {kjv:.0%} / {four:.0%}</text>"
        )
        if pub is not None:
            px = x(float(pub))
            out.append(
                f'<path d="M{px:.1f} {y + 3} l-3.5 -4 h7 z" fill="var(--text)"/>'
                f'<line x1="{px:.1f}" x2="{px:.1f}" y1="{y + 3}" y2="{y + 13}" '
                'stroke="var(--text)" stroke-dasharray="2 2"/>'
            )

    out.append("</svg>")
    return (
        '<figure class="fig"><h4>Carmack\'s eight share features, side by side</h4>'
        '<p class="sub">How often the older form is chosen when there is a choice. '
        "Right column: Book of Mormon / King James Bible / four Bible-style books (1775–1816). "
        "Black marker: Carmack's published Book of Mormon share.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--neutral)"></i>King James Bible</span>'
        '<span><i style="background:var(--s1)"></i>Four Bible-style books</span></div>'
        + "".join(out)
        + "<figcaption>Counted by rule in the 1830 printing, King James Bible, and Carmack's "
        "four Bible-style books (Leacock, Snowden, Linning, Hunt). "
        "From data/lab/reruns/emode_syntax/carmack_features.json.</figcaption></figure>"
    )
