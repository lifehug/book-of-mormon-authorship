"""BOM-132/133: "parents" against "father and mother", the book beside translations and others."""

from __future__ import annotations

import json
from pathlib import Path

VOCAB = Path("data/lab/translation/hebrew_vocabulary/result3.json")
TRANSLATORS = Path("data/lab/translation/hebrew_translators/result.json")


def _rows(v: dict, t: dict) -> list[tuple[str, int, int, str] | str]:
    """Section titles (str) and rows (label, pair, collective, colour)."""
    p = v["pairings"]
    tr = p["controls"]["translations"]
    kj = p["king_james"]
    tt = t["translators"]
    sermons = v["sermons"]["pairings_pooled"]

    def row(label: str, d: dict, colour: str) -> tuple[str, int, int, str]:
        d = d.get("parents", d)
        return (label, d["pair"], d["collective"], colour)

    return [
        "The Old Testament in translation, and Jasher",
        row("King James Old Testament", kj["OT"], "var(--s2)"),
        row("Thomson's OT (1808, from Greek)", tr["thomson_1808_ot"], "var(--s2)"),
        row("Jasher (1840)", tr["jasher_1840"], "var(--s2)"),
        "The Book of Mormon",
        row("Parts set before Christ", p["book_pre_christian"], "var(--s3)"),
        "Translated from Greek, or written in English",
        row("King James New Testament", kj["NT"], "var(--s1)"),
        row("Josephus, Antiquities I-XI", tr["josephus_antiquities_old_testament_times"],
            "var(--s1)"),
        ("Sermons 1800-1829, pooled", sermons["parents_pair"], sermons["parents_collective"],
         "var(--s1)"),
        "Translated from later, rabbinic Hebrew",
        row("Wotton's Mishnah (1718)", tt["wotton_mishnah_1718"]["whole_text"], "var(--neutral)"),
        row("Levi's prayer book (1794-96)", tt["levi_mahzor_1794_96"]["whole_text"],
            "var(--neutral)"),
        row("Townley's Maimonides (1827)", tt["townley_maimonides_1827"]["whole_text"],
            "var(--neutral)"),
    ]  # fmt: skip


def figure() -> str:
    v = json.loads(VOCAB.read_text())
    t = json.loads(TRANSLATORS.read_text())
    x0, x1, rh = 230, 520, 20
    out, y = [], 4
    for r in _rows(v, t):
        if isinstance(r, str):
            y += 6
            out.append(f'<text x="8" y="{y + 12}" font-weight="700">{r}</text>')
            y += rh
            continue
        label, pair, coll, colour = r
        share = coll / (pair + coll)
        bold = ' font-weight="700" fill="var(--text)"' if colour == "var(--s3)" else ""
        out.append(
            f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end"{bold}>{label}</text>'
            f'<rect x="{x0}" y="{y + 3}" width="{x1 - x0}" height="13" fill="var(--surface-2)"/>'
            f'<rect x="{x0}" y="{y + 3}" width="{(x1 - x0) * share:.1f}" height="13" '
            f'fill="{colour}"><title>{label}: "parents" {coll}, "father and mother" {pair}'
            "</title></rect>"
            f'<text x="{x1 + 8}" y="{y + 13}" fill="var(--text-2)">{coll:,} to {pair:,}</text>'
        )
        y += rh
    y += 4
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="var(--text-3)"/>')
    for s in (0, 0.5, 1):
        out.append(
            f'<text x="{x0 + (x1 - x0) * s:.1f}" y="{y + 15}" text-anchor="middle" '
            f'fill="var(--text-3)">{s:.0%}</text>'
        )
    out.append(
        f'<text x="{(x0 + x1) / 2:.1f}" y="{y + 29}" text-anchor="middle" fill="var(--text-3)">'
        '"parents" as a share of the two</text>'
    )
    svg = (
        f'<svg viewBox="0 0 640 {y + 36}" width="100%" role="img" aria-label="Uses of parents '
        'against father and mother in the Book of Mormon and in translations and other texts">'
        + "".join(out)
        + "</svg>"
    )
    places = found = parents = 0
    for tr in t["translators"].values():
        if tr["source"] == "hebrew_bible" and "reprint" not in tr["translator"]:
            places += tr["summary"]["places_in_volume"]
            found += tr["summary"]["located"]
            parents += tr["summary"]["parents_at_places"]
    return (
        '<figure class="fig"><h4>"Father and mother", or "parents"?</h4>'
        '<p class="sub">Uses of "parent(s)" against "father and mother", whole texts. Right: '
        '"parents" to "father and mother".</p>' + svg + "<figcaption>At the places where the "
        f"Hebrew Bible names a person's two parents, the King James and later translators of the "
        f'Hebrew (1778-1876) wrote "parents" {parents} time{"s" if parents != 1 else ""} in '
        f"{found} places found. "
        "Sources: data/lab/translation/hebrew_vocabulary/result3.json and "
        "data/lab/translation/hebrew_translators/result.json.</figcaption></figure>"
    )
