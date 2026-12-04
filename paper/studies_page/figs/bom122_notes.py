"""BOM-122: how often each commentary's note at a verse argues for the Book of Mormon's reading."""

from __future__ import annotations

import json
from pathlib import Path

DIR = Path("data/lab/reruns/isaiah_variants")
CLARKE = "internet_archive:holybiblecontain0003adam"

# work id -> label (from data/catalog/catalog.parquet: author or kind, and year)
LABELS = {
    "internet_archive:bim_eighteenth-century_the-holy-bible-containi_1796": "Bible with notes, 1796",  # noqa: E501
    "hathitrust:ia.ark:/13960/t53f4vx8d": "Bible, 1829 (a)",
    "hathitrust:yale.39002005600409": "Matthew Henry, 1829",
    "institutional_books:AH4DPZ": "Bible, 1816 (a)",
    "internet_archive:holybible0000vari_r5n8": "Bible, 1816 (b)",
    "hathitrust:ia.ark:/13960/t05x2f80c": "Bible, 1829 (b)",
    "hathitrust:mdp.39015009053300": "Matthew Henry, 1827",
    "institutional_books:AH578M": "Bible, 1818",
    "internet_archive:holybiblecontaini02edin": "Bible, 1825",
    "institutional_books:32044048289649": "Bible, 1827",
    "internet_archive:bub_gb_5RiB7IGBkYQC": "Bible, 1814",
}  # fmt: skip


def _ordinal(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def figure() -> str:
    judged = json.loads((DIR / "result_judged_v2.json").read_text())
    gap = json.loads((DIR / "result_clarke_gap3.json").read_text())
    full = gap["clarke_all_located"]
    first = gap["main_result_unchanged"]
    rows = [
        (LABELS[w], v["real_yes"], v["real_asked"], "var(--s1)")
        for w, v in judged["works"].items()
        if w != CLARKE
    ]
    rows.append(("Adam Clarke, 1825", full["yes"], full["asked"], "var(--s3)"))
    rows.sort(key=lambda r: -r[1] / r[2])
    rows.append(("Clarke, clean-scan verses only", first["yes"], first["asked"], "var(--neutral)"))

    x0, bw, rh, top = 210, 300, 22, 30
    vmax = max(r[1] / r[2] for r in rows)
    vmax = (int(vmax * 100) + 1) / 100

    def x(v: float) -> float:
        return x0 + bw * v / vmax

    h = top + rh * len(rows) + 34
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of notes that '
        "argue for the Book of Mormon's Isaiah reading, for Clarke and eleven other commentaries "
        'and annotated Bibles">'
    ]
    o = full["others_rate"]
    out.append(
        f'<line x1="{x(o):.1f}" x2="{x(o):.1f}" y1="{top - 6}" y2="{top + rh * (len(rows) - 1)}" '
        'stroke="var(--text)" stroke-dasharray="3 3"/>'
        f'<text x="{x(o) + 4:.1f}" y="{top - 10}" font-size="11">other eleven together, '
        f"{o:.1%}</text>"
    )
    for k, (lab, yes, asked, col) in enumerate(rows):
        y = top + k * rh
        weight = ' font-weight="700"' if col == "var(--s3)" else ""
        out.append(f'<text x="{x0 - 8}" y="{y + 14}" text-anchor="end"{weight}>{lab}</text>')
        out.append(
            f'<rect x="{x0}" y="{y + 4}" width="{x(yes / asked) - x0:.1f}" height="13" '
            f'fill="{col}"/>'
        )
        out.append(
            f'<text x="{x0 + bw + 12}" y="{y + 14}" fill="var(--text-2)">{yes} of {asked}</text>'
        )
    base = top + rh * len(rows) + 4
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    step = 0.01
    t = 0.0
    while t <= vmax + 1e-9:
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{base}" y2="{base + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{base + 17}" text-anchor="middle" '
            f'font-size="11">{t:.0%}</text>'
        )
        t += step
    out.append("</svg>")
    return (
        "<figure class=\"fig\"><h4>Does Clarke's commentary argue for the book's readings more "
        "often than others?</h4>"
        '<p class="sub">For each Isaiah change, the share of notes at that verse that argue for '
        "the Book of Mormon's reading (simulated judging by an AI model).</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Adam Clarke</span>'
        '<span><i style="background:var(--s1)"></i>other commentaries and annotated Bibles</span>'
        "</div>"
        + "".join(out)
        + f"<figcaption>Clarke ranks {_ordinal(full['rank_among_works'])} of 12; a gap this size "
        "between "
        f"him and the others would arise by chance about {full['p_above_others']:.0%} of the time. "
        f"The grey bar is Clarke on only the {first['asked']} verses where his scan prints the "
        "King James line cleanly. None of the made-up readings mixed in was answered yes. Source: "
        "the BOM-122 judging results, data/lab/reruns/isaiah_variants/result_judged_v2.json and "
        "result_clarke_gap3.json (all four scans of Clarke).</figcaption></figure>"
    )
