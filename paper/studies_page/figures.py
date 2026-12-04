"""Figures for the Studies page, drawn from result files (never from numbers typed by hand).

Each function returns an HTML ``<figure>`` with an inline SVG, styled by lifehug.com's post.css
(series colours ``--s1`` blue and ``--s3`` magenta). A section of paper/blog-tests.md places one
with a marker line ``<!-- fig:NAME -->``.
"""

from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

MOSIAH = Path("data/lab/reruns/mosiah_priority")
T, W = "var(--s1)", "var(--s3)"  # "therefore" blue, "wherefore" magenta
DICTATION = ["Mosiah", "Alma", "Helaman", "3 Nephi", "4 Nephi", "Mormon", "Ether", "Moroni",
             "1 Nephi", "2 Nephi", "Jacob", "Enos", "Jarom", "Omni", "Words of Mormon"]  # fmt: skip
TICKS = [(1828, 7, "Jul 1828"), (1829, 1, "Jan 1829"), (1829, 7, "Jul 1829"),
         (1830, 1, "Jan 1830"), (1830, 7, "Jul 1830"), (1831, 1, "Jan 1831")]  # fmt: skip
SMALL_PLATES = {"1 Nephi", "2 Nephi", "Jacob", "Enos", "Jarom", "Omni", "Words of Mormon"}


def _legend() -> str:
    return ('<div class="legend"><span><i style="background:var(--s1)"></i>"therefore"</span>'
            '<span><i style="background:var(--s3)"></i>"wherefore"</span></div>')  # fmt: skip


