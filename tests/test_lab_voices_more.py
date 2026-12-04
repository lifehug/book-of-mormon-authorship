"""BOM-121 What's left: letter parsing, pair kinds, kappa, the Hilton texts and the spreads."""

import numpy as np

from lab import voices_more as V
from metadata import config

CFG = config.load()
M = CFG["lab"]["voices_more"]

NOVEL = """LETTER I.

MISS HOWE, TO MISS CLARISSA HARLOWE

I write to you in haste and in some fear.

LETTER II.

THE SAME, IN CONTINUATION

And more of the same matter here.

LETTER III.

MR. LOVELACE, TO JOHN BELFORD, ESQ.

The lady is mine.

LETTER IV.

A STRANGER, TO NOBODY

Nobody knows who wrote this.
"""

SIGNED = """To Dr LEWIS.

DOCTOR,
The pills are good for nothing.
Your affectionate MATT.
BRAMBLE GLOUCESTER, April 2.

To Sir WATKIN PHILLIPS, Bart.

Dear Phillips, We are going.
Yours ever, JER.
MELFORD
"""


def test_parse_letters_by_heading_with_continuation_and_unassigned() -> None:
    spec = {"start": r"^LETTER [IVXLC]+\.?\s*$", "mode": "head",
            "writers": [["clarissa", "CLARISSA"], ["anna_howe", "MISS HOWE"],
                        ["lovelace", "LOVELACE"]]}  # fmt: skip
    by, counts = V.parse_letters(NOVEL, spec, M["same"], M["stop"])
    assert by["anna_howe"][:3] == ["i", "write", "to"]
    assert "more" in by["anna_howe"]  # "the same, in continuation" keeps the writer before
    assert by["lovelace"] == ["the", "lady", "is", "mine"]
    assert "clarissa" not in by  # the recipient is not the writer
    assert counts["unassigned_letters"] == 1 and counts["letters"] == 4


def test_parse_letters_by_signature_across_line_breaks() -> None:
    spec = M["novels"]["humphry_clinker"]
    by, counts = V.parse_letters(SIGNED, spec, M["same"], M["stop"])
    assert set(by) == {"bramble", "jery"}
    assert counts.get("unassigned_letters", 0) == 0


def test_pair_kinds_split_who_and_where() -> None:
    k = V.pair_kinds([("mormon", "Alma"), ("mormon", "Helaman"), ("alma", "Alma"),
                      ("samuel", "Helaman")])  # fmt: skip
    assert (("mormon", "Alma"), ("mormon", "Helaman")) in k["same_who_other_where"]
    assert (("alma", "Alma"), ("mormon", "Alma")) in k["other_who_same_where"]
    assert len(k["other_both"]) == 3


def test_kappa() -> None:
    assert V.kappa(list("aabb"), list("aabb")) == 1.0
    assert abs(V.kappa(list("abab"), list("aabb"))) < 1e-9


def test_texts_of_spreads_texts_evenly() -> None:
    w = [str(i) for i in range(100)]
    t = V.texts_of(w, 10, 3)
    assert [x[0] for x in t] == ["0", "40", "90"]
    assert V.texts_of(w, 60, 3) == []


def test_cos_spread() -> None:
    a, b = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    assert V.cos_spread([a, a]) == 0.0 and V.cos_spread([a, b]) == 1.0


def test_settings_are_in_the_config() -> None:
    assert 0.5 < M["letters_known_bar"] <= 1 and 0.5 < M["known_isaiah_bar"] <= 1
    assert all(s["mode"] in ("head", "sig") for s in M["novels"].values())
