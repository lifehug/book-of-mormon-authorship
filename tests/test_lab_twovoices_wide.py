"""BOM-105 wider set: the new filter, the extensions and the reading's scoring (no model)."""

from lab import twovoices as tv
from lab import twovoices_wide as tw
from lab import voiceenc_more as vm
from metadata import config

PATTERN = config.load()["lab"]["two_voices_wide"]["vision_pattern"]


def test_novision_blanks_whole_paragraphs_that_name_a_vision():
    lines = ["We rode to Boston", "and held a meeting.", "", "That night I was taken off",
             "in vision and saw", "the new earth.", "", "We returned home."]  # fmt: skip
    got = tv.drop_visions(lines, PATTERN)
    assert got[:2] == lines[:2] and got[7] == lines[7]
    assert got[3:6] == ["", "", ""]
    assert len(got) == len(lines)  # line numbers kept


def test_novision_matches_any_case_and_old_spellings():
    for p in ("An ANGEL stood by", "it was shewn me", "I dreamed a dream", "I saw a light"):
        assert tv.drop_visions([p], PATTERN) == [""]
    assert tv.drop_visions(["We saw the town"], PATTERN) == ["We saw the town"]


def test_extensions_append_after_the_earlier_sources():
    for w, ext in tw.EXTENDED.items():
        old = vm.MORE[w]["ordinary"]
        assert ext["ordinary"][: len(old)] == old  # earlier chunks keep their numbers
        assert "novision" in ext["ordinary"][-1][3]
    assert set(tw.WRITERS) == set(vm.WRITERS)


def test_parse_takes_the_last_answer_line():
    assert tw.parse("It reads as a letter.\nANSWER: ORDINARY") == "ordinary"
    assert tw.parse("ANSWER: SCRIPTURE\n...on reflection\nANSWER: **unsure**") == "unsure"
    assert tw.parse("no answer here") is None


def test_kappa():
    a = ["p", "p", "o", "o"]
    assert tw.kappa(a, a) == 1.0
    assert tw.kappa(a, ["o", "o", "p", "p"]) == -1.0
    assert tw.kappa([], []) is None


def test_place_without_leaves_writers_out():
    g = {"per_writer": {"joseph_smith": {"gap_index": [0, 0.5, 1]},
                        "a": {"gap_index": [0, 0.4, 1]}, "b": {"gap_index": [0, 0.9, 1]},
                        "c": {"gap_index": [0, 0.6, 1]}}}  # fmt: skip
    r = tw.place_without(g, ("a",))
    assert r["others_range"] == [0.6, 0.9] and not r["typical"] and r["joseph_smith_rank"] == 3
    assert tw.place_without(g, ())["typical"]
