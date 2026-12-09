"""BOM-108: the book's names against Late Period Egyptian names (Trismegistos), beside invented
names and shuffled letters, on the two measures: the share closest to the Late Period list among
all the sound lists, and the share within one sound of a Late Period name. Provisional while the
Trismegistos fetch is short of its last id; the subtitle says how far it has got."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

FINAL = Path("data/lab/names/late_period.json")
PROVISIONAL = Path("data/lab/names/late_period_provisional.json")
ROWS = (
    ("book_of_mormon", "Book of Mormon", "its non-biblical names", "var(--s1)"),
    ("eri", "The Chronicles of Eri (1822)", "invented names", "var(--s3)"),
    ("invented_pooled", "Spalding, Swift, Ossian", "invented names", "var(--s3)"),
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


def result() -> tuple[dict, Path]:
    path = FINAL if FINAL.exists() else PROVISIONAL
    return json.loads(path.read_text()), path


def figure() -> str:
    res, path = result()
    wide = res["wide"]
    share = wide["A_all_sound_lists"]["shares"]
    near = wide["C_near_matches"]["sounds"]
    lists = len(wide["A_all_sound_lists"]["sets"])
    rows = [
        (label, sub, col, share[key]["to_egyptian_late"], near[key]["near"], key == ROWS[0][0])
        for key, label, sub, col in ROWS
    ]
    svg = _dots().panels(
        rows,
        (
            ("Closest to the Late Period list", f"out of {lists} name lists"),
            ("Near a Late Period name", "within one sound"),
        ),
        (0.15, 0.15),
        ((0, 0.05, 0.1, 0.15), (0, 0.05, 0.1, 0.15)),
        aria="Two panels. The Book of Mormon's names reach the Late Period Egyptian list about as "
        "often as Eri's invented names and the shuffled letters do, on both measures.",
    )
    cov = res["coverage"]
    status = (
        f"Provisional: from {cov['ids_covered']:,} of about {cov['fetch_last_id']:,} "
        "Trismegistos records. "
        if cov["provisional"]
        else ""
    )
    lo, hi = res["lists"]["wide"]["window_bc_centuries"]
    return (
        '<figure class="fig"><h4>Late Period Egyptian names: no closer than invented ones</h4>'
        f'<p class="sub">{status}{res["lists"]["wide"]["name_forms"]:,} names of people '
        f"recorded in Egypt and Nubia, {hi}th to {lo}th century BC.</p>" + svg + "<figcaption>"
        "Dots are the middle values, lines 95% ranges. Every list is written in the same 26 "
        "sounds. Spalding, Swift and Ossian are pooled. From "
        f"{path.as_posix()}.</figcaption></figure>"
    )
