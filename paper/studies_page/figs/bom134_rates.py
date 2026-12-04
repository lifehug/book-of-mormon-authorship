"""BOM-134: anachronisms per 10,000 words in each text, split into things in the story and
translators' words, with the 95% range of the total. Numbers from the BOM-134 result file."""

from __future__ import annotations

import json
from pathlib import Path

RESULT = Path("data/lab/setting/ancient_anachronisms/result.json")
STORY, WORD = "var(--s1)", "var(--neutral)"
GROUPS = [
    ("genuine", "Genuine ancient texts"),
    ("own_time", "Set in its own time"),
    ("decoy", "Known fakes"),
    ("book", "The book"),
]
NAMES = {
    "kjv_ot_histories": "King James histories",
    "josephus_antiquities_1_11": "Josephus (Whiston)",
    "pope_iliad": "Iliad (Pope)",
    "pope_odyssey": "Odyssey (Pope)",
    "herodotus_beloe_1791": "Herodotus (Beloe)",
    "koran_sale": "Koran (Sale)",
    "mesoamerican_native": "Mesoamerican native texts",
    "ossian_macpherson": "Ossian",
    "chronicles_of_eri": "Chronicles of Eri",
    "spalding_manuscript": "Spalding manuscript",
    "late_war": "The Late War",
    "book_of_mormon": "Book of Mormon",
}


def _svg(texts: dict) -> str:
    x0, x1, top, rh, gh = 186, 560, 10, 19, 22
    hi = 160.0

    def x(v: float) -> float:
        return x0 + (x1 - x0) * v / hi

    rows = []
    for g, label in GROUPS:
        names = sorted((n for n, t in texts.items() if t["group"] == g),
                       key=lambda n: texts[n]["per_10k"]["all"])  # fmt: skip
        rows.append(("head", label))
        rows += [("text", n) for n in names]
    h = top + sum(gh if k == "head" else rh for k, _ in rows) + 44
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Anachronisms per '
        "10,000 words in seven genuine ancient texts, a novel set in its own time, three fakes "
        'and the Book of Mormon">'
    ]
    y = top
    for kind, val in rows:
        if kind == "head":
            out.append(f'<text x="8" y="{y + 15}" font-weight="700" fill="var(--text)">'
                       f"{val}</text>")  # fmt: skip
            y += gh
            continue
        t = texts[val]
        r, ci = t["per_10k"], t["ci95_per_10k"]["all"]
        s, w = r["in_the_story"], r["translation_word"]
        bold = ' font-weight="700" fill="var(--text)"' if val == "book_of_mormon" else ""
        out.append(f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end"{bold}>{NAMES[val]}</text>')
        tip = (f"<title>{NAMES[val]}: {s:.1f} in the story, {w:.1f} translators' words, "
               f"{r['all']:.1f} in all (95% range {ci[0]:.1f}-{ci[1]:.1f})</title>")  # fmt: skip
        out.append(f'<rect x="{x0}" y="{y + 4}" width="{x(s) - x0:.1f}" height="11" '
                   f'fill="{STORY}">{tip}</rect>')  # fmt: skip
        out.append(f'<rect x="{x(s):.1f}" y="{y + 4}" width="{x(s + w) - x(s):.1f}" height="11" '
                   f'fill="{WORD}">{tip}</rect>')  # fmt: skip
        out.append(f'<line x1="{x(ci[0]):.1f}" x2="{x(ci[1]):.1f}" y1="{y + 9.5}" '
                   f'y2="{y + 9.5}" stroke="var(--text-3)"/>')  # fmt: skip
        out.append(f'<text x="{max(x(ci[1]), x(r["all"])) + 6:.1f}" y="{y + 13}"{bold}>'
                   f"{r['all']:.1f}</text>")  # fmt: skip
        y += rh
    base = y + 6
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    for v in (0, 25, 50, 75, 100, 125, 150):
        out.append(
            f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{base}" y2="{base + 4}" '
            f'stroke="var(--text)"/><text x="{x(v):.1f}" y="{base + 16}" '
            f'text-anchor="middle">{v}</text>'
        )
    out.append(f'<text x="{(x0 + x1) / 2:.1f}" y="{base + 31}" text-anchor="middle" '
               'fill="var(--text-3)">per 10,000 words</text>')  # fmt: skip
    out.append("</svg>")
    return "".join(out)


def figure() -> str:
    res = json.loads(RESULT.read_text())
    texts = res["texts"]
    c = res["comparison"]["all"]
    lo, hi = c["genuine_range"]
    return (
        '<figure class="fig"><h4>Real ancient texts are not at zero, but they are low</h4>'
        '<p class="sub">Anachronisms per 10,000 words, each text read against the place and time '
        "it claims. The thin line is the 95% range of the total.</p>"
        '<div class="legend"><span><i style="background:var(--s1)"></i>a thing in the story'
        '</span><span><i style="background:var(--neutral)"></i>a translator\'s word for a known '
        "original</span></div>"
        + _svg(texts)
        + f"<figcaption>Genuine texts run from {lo:.1f} to {hi:.1f}; the book is at "
        f"{c['book']:.1f}. Every fake is above every genuine text. 140 passages of 300 words a "
        "text, less passages that are notes or front matter. One AI model coded every item "
        "(simulated judging). Source: data/lab/setting/ancient_anachronisms/result.json."
        "</figcaption></figure>"
    )
