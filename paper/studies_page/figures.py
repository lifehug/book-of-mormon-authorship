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


FIGURES = {"bom120": bom120, "bom120b": bom120b}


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
