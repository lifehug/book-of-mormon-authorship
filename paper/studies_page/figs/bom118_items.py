"""BOM-118: the 48 "dead" words and phrases, final outcome after blind and wider checks."""

from __future__ import annotations

import html
import json
import math
from pathlib import Path

FULL = Path("data/lab/reruns/archaic_vocabulary/full.json")
WHATS_LEFT = Path("data/lab/reruns/archaic_vocabulary/whats_left.json")
SKOUSEN = Path("data/lab/reruns/archaic_vocabulary/items_skousen2018_article.json")
OUTCOMES = [  # (verdict prefix, label, colour)
    ("persists", "still in use 1740-1830", "var(--s2)"),
    ("attested once", "found once", "var(--s1)"),
    ("not found", "not found", "var(--s3)"),
    ("cannot test", "could not be tested", "var(--neutral)"),
]


def _outcome(verdict: str) -> int:
    return next(i for i, (p, _, _) in enumerate(OUTCOMES) if verdict.startswith(p))


def _merged_items() -> list[dict]:
    full = json.loads(FULL.read_text())["items"]
    wl = json.loads(WHATS_LEFT.read_text())
    sk = json.loads(SKOUSEN.read_text())["items"]
    a_items = wl["A_blind_reading"]["items"]
    b_items = wl["B_wider"]["items"]
    c_items = wl["C_missed"]["items"]

    merged: list[dict] = []
    for key, it in full.items():
        verdict = it["verdict"]
        n = int(it.get("own_words_passages") or 0)
        dec = it.get("latest_decade")
        if key in a_items and a_items[key].get("group") == "thin":
            verdict = a_items[key]["verdict_both_readings"]
            n = int(a_items[key]["passages_both_readings"])
        if key in b_items:
            verdict = b_items[key]["verdict"]
            n = int(b_items[key]["own_words_passages"])
            dec = b_items[key].get("latest_decade") or dec
        if key in c_items:
            verdict = c_items[key]["verdict"]
            n = int(c_items[key]["own_words_passages"])
            dec = c_items[key].get("latest_decade") or dec
        s = sk[it["index"]]
        merged.append(
            {
                "item": it["item"].strip(),
                "meaning": s["claimed_meaning"].strip(),
                "reference": it["reference"].strip(),
                "verdict": verdict,
                "own_words_passages": n,
                "latest_decade": dec,
            }
        )
    return merged


def _tip(it: dict) -> str:
    k = _outcome(it["verdict"])
    if k in (0, 1):
        n = it["own_words_passages"]
        unit = "passage" if n == 1 else "passages"
        dec = f", latest {it['latest_decade']}s" if it["latest_decade"] else ""
        status = f"{n} {unit}{dec}"
    else:
        status = OUTCOMES[k][1]
    return f'{it["item"]} — "{it["meaning"]}" ({it["reference"]}) · {status}'


