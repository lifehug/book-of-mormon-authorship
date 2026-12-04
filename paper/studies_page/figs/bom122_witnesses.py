"""BOM-122: how often each ancient witness sides with the book's changes, and with made-up ones."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/isaiah_variants/result_witnesses.json")
NAMES = {
    "brenton": "Septuagint (Greek), Brenton's English",
    "miller": "Great Isaiah Scroll (1QIsa-a), Miller's English",
}


def figure() -> str:
    res = json.loads(RESULT.read_text())
    rows = []
    conf = res["second_reading"]["second_confirmed_by_witness"]
    for w, label in NAMES.items():
        r = res["witnesses"][w]["all"]
        web = res["witnesses"][w]["webster_control"]["webster"]
        c = {k: {"share": v["share"], "second": v["second_both"], "answered": v["answered"]}
             for k, v in conf[w].items() if isinstance(v, dict)}  # fmt: skip
        for reader, (real, webr, fake) in (
            ("first reader", (r["real"], web, r["made_up"])),
            ("both readers agree", (c["real"], c["webster"], c["made_up"])),
        ):
            rows.append((f"{label}: {reader}", "the book's changes", real, "var(--s3)"))
            rows.append(("", "Webster's 1833 revisions", webr, "var(--s1)"))
            rows.append(("", "made-up changes", fake, "var(--neutral)"))
    x0, bw, rh, top, gap = 300, 250, 22, 8, 22
    vmax = max(r[2]["share"] for r in rows)
    vmax = (int(vmax * 20) + 1) / 20

    def x(v: float) -> float:
        return x0 + bw * v / vmax

    heads = sum(1 for r in rows if r[0])
    h = top + rh * len(rows) + gap * heads + 36
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of the book\'s '
        'Isaiah changes, and of made-up changes, that each ancient witness sides with">'
    ]
    y = top - rh
    for lab, kind, r, col in rows:
        y += rh
        if lab:
            y += gap
            out.append(f'<text x="8" y="{y - 4}" font-weight="700">{lab}</text>')
        out.append(f'<text x="{x0 - 8}" y="{y + 14}" text-anchor="end">{kind}</text>')
        out.append(
            f'<rect x="{x0}" y="{y + 4}" width="{x(r["share"]) - x0:.1f}" height="14" '
            f'fill="{col}"/>'
        )
        out.append(
            f'<text x="{x(r["share"]) + 6:.1f}" y="{y + 15}" fill="var(--text-2)">'
            f"{r['second']} of {r['answered']}</text>"
        )
    base = y + rh + 4
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    t = 0.0
    while t <= vmax + 1e-9:
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{base}" y2="{base + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{base + 17}" text-anchor="middle" '
            f'font-size="11">{t:.0%}</text>'
        )
        t += 0.05
    out.append("</svg>")
    p = {w: res["witnesses"][w]["all"]["p_real_above_made_up"] for w in NAMES}
    pw = {w: res["witnesses"][w]["webster_control"]["p_real_above_webster"] for w in NAMES}
    return (
        '<figure class="fig"><h4>Do the ancient witnesses side with the book\'s changes to '
        "Isaiah?</h4>"
        '<p class="sub">Share of changes where the witness sides with the changed reading rather '
        "than the King James, as the first reader saw it, and where a stricter second reader "
        "agreed "
        "(simulated judging by AI models; the book was not named).</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>the Book of Mormon\'s '
        'changes</span><span><i style="background:var(--s1)"></i>Webster\'s English revisions '
        '(control)</span><span><i style="background:var(--neutral)"></i>made-up changes of the '
        "same kind</span></div>"
        + "".join(out)
        + "<figcaption>A made-up change is one of the book's own changes moved to another verse "
        "of Isaiah that the book does not quote. One-sided Fisher test, book's changes above "
        f"made-up ones, first reader: Septuagint p = {p['brenton']:.2g}; scroll p = "
        f"{p['miller']:.2g}. Above Webster's, first reader: Septuagint p = {pw['brenton']:.2g}; "
        f"scroll p = {pw['miller']:.2g}; where both readers agree: Septuagint p = "
        f"{conf['brenton']['p_real_above_webster']:.2g}; scroll p = "
        f"{conf['miller']['p_real_above_webster']:.2g}. The second reader (another model) read "
        "every yes of the first and as many other answers, blind. Webster's control was added "
        "after the first result. Source: "
        "data/lab/reruns/isaiah_variants/result_witnesses.json.</figcaption></figure>"
    )
