"""BOM-137: each text's 'things' rate before and after the translation-word rule.

Reads data/lab/setting/anachronism_rules/translation_words.json (simulated judging by an AI model).
"""

import json
from pathlib import Path

SRC = Path("data/lab/setting/anachronism_rules/translation_words.json")
GROUPS = [
    ("genuine", "Genuine ancient texts"),
    ("pseudepigraphon", "Books claiming to be older than they are"),
    ("own_time", "Bible-style book of its own time"),
    ("decoy", "Known fakes"),
    ("book", "Book of Mormon"),
]


def figure() -> str:
    r = json.loads(SRC.read_text())
    texts = r["texts"]
    rows = []
    for g, label in GROUPS:
        members = sorted(
            ((k, v) for k, v in texts.items() if v["group"] == g),
            key=lambda kv: -kv[1]["per_10k"]["before"],
        )
        if members:
            rows.append(("head", label, None))
            rows += [("row", k, v) for k, v in members]
    top = max(v["per_10k"]["before"] for v in texts.values())
    x0, x1, rh = 210, 600, 14
    h = 26 + rh * len(rows) + 30

    def px(v: float) -> float:
        return x0 + (x1 - x0) * v / top

    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Things per 10,000 '
        'words for each text, before and after the translation-word rule">'
    ]
    y = 22
    for kind, name, v in rows:
        if kind == "head":
            out.append(f'<text x="8" y="{y + 10}" font-weight="700">{name}</text>')
            y += rh
            continue
        b, a = v["per_10k"]["before"], v["per_10k"]["after"]
        book = v["group"] == "book"
        col = "var(--s3)" if book else "var(--s1)"
        label = name.replace("_", " ")
        out.append(
            f'<text x="{x0 - 8}" y="{y + 10}" text-anchor="end" font-size="11"'
            f"{' font-weight=' + chr(34) + '700' + chr(34) if book else ''}>{label}</text>"
        )
        out.append(
            f'<line x1="{px(a):.1f}" x2="{px(b):.1f}" y1="{y + 6}" y2="{y + 6}" '
            'stroke="var(--neutral)" stroke-width="2"/>'
            f'<circle cx="{px(b):.1f}" cy="{y + 6}" r="3.5" fill="var(--surface)" '
            'stroke="var(--neutral)"/>'
            f'<circle cx="{px(a):.1f}" cy="{y + 6}" r="4" fill="{col}">'
            f"<title>{label}: {b} before, {a} after</title></circle>"
        )
        y += rh
    for t in (0, 25, 50, 75, 100):
        if t <= top:
            out.append(
                f'<line x1="{px(t):.1f}" x2="{px(t):.1f}" y1="18" y2="{y}" '
                'stroke="var(--line)"/>'
                f'<text x="{px(t):.1f}" y="{y + 14}" text-anchor="middle">{t}</text>'
            )
    out.append(
        f'<text x="{(x0 + x1) / 2}" y="{y + 28}" text-anchor="middle">things per 10,000 '
        "words</text></svg>"
    )
    return (
        '<figure class="fig"><h4>Letting a translation word stand for a native thing</h4>'
        "<p class=\"sub\">Each text's rate of things the story's people have. Hollow: as counted "
        'in step 3. Filled: after the rule lets a word like "horse" or "sword" name a native '
        "thing it resembles, applied to every text alike.</p>"
        + "".join(out)
        + "<figcaption>Simulated judging by an AI model. The rule is generous to every text; "
        "the order mostly holds.</figcaption></figure>"
    )
