"""BOM-104 their-way reruns (lab.lectures_theirway) on tiny synthetic data."""

import math
import re

import numpy as np
import pytest

from lab import lectures_theirway as L
from metadata import config

T = {"phipps_skip_within": 1, "phipps_floor_cell": 1}


def test_split_counts_phipps_word_a():
    # Phipps pp. 28-29, the word "a": Pratt and Cowdery, median 13.5, lectures 8 -> 4 to 2.
    pratt, cowdery = [20, 14, 13, 13, 10, 6], [25, 22, 19, 14, 13, 12]
    med, (ah, bh, al, bl) = L.split_counts(pratt, cowdery)
    assert med == 13.5 and (ah, bh, al, bl) == (2, 4, 4, 2)
    assert L.word_odds(pratt, cowdery, 8, T) == 2


def test_split_counts_shares_ties_phipps_word_all():
    # Phipps pp. 29-31, "all": blocks on the median shared out; 4.67 to 1.33 for Pratt.
    pratt, cowdery = [10, 7, 5, 5, 4, 4], [7, 4, 2, 1, 0, 0]
    med, (ah, bh, _, _) = L.split_counts(pratt, cowdery)
    assert med == 4
    assert math.isclose(ah, 4 + 2 / 3) and math.isclose(bh, 1 + 1 / 3)
    assert math.isclose(L.word_odds(pratt, cowdery, 10, T), 3.5)


def test_word_odds_floor_and_skip():
    a, b = [9, 9, 9, 9, 9, 9], [1, 1, 1, 1, 1, 1]
    assert L.word_odds(a, b, 8, T) == 6  # 6 to 0, the zero floored at 1
    assert L.word_odds(a, b, 2, T) == 1 / 6
    assert L.word_odds(a, b, 5, T) is None  # median 5: within 1 of the target, skipped
    assert L.word_odds([5] * 6, [4] * 6, 5, T) is None  # median 4.5, target 5: skipped


def test_six_pairs_twelve_blocks_and_rounds_down():
    blocks = [["a"] * 3 + ["x"] * 997] * 12
    assert L.six("joseph_smith", blocks, "a") == [3] * 6
    assert L.six("x", [["a"] * 19 + ["x"] * 981], "a") == [19]


def test_cut_drops_headings_markers_and_brackets():
    paras = ["MASTHEAD", "FAITH OF THE CHURCH. No. I.", "[Continued from our last.]",
             "The first [sic] words.", "(page 12)", "NO. II.", "More words.", "TO BE CONTINUED.",
             "Other item."]  # fmt: skip
    got = L.cut(paras, r"^FAITH OF THE CHURCH", r"^TO BE CONTINUED")
    assert got == "The first   words.\nMore words."


def test_paragraphs_from_html():
    raw = "<html><P>One <i>two</i>.</P><p>Three&amp;four<br>five</p></html>"
    assert L.paragraphs(raw) == ["One two .", "Three&four", "five"]


def test_stepwise_and_lda_separate_groups():
    rng = np.random.default_rng(0)
    X, y = [], []
    for g, mu in (("a", [0, 0, 0]), ("b", [3, 0, 0]), ("c", [0, 3, 0])):
        for _ in range(8):
            X.append(np.array(mu) + rng.normal(0, 0.3, 3))
            y.append(g)
    X = np.array(X)
    sel = L.stepwise(X, y, 2)
    assert sorted(sel) == [0, 1]
    m = L.LDA(X[:, sel], y)
    post = m.posterior(np.array([3.0, 0.0, 0.0])[sel])
    assert max(post, key=post.get) == "b" and math.isclose(sum(post.values()), 1)


def test_arcsine_rates():
    r = L.arcsine_rates(["a", "b", "a", "c"], ["a", "z"])
    assert math.isclose(r[0], math.asin(math.sqrt(0.5))) and r[1] == 0


