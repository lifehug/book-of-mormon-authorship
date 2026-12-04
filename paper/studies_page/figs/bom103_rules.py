"""BOM-103: how often each of the 39 topic rules catches a passage really about its topic."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/debates/precision_v3.json")
LABELS = {
    "antitrinitarian": "against the Trinity",
    "call_to_ministry": "call to the ministry",
    "church_government": "church government",
    "deism_infidelity": "deism and unbelief",
    "eternal_punishment": "eternal punishment",
    "fall_of_man": "fall of man",
    "free_will_predestination": "free will, predestination",
    "freemasonry": "freemasonry, secret societies",
    "gathering_israel": "gathering of Israel",
    "general_resurrection": "general resurrection",
    "infant_baptism": "infant baptism",
    "inner_light": "the inner light",
    "lay_preaching": "lay preaching",
    "marriage_divorce": "marriage and divorce",
    "missions_bible_societies": "missions, Bible societies",
    "oaths_war": "oaths and war",
    "paid_clergy": "paid clergy",
    "popery": "popery",
    "religious_experience": "religious experience",
    "republican_government": "republican government",
    "revelation_ceased": "revelation has ceased",
    "rights_of_man": "rights of man",
    "soul_state": "soul after death",
    "trinity": "the Trinity",
    "universal_salvation": "universal salvation",
    "who_may_baptize": "who may baptize",
}


def _svg(res: dict) -> str:
    t = res["topics"]
    bar = res["precision_min"]
    order = sorted(t, key=lambda k: -t[k]["precision"])
    x0, x1, rh, top = 200, 580, 15, 26
    h = top + rh * len(order) + 26

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Each of 39 topic '
        'rules, ranked by the share of its catches that are really about the topic">'
    ]
    for k, key in enumerate(order):
        v = t[key]["precision"]
        y = top + k * rh
        c = "var(--s2)" if v >= bar else "var(--neutral)"
        out.append(
            f'<text x="{x0 - 8}" y="{y + 10}" text-anchor="end" font-size="11">'
            f"{LABELS.get(key, key.replace('_', ' '))}</text>"
            f'<rect x="{x0}" y="{y + 2}" width="{x(v) - x0:.1f}" height="10" fill="{c}">'
            f"<title>{t[key]['yes']} of {t[key]['n']}</title></rect>"
            f'<text x="{x(v) + 5:.1f}" y="{y + 10}" font-size="11" fill="var(--text-2)">'
            f"{v:.2f}</text>"
        )
    end = top + rh * len(order)
    out.append(
        f'<line x1="{x(bar):.1f}" x2="{x(bar):.1f}" y1="{top - 8}" y2="{end}" '
        'stroke="var(--text)" stroke-dasharray="3 3"/>'
        f'<text x="{x(bar):.1f}" y="{top - 12}" text-anchor="middle" font-size="11">'
        f"bar, {bar}</text>"
    )
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<text x="{x(v):.1f}" y="{end + 16}" text-anchor="middle" fill="var(--text-2)">'
            f"{v:g}</text>"
        )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    a = res["agreement"]
    n_pass = sum(not v["below_bar"] for v in res["topics"].values())
    return (
        '<figure class="fig"><h4>Do the topic rules catch the right passages?</h4>'
        '<p class="sub">For each of the 39 topics, the share of the passages its rule caught '
        "that are really about the topic (120 read per topic, 20 from each era).</p>"
        '<div class="legend"><span><i style="background:var(--s2)"></i>reaches the bar</span>'
        '<span><i style="background:var(--neutral)"></i>below it</span></div>'
        + _svg(res)
        + f"<figcaption>{n_pass} of {len(res['topics'])} rules reach {res['precision_min']}. "
        f"Simulated judging: {res['counts']['answered']:,} passages read by one AI model; a "
        f"second model read {a['items']} of them and agreed on {a['observed']:.0%} (kappa "
        f"{a['kappa']:.2f}). Source: data/lab/debates/precision_v3.json.</figcaption></figure>"
    )
