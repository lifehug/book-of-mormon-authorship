"""BOM-126: who fills the nearest passages to the war chapters; Faithful's trial against Foxe."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/claimed_sources/result.json")
S1, S3 = "var(--s1)", "var(--s3)"
RAMSAY = [
    "ramsay_american_revolution",
    "ramsay_south_carolina_revolution",
    "ramsay_life_of_washington",
    "ramsay_other_histories",
]


def _war_svg(res: dict) -> str:
    war = res["passage_level"]["war_chapters"]
    src = war["sources"]
    top = war["works_with_most_stored_places"]
    jos = [w for w in top if w["author"].startswith("josephus")]
    n = {k: v["stored_nearest_places"] for k, v in src.items() if "stored_nearest_places" in v}
    bars = [
        (f"Josephus: the {len(jos)} editions with most", sum(w["places"] for w in jos), S1),
        ("Bunyan, Pilgrim's Progress (all copies)", n["bunyan_pilgrims_progress"], S3),
        ("Foxe, Book of Martyrs (all copies)", n["foxe_martyrs"], S1),
        ("Ramsay's histories (all copies)", sum(n[k] for k in RAMSAY), S3),
        ("Milton, Paradise Lost (all copies)", n["milton_paradise_lost"], S1),
        ("Warren's history (all copies)", n["warren_history"], S3),
    ]
    x0, bw, top_y, rh = 250, 300, 10, 24
    mx = max(v for _, v, _ in bars)
    h = top_y + rh * len(bars) + 6
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Places among the '
        "nearest passages to the war chapters held by Josephus, Bunyan, Foxe, Ramsay, Milton "
        'and Warren">'
    ]
    for k, (label, v, col) in enumerate(bars):
        y = top_y + k * rh
        w = bw * v / mx
        out.append(f'<text x="{x0 - 8}" y="{y + 14}" text-anchor="end">{label}</text>')
        if v:
            out.append(
                f'<rect x="{x0}" y="{y + 3}" width="{max(w, 1.5):.1f}" height="15" fill="{col}"/>'
            )
        out.append(
            f'<text x="{x0 + max(w, 0) + 6:.1f}" y="{y + 14}" fill="var(--text-2)">{v:,}</text>'
        )
    out.append("</svg>")
    return "".join(out)


def _abinadi_svg(res: dict) -> str:
    vs = res["passage_level"]["abinadi"]["bunyan_trial_against_foxe"]
    n, f, b = vs["queries"], vs["foxe_best_passage_closer"], vs["bunyan_trial_closer"]
    x0, bw = 250, 300
    wf = bw * f / n
    out = [
        '<svg viewBox="0 0 640 44" width="100%" role="img" aria-label="For each passage of the '
        'Abinadi story, whether Foxe or the trial of Faithful has the closer passage">',
        f'<text x="{x0 - 8}" y="20" text-anchor="end">Abinadi: {n} passages</text>',
        f'<rect x="{x0}" y="8" width="{wf:.1f}" height="15" fill="var(--s1)"/>',
    ]
    if b:
        out.append(
            f'<rect x="{x0 + wf:.1f}" y="8" width="{bw - wf:.1f}" height="15" fill="var(--s3)"/>'
        )
    out.append(
        f'<text x="{x0 + 6}" y="38" font-size="11" fill="var(--text-2)">Foxe closer: {f}. '
        f"Faithful's trial closer: {b}.</text>"
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    war = res["passage_level"]["war_chapters"]
    return (
        '<figure class="fig"><h4>The nearest passages, counted</h4>'
        '<p class="sub">Top: for each of the '
        f"{war['queries_scored']} passages of the war chapters, the 100 nearest passages in the "
        f"library; how many of those {war['stored_nearest_places']:,} places each work fills. "
        "Bottom: for each passage of the Abinadi story, which is nearer, the trial of Faithful "
        "or Foxe's martyrs.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>claimed as a source</span>'
        '<span><i style="background:var(--s1)"></i>not claimed</span></div>'
        + _war_svg(res)
        + _abinadi_svg(res)
        + "<figcaption>War chapters: Alma 43 to 62 in today's numbering. Josephus counts only the "
        "editions among the fifteen works with most places; all fifteen are Josephus. From the "
        "claimed-sources result file (data/lab/reruns/claimed_sources/result.json).</figcaption>"
        "</figure>"
    )
