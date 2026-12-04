"""BOM-136: every text's anachronisms per 10,000 words, one dot per text, by group: 19 genuine
ancient texts, 6 pseudepigrapha, 3 fakes, a novel set in its own time, and the book.
Numbers from the BOM-134 and BOM-136 result files."""

from __future__ import annotations

import json
from pathlib import Path

W1 = Path("data/lab/setting/ancient_anachronisms/result.json")
W2 = Path("data/lab/setting/ancient_anachronisms_wave2/result.json")
GROUPS = [  # group, label, fill, stroke
    ("genuine", "Genuine ancient", "var(--s2)", "var(--s2)"),
    ("pseudepigraphon", "Pseudepigrapha", "var(--s1)", "var(--s1)"),
    ("own_time", "Set in its own time", "none", "var(--text-3)"),
    ("decoy", "Known fakes", "var(--neutral)", "var(--text-3)"),
    ("book", "The book", "var(--s3)", "var(--s3)"),
]
NAMES = {
    "kjv_ot_histories": "King James histories", "josephus_antiquities_1_11": "Josephus",
    "pope_iliad": "Iliad (Pope)", "pope_odyssey": "Odyssey (Pope)",
    "herodotus_beloe_1791": "Herodotus", "koran_sale": "Koran (Sale)",
    "mesoamerican_native": "Mesoamerican native texts", "ossian_macpherson": "Ossian",
    "chronicles_of_eri": "Chronicles of Eri", "spalding_manuscript": "Spalding manuscript",
    "late_war": "The Late War", "book_of_mormon": "Book of Mormon",
    "seven_tablets_king_1902": "Seven Tablets of Creation", "hammurabi_king_1915": "Hammurabi",
    "gilgamish_thompson_1928": "Gilgamish", "book_of_the_dead_budge_1895": "Book of the Dead",
    "legends_of_the_gods_budge_1912": "Legends of the Gods", "didache_hoole_1894": "Didache",
    "biblical_antiquities_james_1917": "Biblical Antiquities", "hesiod_elton_1815": "Hesiod",
    "sacontala_jones_1792": "Sacontala", "bhagvat_geeta_wilkins_1785": "Bhagvat-Geeta",
    "legge_chinese_classics": "Chinese classics", "koran_rodwell_1861": "Koran (Rodwell)",
    "enoch_laurence_1821": "Enoch (Laurence)", "enoch_charles_1917": "Enoch (Charles)",
    "jubilees_charles_1917": "Jubilees", "twelve_patriarchs_1791": "Twelve Patriarchs",
    "hone_apocryphal_nt_1820": "Hone's Apocryphal NT", "pistis_sophia_mead_1921": "Pistis Sophia",
}  # fmt: skip
LABEL = {"pope_iliad", "pistis_sophia_mead_1921", "ossian_macpherson", "book_of_mormon",
         "twelve_patriarchs_1791"}  # fmt: skip
X0, X1, HI, R = 150, 610, 140.0, 4.6


def x(v: float) -> float:
    return X0 + (X1 - X0) * v / HI


def swarm(vals: list[tuple[str, float]]) -> list[tuple[str, float, int]]:
    """Each dot at its value; a dot that would touch one already placed moves up or down a level."""
    placed: list[tuple[str, float, int]] = []
    for name, v in sorted(vals, key=lambda p: p[1]):
        cx = x(v)
        for lv in (0, -1, 1, -2, 2, -3, 3, -4, 4, -5, 5, -6, 6):
            if all(abs(cx - x(pv)) >= 2 * R + 0.6 or lv != pl for _, pv, pl in placed):
                break
        placed.append((name, v, lv))
    return placed


def panel(rates: dict, groups: dict, title: str, y0: float, label: set) -> tuple[str, float]:
    """One swarm per group on a shared axis; returns the SVG part and the height used."""
    out = [f'<text x="8" y="{y0 + 14}" font-weight="700" fill="var(--text)">{title}</text>']
    y = y0 + 26
    for g, glab, fill, stroke in GROUPS:
        dots = swarm([(n, rates[n]) for n in rates if groups[n] == g])
        lv = max((abs(d[2]) for d in dots), default=0)
        band = max(22, (2 * lv + 1) * 2 * R + 8)
        mid = y + band / 2
        out.append(f'<line x1="{X0}" x2="{X1}" y1="{mid:.1f}" y2="{mid:.1f}" '
                   'stroke="var(--surface-2)"/>')  # fmt: skip
        out.append(f'<text x="{X0 - 10}" y="{mid + 4:.1f}" text-anchor="end">{glab}</text>')
        for name, v, level in dots:
            cy = mid - level * 2 * R
            out.append(f'<circle cx="{x(v):.1f}" cy="{cy:.1f}" r="{R}" fill="{fill}" '
                       f'stroke="{stroke}" fill-opacity="0.85"><title>{NAMES[name]}: '
                       f"{v:.1f}</title></circle>")  # fmt: skip
            if name in label:
                bold = ' font-weight="700" fill="var(--text)"' if g == "book" else ""
                out.append(f'<text x="{x(v) + R + 4:.1f}" y="{cy + 4:.1f}" font-size="11"{bold}>'
                           f"{NAMES[name]} {v:.1f}</text>")  # fmt: skip
        y += band
    out.append(f'<line x1="{X0}" x2="{X1}" y1="{y + 2}" y2="{y + 2}" stroke="var(--text)"/>')
    for v in (0, 20, 40, 60, 80, 100, 120, 140):
        out.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{y + 2}" y2="{y + 6}" '
                   f'stroke="var(--text)"/><text x="{x(v):.1f}" y="{y + 18}" '
                   f'text-anchor="middle">{v}</text>')  # fmt: skip
    return "".join(out), y + 24 - y0


def load() -> tuple[dict, dict]:
    """Each text's total rate and group, the first wave's twelve texts and the second's eighteen."""
    rates, groups = {}, {}
    for path in (W1, W2):
        for n, t in json.loads(path.read_text())["texts"].items():
            rates[n], groups[n] = t["per_10k"]["all"], t["group"]
    return rates, groups


def figure() -> str:
    rates, groups = load()
    body, h = panel(rates, groups, "Anachronisms per 10,000 words, every kind", 0, LABEL)
    n = {g: sum(1 for v in groups.values() if v == g) for g, *_ in GROUPS}
    above = sum(1 for k, v in rates.items() if groups[k] == "genuine"
                and v < rates["book_of_mormon"])  # fmt: skip
    return (
        '<figure class="fig"><h4>Where the book falls among 30 texts</h4>'
        '<p class="sub">One dot per text, each read against the place and time it claims. Hover a '
        "dot for its name.</p>"
        f'<svg viewBox="0 0 640 {h + 6:.0f}" width="100%" role="img" aria-label="Dot plot of '
        "anachronisms per 10,000 words for genuine ancient texts, pseudepigrapha, fakes, a novel "
        f'and the Book of Mormon">{body}</svg>'
        f"<figcaption>{n['genuine']} genuine texts, {n['pseudepigraphon']} pseudepigrapha, "
        f"{n['decoy']} fakes, one novel set in its own time. The book is above {above} of the "
        f"{n['genuine']} genuine texts. Hesiod and Hone are counted here with their editors' notes "
        "(see below). One AI model coded every item (simulated judging). Sources: "
        "data/lab/setting/ancient_anachronisms/result.json and "
        "ancient_anachronisms_wave2/result.json.</figcaption></figure>"
    )
