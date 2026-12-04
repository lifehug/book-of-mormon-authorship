"""BOM-118, BOM-102, BOM-132 What's left: rules, parsers and counters on made-up text."""

import json
import re

from lab import archaic_more as AM
from lab import hebrewvocab2 as HV2
from lab import translation2 as T2
from lab import translation3 as T3
from metadata import config


def test_kappa_perfect_and_chance():
    assert AM.kappa(["a", "b", "a"], ["a", "b", "a"]) == 1.0
    assert AM.kappa(["a", "a", "b", "b"], ["a", "b", "a", "b"]) == 0.0
    assert T3.kappa([], []) is None
    assert HV2.kappa(["x"], ["x"]) is None  # one category: undefined


def test_wider_frames_match_their_own_kind_of_sentence():
    w = AM.settings(config.load())["wider"]
    yes = {
        "molten": "and they did molten out of the rock",
        "consigned": "I am consigned to suffer these things",
        "rent": "waving the rent of his garment",
        "views": "whose views have been glorious",
        "whereby": "and saith unto him, Whereby hath my father so much sorrow?",
        "to_that": "even to that they did forget",
        "where_unto": "whereunto thou hast not made us",
        "somewhat_contentions": "there were somewhat contentions among them",
    }
    for name, s in yes.items():
        assert re.search(w[name], s, flags=re.I), name
    assert not re.search(w["somewhat_contentions"], "it was somewhat less", flags=re.I)
    assert not re.search(w["to_that"], "in addition to that it was", flags=re.I)


def test_gates_never_reject_a_hit():
    w = AM.settings(config.load())["wider"]
    samples = ["he gave the land which was south", "rebellion against their brethren",
               "joy at the welfare of the expedition", "where unto ye have not"]  # fmt: skip
    for s in samples:
        for name, pat in w.items():
            if re.search(pat, s, flags=re.I):
                assert re.search(AM.GATES[name], s, flags=re.I), (name, s)


def test_scan_one_reads_inline_text():
    pats = {"rent": AM.settings(config.load())["wider"]["rent"]}
    got = AM._scan_one(({"work_id": "x", "text": "and the rent of his coat; parent"}, pats))
    assert got["hits"] == {"rent": [4]}


def test_if_and_v2_planted_and_cases():
    pos = T2.PLANTED["if_and"][0]
    for ex in pos:
        assert T3.if_and_v2(T2.tokens(ex), 40), ex
    for ex in T2.PLANTED["if_and"][1]:
        assert not T3.if_and_v2(T2.tokens(ex), 40), ex
    # speech inside the condition, and "and yet" with a later "and"
    s = (
        "if he shall say unto any man , because of thine iniquities thou shalt be accursed , "
        "and it shall be done"
    )
    assert T3.if_and_v2(T2.tokens(s), 40)


def test_casus_pendens_rule():
    for ex in T3.CP_PLANTED[0]:
        assert T3.casus_pendens(T3.cp_tokens(ex), 15), ex
    for ex in T3.CP_PLANTED[1]:
        assert not T3.casus_pendens(T3.cp_tokens(ex), 15), ex
    assert T3.casus_pendens(
        T3.cp_tokens("The woman whom thou didst place with me -- she hath given"), 15
    )


def test_tf_reader(tmp_path):
    f = tmp_path / "typ.tf"
    f.write_text("@node\n@valueType=str\n\n5\tA\nB\n9-10\tC\n")
    assert T3._tf_values(f) == {5: "A", 6: "B", 9: "C", 10: "C"}
    s = tmp_path / "oslots.tf"
    s.write_text("@edge\n\n3\t1-4\n7,9\n")
    assert T3._tf_slots(s, {3, 4}) == {3: 1, 4: 7}
    assert T3._spec("1-3,7") == [1, 2, 3, 7]


def test_parse_lines_needs_every_word():
    r = "parents | PHRASE | father and mother\nchurch | NONE"
    got = HV2.parse_lines(r, ["parents", "church"], HV2.HABIT)
    assert got == {"parents": ("PHRASE", "father and mother"), "church": ("NONE", None)}
    assert HV2.parse_lines("parents | PHRASE | x", ["parents", "church"], HV2.HABIT) is None


def test_folder_groups_inflections():
    g = HV2.Folder(3).group(["parent", "parents", "church"])
    assert g == {"parent": ["parent", "parents"], "church": ["church"]}


def test_counts_single_against_phrase():
    habits = {"parent": {"forms": ["parent", "parents"], "phrases": [["father", "and", "mother"]]}}
    c = HV2.Counts(habits, 3).count("His parents and his father and mother; a parent.")
    assert c["by_habit"]["parent"] == {"single": 2, "phrase": 1}
    assert c["single_share"] == round(2 / 3, 4)
    assert HV2.ngram_count(["a", "b", "a", "b"], ["a", "b"]) == 2


def test_readable_only_sets_aside(tmp_path, monkeypatch):
    monkeypatch.setattr(T3, "out", lambda p: p)
    p = tmp_path / "answers_k3.jsonl"
    p.write_text(
        json.dumps({"id": "a", "reply": "YES"})
        + "\n"
        + json.dumps({"id": "b", "reply": "?"})
        + "\n"
    )
    assert T3.readable_only(p) == {"kept": 1, "set_aside": 1}
    assert len(p.read_text().splitlines()) == 1
    assert (tmp_path / "answers_k3_unreadable.jsonl").exists()
