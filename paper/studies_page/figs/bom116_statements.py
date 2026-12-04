"""BOM-116: how many usable place statements real and invented geographies give."""

from __future__ import annotations

import json
import math
from pathlib import Path

RESULT = Path("data/lab/setting/geography2/result_invented_added.json")

LABELS = {
    "kjv_narrative": "Bible narrative",
    "josephus_war": "Josephus, War",
    "xenophon_1813": "Xenophon",
    "lewis_clark_1814": "Lewis and Clark",
    "carver_1781": "Carver",
    "pike_1810": "Pike",
    "mackenzie_1801": "Mackenzie",
    "park_1799": "Park",
    "spalding_manuscript": "Spalding",
    "gulliver": "Gulliver",
    "peter_wilkins_1783": "Peter Wilkins",
    "niels_klim_1828": "Niels Klim",
    "utopia_1795": "Utopia",
    "treasure_island": "Treasure Island",
    "mysterious_island": "Mysterious Island",
    "oz_wizard": "Wizard of Oz",
    "oz_land": "Land of Oz",
    "princess_of_mars": "Princess of Mars",
    "caspak_1918": "Caspak",
    "hall_discovery_new_world_1613": "Hall, New World",
    "sundering_flood_1897": "Sundering Flood",
    "off_on_a_comet_1877": "Off on a Comet",
    "pellucidar_1915": "Pellucidar",
    "symzonia_1820": "Symzonia",
    "barsoom_later_1913": "later Barsoom",
    "roots_of_the_mountains_1889": "Roots of the Mountains",
    "worm_ouroboros_1922": "Worm Ouroboros",
}


def _svg(res: dict) -> str:
    texts = res["part_b_pooled"]["texts"]
    book = res["part_b_pooled"]["book"]["book_of_mormon"]["statements"]
    real = sorted(
        ((LABELS[k], v["statements"]) for k, v in texts.items() if "real" in v["groups"]),
        key=lambda r: r[1],
    )
    inv = sorted(
        ((LABELS[k], v["statements"]) for k, v in texts.items() if "invented" in v["groups"]),
        key=lambda r: r[1],
    )
    x0, x1 = 40, 620
    lo, hi = 1, 400

    def x(v: float) -> float:
        return x0 + (x1 - x0) * math.log10(max(v, lo)) / math.log10(hi)

    rows = [("Real places", real, "var(--s1)", 62), ("Invented places", inv, "var(--s3)", 136)]
    out = [
        '<svg viewBox="0 0 640 270" width="100%" role="img" aria-label="Number of place '
        "statements read from each real and invented geography, with the Book of Mormon's "
        'count">'
    ]
    bx = x(book)
    out.append(
        f'<line x1="{bx:.1f}" x2="{bx:.1f}" y1="22" y2="215" stroke="var(--text)" '
        'stroke-dasharray="3 3"/>'
        f'<text x="{bx:.1f}" y="14" text-anchor="middle" font-weight="700">Book of Mormon: '
        f"{book}</text>"
    )
    for title, pts, col, cy in rows:
        out.append(f'<text x="0" y="{cy - 16}" font-weight="700">{title}</text>')
        stack: dict[int, int] = {}
        for lab, n in pts:
            cx = round(x(n))
            k = stack.get(cx // 9, 0)  # texts with near-equal counts stack downward
            stack[cx // 9] = k + 1
            yy = cy + k * 13
            out.append(
                f'<circle cx="{cx}" cy="{yy}" r="6" fill="{col}" fill-opacity="0.85">'
                f"<title>{lab}: {n}</title></circle>"
            )
    base = 215
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    for t in (1, 3, 10, 30, 100, 300):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{base}" y2="{base + 4}" '
            f'stroke="var(--text)"/><text x="{x(t):.1f}" y="{base + 17}" text-anchor="middle" '
            f'font-size="11">{t}</text>'
        )
    out.append(
        f'<text x="{x1}" y="{base + 33}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">place statements read from the text (log scale; hover a dot)</text>'
    )
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    p = res["part_b_pooled"]
    return (
        '<figure class="fig"><h4>Invented worlds say little about their geography</h4>'
        '<p class="sub">How many statements placing one place against another a model could '
        "read from each text. One dot per text.</p>" + _svg(res) + "<figcaption>Real: "
        "first-hand travel accounts and histories. Invented: stories, old and new, including "
        f"nine chosen because they state many directions. Only {p['invented_texts']} invented "
        f"worlds and {p['real_texts']} real ones said enough to measure a rate of "
        "self-contradiction. Simulated reading by an AI model. From the geography result file "
        "(data/lab/setting/geography2/result_invented_added.json).</figcaption></figure>"
    )