def _books_svg() -> str:
    """The book in dictation order: one row per book, its share of each word, and the switch."""
    rows = json.loads((MOSIAH / "metcalfe.json").read_text())["table1_1830_whole_books"]["rows"]
    x0, bw, rh, top = 112, 330, 20, 26
    h = top + rh * len(DICTATION) + 26
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Each book of the '
        'Book of Mormon in dictation order, with its share of therefore and wherefore">'
    ]
    out.append(f'<text x="{x0}" y="14" font-weight="700">Each book, in the order dictated</text>'
               f'<text x="{x0 + bw + 8}" y="14" fill="var(--text-3)">uses</text>')  # fmt: skip
    for k, b in enumerate(DICTATION):
        t, w = rows[b]["ours"]
        n = t + w
        y = top + k * rh
        share = w / n if n else 0
        out.append(f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end">{b}</text>')
        out.append(f'<rect x="{x0}" y="{y + 3}" width="{bw * (1 - share):.1f}" height="13" '
                   f'fill="{T}"/>')  # fmt: skip
        out.append(f'<rect x="{x0 + bw * (1 - share):.1f}" y="{y + 3}" width="{bw * share:.1f}" '
                   f'height="13" fill="{W}"/>')  # fmt: skip
        out.append(f'<text x="{x0 + bw + 8}" y="{y + 13}" fill="var(--text-2)">{t} / {w}</text>')
    note = x0 + bw + 78
    ky = top + DICTATION.index("Ether") * rh
    out.append(
        f'<line x1="{x0}" x2="{x0 + bw}" y1="{ky + 1}" y2="{ky + 1}" stroke="var(--text)" '
        'stroke-dasharray="3 3"/>'
    )
    out.append(
        f'<text x="{note}" y="{ky + 13}" font-weight="700">&#8592; switch, in Ether</text>'
        f'<text x="{note + 12}" y="{ky + 27}" fill="var(--text-3)">late May 1829</text>'
    )
    s0 = top + DICTATION.index("1 Nephi") * rh
    s1 = top + len(DICTATION) * rh
    out.append(
        f'<line x1="{note}" x2="{note}" y1="{s0 + 3}" y2="{s1 - 4}" stroke="var(--neutral)"/>'
        f'<text x="{note + 8}" y="{s0 + 16}">the small plates,</text>'
        f'<text x="{note + 8}" y="{s0 + 30}">dictated last,</text>'
        f'<text x="{note + 8}" y="{s0 + 44}" fill="var(--text-3)">June 1829</text>'
    )
    out.append(
        f'<text x="{note}" y="{top + 13}" fill="var(--text-3)">April 1829, after</text>'
        f'<text x="{note}" y="{top + 27}" fill="var(--text-3)">the lost 116 pages</text>'
    )
    out.append("</svg>")
    return "".join(out)


def _pair_svg() -> str:
    """Foster's pair, book by book in dictation order (1830 counts)."""
    res = json.loads((MOSIAH / "whoso.json").read_text())
    rows = res["foster_as_printed"]
    books = [b for b in DICTATION if b in rows]
    x0, bw, rh, top = 112, 330, 20, 26
    h = top + rh * len(books) + 10
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Each book in '
        'dictation order with its share of whosoever and whoso">'
    ]
    out.append(f'<text x="{x0}" y="14" font-weight="700">Each book, in the order dictated</text>'
               f'<text x="{x0 + bw + 8}" y="14" fill="var(--text-3)">uses</text>')  # fmt: skip
    for k, b in enumerate(books):
        e, later = rows[b]["ours_1830"]
        n = e + later
        y = top + k * rh
        share = later / n if n else 0
        out.append(f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end">{b}</text>')
        out.append(f'<rect x="{x0}" y="{y + 3}" width="{bw * (1 - share):.1f}" height="13" '
                   f'fill="{T}"/>')  # fmt: skip
        out.append(f'<rect x="{x0 + bw * (1 - share):.1f}" y="{y + 3}" width="{bw * share:.1f}" '
                   f'height="13" fill="{W}"/>')  # fmt: skip
        out.append(
            f'<text x="{x0 + bw + 8}" y="{y + 13}" fill="var(--text-2)">{e} / {later}</text>'
        )
    note = x0 + bw + 78
    hy = top + books.index("Helaman") * rh
    out.append(
        f'<text x="{note}" y="{hy + 13}" font-weight="700">&#8592; switch, in Helaman</text>'
        f'<text x="{note + 12}" y="{hy + 27}" fill="var(--text-3)">early May 1829</text>'
    )
    ey = top + books.index("Ether") * rh
    out.append(
        f'<text x="{note}" y="{ey + 13}" fill="var(--text-3)">(therefore/wherefore</text>'
        f'<text x="{note}" y="{ey + 27}" fill="var(--text-3)">switches here, in Ether)</text>'
    )
    out.append("</svg>")
    return "".join(out)


def bom120b() -> str:
    res = json.loads((MOSIAH / "whoso.json").read_text())
    d = res["without_quoted_chapters"]["dictation_order"]
    return (
        '<figure class="fig"><h4>A second habit: "whosoever", then "whoso"</h4>'
        '<p class="sub">Each book in the order dictated, with its share of the two words.</p>'
        '<div class="legend"><span><i style="background:var(--s1)"></i>"whosoever"</span>'
        '<span><i style="background:var(--s3)"></i>"whoso"</span></div>'
        + _pair_svg()
        + "<figcaption>Without the long Bible quotations, "
        + f'"whoso" is {d["share_before"]:.1%} of the '
        f"two words before the break and {d['share_after']:.0%} after. Books with neither word are "
        "left out. 1830 edition.</figcaption></figure>"
    )


def _day(s: str) -> dt.date:
    return dt.date.fromisoformat(s)


def _revelations_svg() -> str:
    """Joseph Smith's revelations on a date axis: one square per use of either word."""
    rv = json.loads((MOSIAH / "revelations.json").read_text())["revelations"]
    rv = [r for r in rv if not r["other_author"] and (r["therefore"] or r["wherefore"])]
    a, b = dt.date(1828, 6, 1), dt.date(1831, 1, 15)
    x0, x1, base = 20, 620, 150

    def x(d: dt.date) -> float:
        return x0 + (x1 - x0) * (d - a).days / (b - a).days

    out = [
        '<svg viewBox="0 0 640 196" width="100%" role="img" aria-label="Joseph Smith\'s '
        "revelations from July 1828 to December 1830, each use of therefore or wherefore marked "
        'on its date">'
    ]
    d1, d2 = x(dt.date(1829, 4, 7)), x(dt.date(1829, 6, 30))
    out.append(
        f'<rect x="{d1:.1f}" y="34" width="{d2 - d1:.1f}" height="{base - 34}" '
        'fill="var(--surface-2)"/>'
    )
    out.append(
        f'<text x="{(d1 + d2) / 2:.1f}" y="14" text-anchor="middle" font-size="11">'
        "the book dictated</text>"
    )
    out.append(
        f'<text x="{(d1 + d2) / 2:.1f}" y="27" text-anchor="middle" font-size="11" '
        'fill="var(--text-3)">Apr-Jun 1829</text>'
    )
    ks = x(dt.date(1829, 5, 25))
    out.append(
        f'<line x1="{ks:.1f}" x2="{ks:.1f}" y1="34" y2="{base}" stroke="var(--text)" '
        'stroke-dasharray="3 3"/>'
    )
    out.append(
        f'<text x="{ks - 5:.1f}" y="60" text-anchor="end" font-size="11">the book\'s switch</text>'
    )
    pr = x(dt.date(1830, 3, 26))
    out.append(
        f'<line x1="{pr:.1f}" x2="{pr:.1f}" y1="30" y2="{base}" stroke="var(--neutral)"/>'
        f'<text x="{pr + 4:.1f}" y="40" font-size="11">book printed</text>'
    )
    out.append(f'<line x1="{x0}" x2="{x1}" y1="{base}" y2="{base}" stroke="var(--text)"/>')
    for yr, mo, lab in TICKS:
        tx = x(dt.date(yr, mo, 1))
        out.append(
            f'<line x1="{tx:.1f}" x2="{tx:.1f}" y1="{base}" y2="{base + 5}" stroke="var(--text)"/>'
            f'<text x="{tx:.1f}" y="{base + 18}" text-anchor="middle">{lab}</text>'
        )
    used: dict[int, int] = {}
    for r in sorted(rv, key=lambda r: r["date"]):
        cx = round(x(_day(r["date"])))
        while used.get(cx, 0):
            cx += 8
        used[cx] = 1
        cells = [T] * r["therefore"] + [W] * r["wherefore"]
        for k, c in enumerate(cells):
            out.append(
                f'<rect x="{cx - 3}" y="{base - 9 - 8 * k}" width="7" height="7" fill="{c}">'
                f"<title>{r['title']}: therefore {r['therefore']}, wherefore "
                f"{r['wherefore']}</title></rect>"
            )
    out.append("</svg>")
    return "".join(out)


def bom120() -> str:
    rv = json.loads((MOSIAH / "revelations.json").read_text())["periods"]
    be, af = rv["before"], rv["after"]
    return (
        '<figure class="fig"><h4>The switch, in the book and in his revelations</h4>'
        '<p class="sub">Top: the Book of Mormon in the order it was dictated. Bottom: Joseph '
        "Smith's revelations, each use of either word marked on its date.</p>"
        + _legend()
        + _books_svg()
        + _revelations_svg()
        + f'<figcaption>Revelations before June 1829: "therefore" {be["therefore"]}, "wherefore" '
        f"{be['wherefore']} ({be['revelations']} revelations). June 1829 to December 1830: "
        f"{af['therefore']} and {af['wherefore']} ({af['revelations']}). Book: 1830 edition. "
        "Revelations: Revelation Book 1, dated by the Joseph Smith Papers. Hover a square for its "
        "revelation.</figcaption></figure>"
    )


def bom120c() -> str:
    """How sharp and how strong each text's switch is: the book against translators and authors."""
    r = json.loads((MOSIAH / "translators.json").read_text())
    lib = r["library"]
    tgt = r["bom_targets"]["therefore_wherefore"]
    w, h, x0, y0, pw, ph = 640, 300, 56, 20, 540, 230

    def px(sharp: float) -> float:
        return x0 + pw * sharp

    def py(strength: float) -> float:
        return y0 + ph * (1 - min(strength, 1.0))

    out = [
        f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Sharpness and '
        "strength of the therefore/wherefore switch in the Book of Mormon, ten Bible "
        'translations, and library translations and original works">'
    ]
    out.append(
        f'<rect x="{px(tgt["sharpness"]):.1f}" y="{py(1):.1f}" '
        f'width="{px(1) - px(tgt["sharpness"]):.1f}" '
        f'height="{py(tgt["deviance_per_occurrence"]) - py(1):.1f}" fill="var(--surface-2)"/>'
    )
    out.append(
        f'<line x1="{x0}" x2="{x0 + pw}" y1="{y0 + ph}" y2="{y0 + ph}" '
        'stroke="var(--text)"/>'
        f'<line x1="{x0}" x2="{x0}" y1="{y0}" y2="{y0 + ph}" stroke="var(--text)"/>'
    )
    for v in (0, 0.25, 0.5, 0.75, 1):
        out.append(
            f'<text x="{px(v):.1f}" y="{y0 + ph + 15}" text-anchor="middle">{v:g}</text>'
            f'<text x="{x0 - 6}" y="{py(v) + 4:.1f}" text-anchor="end">{v:g}</text>'
        )
    out.append(
        f'<text x="{x0 + pw / 2}" y="{h - 4}" text-anchor="middle">how sharp: share '
        "after the break minus share before</text>"
    )
    out.append(
        f'<text x="14" y="{y0 + ph / 2}" text-anchor="middle" '
        f'transform="rotate(-90 14 {y0 + ph / 2})">how strong</text>'
    )
    originals = json.loads((MOSIAH / "result.json").read_text())["library"]["works"]
    fits = [("none", f) for f in originals]
    fits += [("none", f) for f in lib["matched_originals"]["therefore_wherefore"]["fits"]]
    fits += [("var(--neutral)", f) for f in lib["translations"]["therefore_wherefore"]["fits"]]
    for fill, f in fits:
        out.append(
            f'<circle cx="{px(f["sharpness"]):.1f}" '
            f'cy="{py(f["deviance_per_occurrence"]):.1f}" r="3" fill="{fill}" '
            'stroke="var(--neutral)"/>'
        )
    for b in r["bibles"].values():
        o = b["therefore_wherefore"]["order"]
        out.append(
            f'<circle cx="{px(o["sharpness"]):.1f}" cy="{py(o["deviance_per_occurrence"]):.1f}"'
            f' r="5" fill="{T}"><title>{b["translator"]}, {b["year"]}: sharpness '
            f"{o['sharpness']}</title></circle>"
        )
    near = max(
        originals,
        key=lambda f: min(
            f["sharpness"] / tgt["sharpness"],
            f["deviance_per_occurrence"] / tgt["deviance_per_occurrence"],
        ),
    )
    nx, ny = px(near["sharpness"]), py(near["deviance_per_occurrence"])
    out.append(
        f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="4" fill="none" stroke="var(--text)"/>'
        f'<text x="{nx + 2:.1f}" y="{ny + 18:.1f}" text-anchor="middle">nearest book: '
        f"Paine, Political Miscellanies ({near['year']})</text>"
    )
    bx, by = px(tgt["sharpness"]), py(tgt["deviance_per_occurrence"])
    out.append(
        f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="7" fill="{W}"/>'
        f'<text x="{bx - 10:.1f}" y="{by + 4:.1f}" text-anchor="end" '
        'font-weight="700">Book of Mormon</text>'
    )
    js = r["bibles"].get("julia_smith_1876", {}).get("therefore_wherefore", {}).get("order")
    if js:
        jx, jy = px(js["sharpness"]) - 8, py(js["deviance_per_occurrence"]) - 8
        out.append(
            f'<text x="{jx:.1f}" y="{jy:.1f}" text-anchor="end">Julia Smith\'s Bible '
            "(Old to New Testament)</text>"
        )
    out.append("</svg>")
    t = lib["translations"]["therefore_wherefore"]
    m = lib["matched_originals"]["therefore_wherefore"]
    return (
        '<figure class="fig"><h4>Do translators switch like this?</h4>'
        '<p class="sub">Each text\'s single best break between "therefore" and "wherefore". '
        "Shaded: as sharp and as strong as the Book of Mormon, or more.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Book of Mormon</span>'
        '<span><i style="background:var(--s1)"></i>Bible translations</span>'
        '<span><i style="background:var(--neutral)"></i>library translations</span>'
        '<span><i style="border:1px solid var(--neutral)"></i>library originals</span></div>'
        + "".join(out)
        + f"<figcaption>As sharp and strong as the book: Bible translations 0 of "
        f"{len(r['bibles'])}, library translations {t['as_sharp_and_strong']} of "
        f"{t['with_enough_occurrences']}, single-author originals 0 of {len(originals)}, and "
        f"originals matched to the translations {m['as_sharp_and_strong']} of "
        f"{m['with_enough_occurrences']}. Strength: how much better one break fits than one "
        "rate, per use.</figcaption></figure>"
    )


LABELS = {"therefore_wherefore": "therefore / wherefore", "whosoever_whoso": "whosoever / whoso",
          "while_whilst": "while / whilst", "among_amongst": "among / amongst",
          "toward_towards": "toward / towards", "said_unto_to": "said unto / said to",
          "hath_has": "hath / has", "doth_does": "doth / does", "ye_you_subject": "ye / you",
          "upon_on": "upon / on", "afterward_afterwards": "afterward / afterwards",
          "spake_spoke": "spake / spoke", "saith_says": "saith / says"}  # fmt: skip
GROUPS = [
    ("library_600", "Long single-author books"),
    ("translations", "Library translations"),
    ("matched_originals", "Originals matched to them"),
    ("bibles", "English Bibles"),
]


def bom120d() -> str:
    """Every filler pair in the book, and how often other texts switch on two pairs."""
    r = json.loads((MOSIAH / "fillers.json").read_text())
    pairs = r["book"]["whole"]["pairs"]
    bars, need = r["bars"], r["settings"]["min_uses"]
    rows = sorted(pairs.items(), key=lambda kv: -kv[1]["dictation_order"]["sharpness"])
    x0, bw, rh, top = 170, 360, 20, 30
    h = top + rh * len(rows) + 24
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="How sharply each '
        'filler-word pair switches in the Book of Mormon, in dictation order">'
    ]
    out.append(
        f'<text x="{x0}" y="14" font-weight="700">How sharp the switch is, in dictation '
        "order</text>"
    )
    for k, (name, v) in enumerate(rows):
        d = v["dictation_order"]
        y = top + k * rh
        ok = d["n"] >= need
        fill = (
            W
            if d["sharpness"] >= bars["lower"]["sharpness"] and ok
            else ("var(--s1)" if ok else "var(--surface-2)")
        )
        out.append(
            f'<text x="{x0 - 8}" y="{y + 13}" text-anchor="end" '
            f'fill="{"var(--text)" if ok else "var(--text-3)"}">{LABELS.get(name, name)}'
            "</text>"
        )
        out.append(
            f'<rect x="{x0}" y="{y + 3}" width="{max(bw * d["sharpness"], 1):.1f}" '
            f'height="13" fill="{fill}"/>'
        )
        note = f"{d['n']} uses" + ("" if ok else ", too few")
        if name in ("therefore_wherefore", "whosoever_whoso"):
            b = v["break"]
            note += f", breaks in {b['book']}"
        out.append(
            f'<text x="{x0 + bw * max(d["sharpness"], 0) + 6:.1f}" y="{y + 13}" '
            f'fill="var(--text-3)" font-size="11">{note}</text>'
        )
    for key in ("strict", "lower"):
        bx = x0 + bw * bars[key]["sharpness"]
        out.append(
            f'<line x1="{bx:.1f}" x2="{bx:.1f}" y1="{top - 4}" y2="{h - 22}" '
            'stroke="var(--text)" stroke-dasharray="2 3"/>'
        )
    out.append(
        f'<text x="{x0}" y="{h - 6}" fill="var(--text-3)" font-size="11">0 = no change; '
        "1 = a complete switch. Dashed lines: the two bars.</text>"
    )
    out.append("</svg>")
    g = r["groups"]
    trs = "".join(
        f'<tr><td>{lab}</td><td class="num">{g[k]["main"]["all"]["texts"]}</td>'
        f'<td class="num">{g[k]["main"]["all"]["lower_2+"][0]}</td></tr>'
        for k, lab in GROUPS
        if k in g
    )
    return (
        '<figure class="fig"><h4>Not just two words: thirteen filler pairs</h4>'
        '<p class="sub">Each pair of interchangeable words, checked the same way in every text. '
        "Magenta: as sharp as the book's whoso switch or sharper.</p>"
        + "".join(out)
        + '<div class="tablewrap"><table><tr><th>Texts</th><th class="num">read</th>'
        '<th class="num">with two sharp switches</th></tr>'
        + trs
        + '<tr><td><b>Book of Mormon</b></td><td class="num">1</td><td class="num"><b>yes</b>'
        "</td></tr></table></div>"
        "<figcaption>A pair is read where a text uses it at least "
        f"{need} times. The four other texts with two sharp switches are all volumes by more "
        "than one hand (two translators of Rabelais; Böhme's translators; Burnet's two halves; "
        "Hooker bound with Walton's life of him).</figcaption></figure>"
    )


FIGURES = {"bom120": bom120, "bom120b": bom120b, "bom120c": bom120c, "bom120d": bom120d}


def _figure(name: str) -> str:
    """A figure by name: one defined here, or ``figs/<name>.py`` with a ``figure()`` function."""
    if name in FIGURES:
        return FIGURES[name]()
    import importlib.util

    path = Path(__file__).parent / "figs" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"figs_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.figure()


def place(html_text: str) -> str:
    """Replace each ``<!-- fig:NAME -->`` marker with its figure."""
    return re.sub(r"<!-- fig:(\w+) -->", lambda m: _figure(m.group(1)), html_text)
