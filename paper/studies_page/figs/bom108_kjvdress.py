"""BOM-108: with every list in King James spelling, where the book's names fall between
recombined King James names (the 1820s model) and real Hebrew names, on the two measures of the
Hebrew comparison: the share sent to rendered Hebrew names that are not in the Bible, and the
share within one letter or splice of one. Controls: Eri's invented names and shuffled letters."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

RESULT = Path("data/lab/names/render.json")
ROWS = (
    ("kjv_held_out_real", "Real King James names", "real Hebrew names, held out", "var(--s2)"),
    ("book_of_mormon", "Book of Mormon", "its non-biblical names", "var(--s1)"),
    ("kjv_splices", "King James names recombined", "the 1820s model", "var(--neutral)"),
    ("eri", "The Chronicles of Eri (1822)", "invented names", "var(--s3)"),
    (
        "book_of_mormon_letters_shuffled",
        "Book of Mormon, shuffled",
        "the same letters, scrambled",
        "var(--neutral)",
    ),
)


def _dots():
    spec = importlib.util.spec_from_file_location(
        "figs__bom108_dots", Path(__file__).parent / "_bom108_dots.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def figure() -> str:
    res = json.loads(RESULT.read_text())
    nb = res["not_biblical"]
    ratio = nb["ratio_hebrew_not_biblical_over_hebrew_plus_kjv"]
    near = {k: v["share"] for k, v in nb["close_to_hebrew_not_biblical"].items()}
    rows = [
        (label, sub, col, ratio[key], near[key], key == "book_of_mormon")
        for key, label, sub, col in ROWS
    ]
    bands = tuple(
        (m["kjv_splices"][0], m["kjv_held_out_real"][0], "between recombined and real names")
        for m in (ratio, near)
    )
    svg = _dots().panels(
        rows,
        (
            ("Sent to Hebrew not in the Bible", "of names sent to it or to King James"),
            ("Near a Hebrew name not in the Bible", "within one letter or one splice"),
        ),
        (1.0, 0.35),
        ((0, 0.25, 0.5, 0.75, 1.0), (0, 0.1, 0.2, 0.3)),
        bands,
        aria="Two panels. On both, the Book of Mormon's names fall between recombined King "
        "James names and real King James names, and their ranges overlap the recombined names.",
    )
    return (
        '<figure class="fig"><h4>Between recombined Bible names and real Hebrew names</h4>'
        '<p class="sub">Every list in King James spelling. The grey band runs from the recombined '
        "names to the real ones. Real Hebrew names reach Hebrew names outside the Bible more "
        "often than names pieced together from Bible names do.</p>"
        + svg
        + "<figcaption>Dots are the "
        "middle values, lines 95% ranges. Real King James names are names held out of the "
        "King James list, so they are real Hebrew names in King James spelling. Recombined "
        f"names: {res['settings']['splices_n']:,} built from the start of one King James name "
        "and the end of another. From "
        "data/lab/names/render.json.</figcaption></figure>"
    )
