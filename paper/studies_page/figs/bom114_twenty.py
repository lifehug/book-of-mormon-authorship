"""BOM-114: the share of round numbers that are multiples of twenty, text group by group."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/numbers/result.json")


def _rows(res: dict) -> list[tuple[str, str, int, int, str]]:
    pooled = res["known_answer"]["base20"]["pooled"]
    scored = res["scored"]
    rows = [
        (
            "Native Mesoamerican texts",
            "in English translation",
            *pooled["mesoamerica"],
            "var(--s2)",
        ),
        (
            "Clavigero, History of Mexico",
            "1787 English translation",
            *scored["clavigero_history_of_mexico_1787"]["base20_counts"],
            "var(--s2)",
        ),  # fmt: skip
        (
            "Modern English books",
            "1800-1830, and Bible-style books",
            *pooled["modern"],
            "var(--neutral)",
        ),  # fmt: skip
        ("King James Bible and Josephus", "with the Apocrypha", *pooled["near_east"], "var(--s1)"),
        ("Book of Mormon", "1830 text", *scored["book_of_mormon"]["base20_counts"], "var(--s3)"),
    ]
    return rows


def figure() -> str:
    res = json.loads(RESULT.read_text())
    rows = _rows(res)
    lab_w, x0, x1, top, rh = 236, 240, 560, 10, 38
    h = top + rh * len(rows) + 30

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Share of round numbers '
        "between 20 and 400 that are multiples of twenty: native Mesoamerican texts highest, the "
        'Book of Mormon lowest">'
    ]
    bottom = top + rh * len(rows)
    for t in (0, 0.25, 0.5, 0.75, 1.0):
        out.append(
            f'<line x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{top}" y2="{bottom}" '
            'stroke="var(--surface-2)"/>'
            f'<text x="{x(t):.1f}" y="{bottom + 15}" text-anchor="middle" font-size="11">'
            f"{t:.0%}</text>"
        )
    for k, (name, note, yes, no, col) in enumerate(rows):
        n = yes + no
        share = yes / n
        y = top + k * rh
        out.append(
            f'<text x="{lab_w - 8}" y="{y + 17}" text-anchor="end">{name}</text>'
            f'<text x="{lab_w - 8}" y="{y + 30}" text-anchor="end" font-size="11" '
            f'fill="var(--text-3)">{note}</text>'
            f'<rect x="{x0}" y="{y + 8}" width="{x(share) - x0:.1f}" height="18" fill="{col}"/>'
            f'<text x="{x(share) + 6:.1f}" y="{y + 22}" font-weight="700">{share:.0%}</text>'
            f'<text x="{x(share) + 44:.1f}" y="{y + 22}" font-size="11" fill="var(--text-3)">'
            f"{yes:,} of {n:,}</text>"
        )
    out.append("</svg>")
    return (
        '<figure class="fig"><h4>Does the book count in twenties?</h4>'
        '<p class="sub">Of the round numbers between 20 and 400 (multiples of ten), the share '
        "that are also multiples of twenty.</p>" + "".join(out) + "<figcaption>Native texts: "
        "Brinton's translations of the Maya chronicles (1882) and the Annals of the Cakchiquels "
        "(1885), and Spence's Popol Vuh (1908). Modern books: twelve library books of "
        "1800-1830 with Spalding's manuscript, The Late War and View of the Hebrews. From "
        "data/lab/setting/numbers/result.json.</figcaption></figure>"
    )