def figure() -> str:
    items = _merged_items()
    by_group: list[list[dict]] = [[] for _ in OUTCOMES]
    for it in items:
        by_group[_outcome(it["verdict"])].append(it)

    by_group[0].sort(key=lambda it: (-it["own_words_passages"], it["item"]))
    by_group[1].sort(key=lambda it: (-it["own_words_passages"], it["item"]))
    by_group[2].sort(key=lambda it: it["item"])
    by_group[3].sort(key=lambda it: it["item"])
    total = len(items)

    # Top strip: one interactive square per item, grouped by final outcome.
    out, sq, gap, x, y0 = [], 10, 2, 8.0, 26
    out.append(
        f'<text x="8" y="14" font-weight="700">All {total} items, final outcome '
        "(hover any square for word &amp; sense)</text>"
    )
    for k, grp in enumerate(by_group):
        _, label, colour = OUTCOMES[k]
        start = x
        for it in grp:
            tip = html.escape(_tip(it), quote=True)
            out.append(
                f'<rect class="sq" x="{x:.1f}" y="{y0}" width="{sq}" height="{sq}" '
                f'fill="{colour}" tabindex="0" data-tip="{tip}" aria-label="{tip}">'
                f"<title>{tip}</title></rect>"
            )
            x += sq + gap
        out.append(
            f'<text x="{start:.1f}" y="{y0 + sq + 14}" fill="var(--text-2)">{len(grp)}'
            f"<title>{label}</title></text>"
        )
        x += 10

    # Middle: all 29 found items, ranked by separate passages in a writer's own words.
    found = by_group[0] + by_group[1]
    x0, x1, rh, top = 150, 560, 16, y0 + sq + 48
    hi = math.log10(max(it["own_words_passages"] for it in found))

    def bx(n: int) -> float:
        return x0 + 4 + (x1 - x0 - 4) * math.log10(n) / hi if n > 1 else x0 + 4

    out.append(
        f'<text x="8" y="{top - 12}" font-weight="700">The {len(found)} found: separate passages '
        "in a writer's own words, 1740-1830</text>"
    )
    for k, it in enumerate(found):
        y = top + k * rh
        colour = OUTCOMES[_outcome(it["verdict"])][2]
        n = it["own_words_passages"]
        tip = html.escape(_tip(it), quote=True)
        out.append(
            f'<text x="{x0 - 8}" y="{y + 11}" text-anchor="end">{html.escape(it["item"])}</text>'
            f'<rect class="sq" x="{x0}" y="{y + 2}" width="{bx(n) - x0:.1f}" height="10.5" '
            f'fill="{colour}" tabindex="0" data-tip="{tip}" aria-label="{tip}">'
            f"<title>{tip}</title></rect>"
            f'<text x="{bx(n) + 5:.1f}" y="{y + 11}" fill="var(--text-3)">{n}</text>'
        )
    bottom = top + rh * len(found) + 4
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{bottom}" y2="{bottom}" stroke="var(--text-3)"/>')
    for t in (1, 10, 100):
        out.append(
            f'<text x="{bx(t):.1f}" y="{bottom + 15}" text-anchor="middle" '
            f'fill="var(--text-3)">{t}</text>'
        )
    out.append(
        f'<text x="{(x0 + x1) / 2:.1f}" y="{bottom + 29}" text-anchor="middle" '
        'fill="var(--text-3)">passages (log scale)</text>'
    )

    # Bottom: list the 11 "not found" items visibly in two clean columns.
    not_found = by_group[2]
    nf_top = bottom + 54
    out.append(
        f'<text x="8" y="{nf_top - 10}" font-weight="700">The {len(not_found)} not found '
        "(still standing from the 2018 list)</text>"
    )
    cols = 2
    rows_per_col = math.ceil(len(not_found) / cols)
    nf_rh = 17
    for idx, it in enumerate(not_found):
        col = idx // rows_per_col
        row = idx % rows_per_col
        cx = 8 + col * 316
        cy = nf_top + row * nf_rh
        tip = html.escape(_tip(it), quote=True)
        item_txt = html.escape(it["item"])
        meaning_txt = html.escape(it["meaning"])
        out.append(
            f'<g class="sq" tabindex="0" data-tip="{tip}" aria-label="{tip}">'
            f"<title>{tip}</title>"
            f'<rect x="{cx}" y="{cy + 2}" width="8" height="8" fill="var(--s3)"/>'
            f'<text x="{cx + 13}" y="{cy + 10}" font-size="11">'
            f'<tspan font-weight="600">{item_txt}</tspan>'
            f'<tspan fill="var(--text-3)"> — {meaning_txt}</tspan></text></g>'
        )

    h = nf_top + rows_per_col * nf_rh + 12
    svg = (
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="The 48 listed words and '
        "phrases by final outcome (26 still in use, 3 found once, 11 not found, 8 untestable), "
        'separate passages for all 29 found items, and the 11 items not found">'
        + "".join(out)
        + "</svg>"
    )
    legend = "".join(f'<span><i style="background:{c}"></i>{lab}</span>' for _, lab, c in OUTCOMES)
    return (
        '<figure class="fig"><h4>Were the "dead" words dead by 1740?</h4>'
        '<p class="sub">All 48 items from Skousen\'s 2018 list, searched across 207,082 books of '
        "1740 to 1830 and verified by blind second-model reading, wider searches, and inspection "
        "(simulated judging).</p>"
        f'<div class="legend">{legend}</div>'
        + svg
        + "<figcaption>Hover or tap any square or bar for the claimed meaning and verse. Reprints "
        'count once; "still in use" requires two separate passages in a writer\'s own words. '
        "Sources: data/lab/reruns/archaic_vocabulary/full.json, whats_left.json, "
        "items_skousen2018_article.json.</figcaption></figure>"
    )
