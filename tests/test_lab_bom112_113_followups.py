"""BOM-112 and BOM-113 follow-ups (2026-12-04): parsing, kappa, Israel sample, prompt swap."""

import pytest

from lab import anachronisms as an
from lab import anachronisms_more as more
from lab import dalechecklist_bibleworld as bw
from lab import dalechecklist_coding as coding
from lab import dalechecklist_israel as il
from metadata import config


def test_bibleworld_parse_needs_every_code_once():
    assert bw.parse("F01 | yes | x\nF02 | No | y", 2) == ["yes", "no"]
    assert bw.parse("F01 | yes\nF01 | no\nF02 | no", 2) is None
    assert bw.parse("F01 | yes", 2) is None
    assert bw.parse("**F01** | **unclear** | z\nF02 | yes |", 2) == ["unclear", "yes"]


def test_kappa_multiclass():
    assert bw.kappa(["a", "b", "a", "b"], ["a", "b", "a", "b"]) == 1.0
    assert bw.kappa(["a", "a", "b", "b"], ["a", "b", "a", "b"]) == 0.0
    assert bw.kappa([], []) is None


def test_bibleworld_batches_cover_items_and_planted_once():
    cfg = config.load()
    ids = [i for b in bw.batches(cfg) for i in b]
    assert sorted(ids) == sorted([*coding.ADDED, *bw.PLANTED])
    assert all(len(b) <= bw.settings(cfg)["batch"] for b in bw.batches(cfg))
    assert {v[1] for v in bw.PLANTED.values()} == {"yes", "no"}


def test_israel_lines_and_sample_shape():
    rows = il.parse_lines("political | Kings rule.\nnoise\nReligious | Priests sacrifice.")
    assert rows == [("political", "Kings rule."), ("religious", "Priests sacrifice.")]
    assert il.parse_lines("nothing here") is None
    merged = [(c, f"{c} {k}") for c in il.CATS for k in range(5)]
    s = il.sample(merged, [3, 3, 3, 3, 3, 6], 1)
    assert len(s["items"]) == 3 * 5 + 5
    assert s["shortfall"] == {"technological_misc": 1}
    assert s == il.sample(merged, [3, 3, 3, 3, 3, 6], 1)


def test_setting_swap_replaces_only_setting_and_scale():
    old = "the Americas, somewhen"
    p = an._prompt(old, "horses", ["a passage"])
    q = more.swap(p, old, "the Great Lakes, then")
    assert "the Great Lakes, then" in q and old not in q
    assert more.SCALE_REGION in q and an.SCALE_TEXT not in q
    assert "a passage" in q and "horses" in q
    with pytest.raises(ValueError):
        more.swap(p, "not there", "x")


def test_known_setting_items_use_the_region_scale():
    for name, known in more.KNOWN_SETTING.items():
        assert len(known) == 12
        assert set(known.values()) <= set(more.CODES_REGION)
        assert more.setting_text(config.load(), name)


def test_eastern_setting_is_bom137s_wording():
    cfg = config.load()
    assert (
        more.setting_text(cfg, "eastern_north_america")
        == (cfg["lab"]["anachronism_rules"]["second_setting"]["setting"])
    )