def test_count_phrases_and_reynolds_control():
    phrases = {"first": r"\bin the first instance\b", "facts": r"\bfacts?\b"}
    n, c = L.count_phrases("In the first\ninstance, the FACTS; and in the first instance.", phrases)
    assert n == 11 and c == {"first": 2, "facts": 1}
    cfg = {"lab": {"lectures_theirway": {
        "reynolds_phrases": phrases, "reynolds_broad": ["facts"], "reynolds_factor": 1.5,
        "reynolds_smith_max": 0.2, "reynolds_control_share": 0.5}}}  # fmt: skip
    texts = {"rigdon": [("r", "in the first instance " * 2 + "x " * 992)],
             "lectures": [("l", "in the first instance " * 4 + "x " * 984)],
             "joseph_smith": [("s", "x " * 1000)],
             "oliver_cowdery": [("c", "in the first instance " + "x " * 996)]}  # fmt: skip
    res = L.reynolds(cfg, texts)
    assert res["corpora"]["rigdon"]["rate_per_1000"] == 2.0
    assert res["corpora"]["lectures"]["rate_per_1000"] == 4.0
    assert res["reproduced"] is True
    assert res["control"]["oliver_cowdery"]["share_of_rigdon_rate"] == 0.5
    assert res["control_reaches_share"] is True


# ------------------------------------------------------------------ 2026-12-04 additions


def _nlp():
    spacy = pytest.importorskip("spacy")
    try:
        return spacy.load("en_core_web_sm", disable=["ner", "lemmatizer"])
    except OSError:
        pytest.skip("en_core_web_sm not installed")


def test_code_word_follows_phipps_codes():
    nlp = _nlp()
    vocab = {"to", "go", "the", "house", "that", "he", "built", "for", "said"}
    plain, coded = L.coded_tokens(
        "I wish to go to the house. He said that this house is all mine. There is no man.",
        vocab,
        nlp,
    )
    assert len(plain) == len(coded)
    assert coded[plain.index("to")] == "to7"  # infinitive marker
    assert coded[plain.index("to") + 2] == "to1"  # preposition
    assert coded[plain.index("that")] == "that2"  # conjunction
    assert coded[plain.index("this")] == "this3"  # before a noun
    assert coded[plain.index("there")] == "there5"  # expletive
    assert coded[plain.index("no")] == "no3"


def test_coded_tokens_align_with_plain_tokens():
    nlp = _nlp()
    text = "Wherefore, be it known: we are to be faithful; and NOT a man shall fall."
    plain, coded = L.coded_tokens(text, set(), nlp)
    assert [re.sub(r"\d", "", c) for c in coded] == plain
    assert coded[plain.index("not")] == "not8"
    assert "be7" in coded


def test_pamphlet_text_drops_headings_watermarks_and_page_numbers(tmp_path, monkeypatch):
    p = tmp_path / "p.txt"
    p.write_text("title\nSECTION I.\nThe township of Mentor\nwww.LatterDayTruth.org\n12\nend\n")
    monkeypatch.setattr(L, "PAMPHLET", p)
    cfg = {"lab": {"lectures_theirway": {"filled_pamphlet_lines": [1, 6]}}}
    assert L.pamphlet_text(cfg) == "The township of Mentor\nend"


def test_letter_text_reports_an_unfetched_letter(tmp_path, monkeypatch):
    monkeypatch.setattr(L, "JSL", tmp_path)
    with pytest.raises(OSError, match="not fetched"):
        L.letter_text("jsl:js_letter_nothing")


def test_tally_counts_specific_phrases():
    phrases = {"sacred_writers": r"\bsacred writers?\b", "fishermen": r"\bfishermen of galilee\b"}
    r = L._tally(["The sacred writers say", "and the sacred writer, fishermen of Galilee"], phrases)
    assert r["count"] == 3 and r["phrases_found"] == 2 and r["words"] == 11


def test_table13_directions_are_coded_words():
    assert set(L.TABLE13_JS_SR) <= set(config.load()["lab"]["lectures_theirway"]["phipps_coded"])
