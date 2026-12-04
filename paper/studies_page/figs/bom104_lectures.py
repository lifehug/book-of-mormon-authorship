"""BOM-104: who each study, and each rerun, gives each of the seven Lectures on Faith to."""

from __future__ import annotations

import json
from pathlib import Path

THEIRWAY = Path("data/lab/reruns/lectures_theirway/result.json")
OURS = Path("data/lab/dictations/result_v2.json")
MEN = {
    "sidney_rigdon": ("Rigdon", "var(--s1)"),
    "joseph_smith": ("Smith", "var(--s3)"),
    "parley_pratt": ("Pratt", "var(--s2)"),
    "ww_phelps": ("Phelps", "var(--neutral)"),
}
LECTURES = [str(n) for n in range(1, 8)]


def _columns() -> list[tuple[str, str, dict]]:
    tw = json.loads(THEIRWAY.read_text())
    ours = json.loads(OURS.read_text())["question_b"]
    lar = tw["larsen"]["lectures"]
    return [
        ("Phipps 1977", "published", tw["phipps"]["published"]["final_table28"]),
        ("Larsen 1980", "published", {n: lar[n]["published_first"] for n in LECTURES}),
        ("Reynolds 2005", "published", ours["published"]["reynolds_2005"]),
        ("Larsen's way", "rerun", {n: lar[n]["first"] for n in LECTURES}),
        (
            "Phipps's way",
            "rerun, Smith or Rigdon",
            {n: tw["phipps"]["test8"][n]["favours"] for n in LECTURES},
        ),  # fmt: skip
        ("Common words", "this test", {n: ours["per_lecture"][n]["attributed"] for n in LECTURES}),
    ]


def figure() -> str:
    cols = _columns()
    lab_w, top, rh = 74, 46, 26
    cw = (640 - lab_w - 4) / len(cols)
    h = top + rh * len(LECTURES) + 6
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Who each published '
        "study and each rerun gives the seven Lectures on Faith to: mostly Sidney Rigdon, with "
        'Lectures 2 and 5 contested">'
    ]
    for c, (title, kind, _) in enumerate(cols):
        cx = lab_w + (c + 0.5) * cw
        out.append(
            f'<text x="{cx:.1f}" y="16" text-anchor="middle" font-weight="700" font-size="12">'
            f"{title}</text>"
            f'<text x="{cx:.1f}" y="31" text-anchor="middle" font-size="11" '
            f'fill="var(--text-3)">{kind}</text>'
        )
    sep = lab_w + 3 * cw
    out.append(
        f'<line x1="{sep:.1f}" x2="{sep:.1f}" y1="4" y2="{h - 2}" stroke="var(--text-3)" '
        'stroke-dasharray="3 3"/>'
    )
    for r, n in enumerate(LECTURES):
        y = top + r * rh
        out.append(f'<text x="{lab_w - 8}" y="{y + 17}" text-anchor="end">Lecture {n}</text>')
        for c, (_, _, who) in enumerate(cols):
            name, fill = MEN[who[n]]
            x = lab_w + c * cw + 3
            out.append(
                f'<rect x="{x:.1f}" y="{y + 2}" width="{cw - 6:.1f}" height="{rh - 4}" rx="3" '
                f'fill="{fill}" fill-opacity="0.3"/><rect x="{x:.1f}" y="{y + 2}" width="4" '
                f'height="{rh - 4}" fill="{fill}"/><text x="{x + (cw - 6) / 2:.1f}" '
                f'y="{y + 17}" text-anchor="middle" font-size="12" fill="var(--text)">{name}'
                "</text>"
            )
    out.append("</svg>")
    legend = "".join(
        f'<span><i style="background:{fill}"></i>{name}</span>' for name, fill in MEN.values()
    )
    return (
        '<figure class="fig"><h4>Who wrote each Lecture on Faith?</h4>'
        '<p class="sub">Left of the dashed line, the three published studies. Right of it, '
        "their methods run again on rebuilt texts, and this test's own measure.</p>"
        f'<div class="legend">{legend}</div>' + "".join(out) + "<figcaption>Phipps's final table "
        "adds Smith as editor of four lectures given to Rigdon; the colour shows his main "
        "attribution. His method, rerun, compares only Smith and Rigdon. From the rerun's "
        "result file (data/lab/reruns/lectures_theirway/result.json) and this test's "
        "(data/lab/dictations/result_v2.json).</figcaption></figure>"
    )
