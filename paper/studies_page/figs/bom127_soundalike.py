"""BOM-127: the share of one-word corrections that are sound-alikes, manuscript by manuscript.

Each bar splits into "there"/"their" and every other sound-alike pair. Numbers come from
data/lab/reruns/manuscript_errors/result.json (python -m lab.mserrors run).
"""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/reruns/manuscript_errors/result.json")
TT, OTHER = "var(--s3)", "var(--s1)"  # "there"/"their" magenta, other pairs blue


def _rows(res: dict) -> list[tuple[str, str, str, int, int, int] | str]:
    """(label, sub-label, mode, there/their, other pairs, one-word corrections), or a heading."""
    g = res["groups"]
    cow_o = g["original"]["by_hand"]["Oliver Cowdery"]
    cow_p = g["printers"]["by_hand"]["Oliver Cowdery"]

    def row(label: str, sub: str, mode: str, d: dict) -> tuple:
        return (
            label,
            sub,
            mode,
            d["sound_alike_there_their"],
            d["sound_alike_other_pairs"],
            d["one_word_substitutions"],
        )

    return [
        "The Book of Mormon",
        row("Original manuscript", "all scribes", "dictated", g["original"]),
        row("Original manuscript", "Oliver Cowdery only", "dictated", cow_o),
        row("Printer's manuscript", "all scribes", "copied", g["printers"]),
        row("Printer's manuscript", "Oliver Cowdery only", "copied", cow_p),
        "Joseph Smith's Bible revision (Genesis)",
        row("First draft", "", "dictated", g["ot1_dictated"]),
        row("Second draft, copied part", "John Whitmer", "copied", g["ot2_copy"]),
        row("Second draft, later part", "other scribes", "see text", g["ot2_other_hands"]),
        "Revelations",
        row("Revelation Book 1", "", "mostly copied", g["revelation_book_1"]),
    ]


def _svg(rows: list) -> str:
    x0, bw, rh, hh = 232, 250, 26, 24
    top = 8
    h = top + sum(hh if isinstance(r, str) else rh for r in rows) + 26
    vmax = 0.06  # axis to 6 percent
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of one-word '
        "corrections that are sound-alike, for each manuscript, split into there/their and other "
        'pairs">'
    ]
    y = top
    for r in rows:
        if isinstance(r, str):
            out.append(f'<text x="0" y="{y + 16}" font-weight="700">{r}</text>')
            y += hh
            continue
        label, sub, mode, tt, other, n = r
        out.append(f'<text x="{x0 - 10}" y="{y + 12}" text-anchor="end">{label}</text>')
        sub_txt = f"{sub}, {mode}" if sub else mode
        out.append(
            f'<text x="{x0 - 10}" y="{y + 24}" text-anchor="end" font-size="11" '
            f'fill="var(--text-3)">{sub_txt}</text>'
        )
        w1 = bw * min(tt / n, vmax) / vmax
        w2 = bw * min(other / n, vmax) / vmax
        out.append(
            f'<rect x="{x0}" y="{y + 4}" width="{w1:.1f}" height="14" fill="{TT}">'
            f"<title>there/their: {tt} of {n}</title></rect>"
        )
        out.append(
            f'<rect x="{x0 + w1:.1f}" y="{y + 4}" width="{w2:.1f}" height="14" fill="{OTHER}">'
            f"<title>other sound-alike pairs: {other} of {n}</title></rect>"
        )
        k = tt + other
        out.append(
            f'<text x="{x0 + w1 + w2 + 6:.1f}" y="{y + 15}" fill="var(--text-2)">'
            f"{k} of {n:,} ({k / n:.1%})</text>"
        )
        y += rh
    out.append(f'<line x1="{x0}" x2="{x0 + bw}" y1="{y + 2}" y2="{y + 2}" stroke="var(--text)"/>')
    for p in (0, 0.02, 0.04, 0.06):
        tx = x0 + bw * p / vmax
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{y + 2}" y2="{y + 6}" stroke="var(--text)"/>'
            f'<text x="{tx:.1f}" y="{y + 19}" text-anchor="middle" font-size="11">{p:.0%}</text>'
        )
    out.append(f'<line x1="{x0}" x2="{x0}" y1="{top}" y2="{y + 2}" stroke="var(--neutral)"/></svg>')
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    rows = _rows(res)
    v = res["verdict"]
    wo = v["post_hoc_verdict_without_there_their"]
    return (
        '<figure class="fig"><h4>Ear mistakes, manuscript by manuscript</h4>'
        '<p class="sub">Of the corrections that swap one word for another, the share where the '
        "two words sound alike.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>"there" and "their"</span>'
        '<span><i style="background:var(--s1)"></i>every other sound-alike pair</span></div>'
        + _svg(rows)
        + "<figcaption>Without &#8220;there&#8221; and &#8220;their&#8221;, the original "
        f"manuscript has {wo['original']['k']} sound-alikes in {wo['original']['n']} and the "
        f"copied texts pooled {wo['copied_pool']['k']} in {wo['copied_pool']['n']:,}. Sorted by a "
        "written rule from the Joseph Smith Papers transcripts of each manuscript. Hover a bar for "
        "its counts.</figcaption></figure>"
    )
