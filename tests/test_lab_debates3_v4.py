"""BOM-103 What's left: rewritten rules with group minimums, Part B scoring, Vogel's markers."""

from collections import Counter

from lab.debates3 import (
    cfg_v4,
    compile_topics,
    config,
    majority,
    marker_counts,
    norm,
    partb_report,
    pick_reference,
    precision_v4_table,
    rewritten,
    topics_of,
    v4,
    vogel_outcome,
)

load = config.load


def test_group_minimum_counts():
    c = compile_topics({"fast": [[r"\bfast(ing|ed)?\b", 2], r"\bpray"]})
    assert topics_of("they were fasting and did pray", c, 2) == []  # one fast word is not enough
    assert topics_of("fasting and prayer, and they fasted", c, 2) == [0]


def test_v4_rules_compile_and_keep_order():
    cfg = load()
    t4, t3 = v4(cfg)["topics"], cfg["lab"]["debates3"]["topics"]
    assert list(t4) == list(t3)
    assert len(compile_topics(t4)) == 39
    redo = rewritten(cfg)
    assert len(redo) == 37 and "trinity" not in redo and "regeneration" not in redo
    c = cfg_v4(cfg, ["sabbath", "trinity"])
    assert list(c["lab"]["debates3"]["topics"]) == ["trinity", "sabbath"]
    assert cfg["lab"]["debates3"]["topics"]["sabbath"] == t3["sabbath"]  # original untouched


def test_v4_rules_catch_the_plain_case_and_drop_the_passing_mention():
    cfg = load()
    t4 = v4(cfg)["topics"]
    names = list(t4)
    c = compile_topics(t4)
    pas = norm(
        "Should infants be baptized? We baptize infants, as the apostles baptized households."
    )
    assert names.index("infant_baptism") in topics_of(pas, c, 2)
    soul = norm("Adam walked in paradise in the cool of the day, and paradise was his home.")
    assert names.index("soul_state") not in topics_of(soul, c, 2)  # paradise alone no longer counts


def test_pick_reference_caps_opponent_share():
    import numpy as np

    rng = np.random.default_rng(1)
    is_opp = [i % 2 == 0 for i in range(40)]
    take = pick_reference(list(range(40)), [], is_opp, 15, 5, rng)
    assert len(take) == 15 and sum(is_opp[p] for p in take) == 5
    few = pick_reference([1, 3], [5, 7, 9], [False] * 10, 4, 2, np.random.default_rng(2))
    assert len(few) == 4 and {1, 3} <= set(few)


def test_majority():
    assert majority(Counter({"FOR": 3, "AGAINST": 1, "NONE": 9})) == "FOR"
    assert majority(Counter({"NONE": 4})) is None
    assert majority(Counter({"FOR": 2, "AGAINST": 2})) == "TIE"


def test_precision_v4_table():
    cfg = load()
    v3 = {"topics": {"trinity": {"precision": 0.8, "by_era": {}, "n": 120},
                     "fasting": {"precision": 0.367}}}  # fmt: skip
    new = {"fasting": {"precision": 0.85, "by_era": {"E1": [17, 20]}, "n": 120}}
    c4 = {"fasting:E1": 500, "trinity:E1": 900}
    tab = precision_v4_table(cfg, v3, new, {"fasting:E1": 3000}, c4)
    assert tab["topics"]["fasting"]["passes"] and tab["topics"]["trinity"]["passes"]
    assert tab["topics"]["fasting"]["hits_v3"] == 3000
    assert "sabbath" in tab["dropped"]  # never judged: no precision, dropped


def test_partb_report_counts_none_as_a_miss_and_skips_unreadable():
    cfg = load()
    meta = [
        {"id": "ref|trinity|TRINITARIAN|w|1", "topic": "trinity", "kind": "ref",
         "side": "TRINITARIAN", "opponent": True},
        {"id": "ref|trinity|TRINITARIAN|w|2", "topic": "trinity", "kind": "ref",
         "side": "TRINITARIAN", "opponent": False},
        {"id": "ref|trinity|ANTITRINITARIAN|v|3", "topic": "trinity", "kind": "ref",
         "side": "ANTITRINITARIAN", "opponent": False},
        {"id": "book|trinity|4", "topic": "trinity", "kind": "book"},
        {"id": "era|trinity|E6|x|5", "topic": "trinity", "kind": "era", "era": "E6"},
    ]  # fmt: skip
    ans = [{"id": "ref|trinity|TRINITARIAN|w|1", "reply": "TRINITARIAN"},
           {"id": "ref|trinity|TRINITARIAN|w|2", "reply": "NONE"},
           {"id": "ref|trinity|ANTITRINITARIAN|v|3", "reply": "maybe"},
           {"id": "book|trinity|4", "reply": "TRINITARIAN."},
           {"id": "era|trinity|E6|x|5", "reply": "TRINITARIAN"}]  # fmt: skip
    res, bad = partb_report(cfg, meta, ans)
    q = res["questions"]["trinity"]
    assert len(bad) == 1 and res["counts"]["unreadable"] == 1 and not res["complete"]
    assert q["reference"]["n"] == 2 and q["reference"]["agree"] == 1
    assert q["reference"]["opponent_rate"] == 1.0 and not q["reference"]["passed"]
    assert q["book"]["majority"] == "TRINITARIAN" and q["book_matches_era"]["E6"]


def test_vogel_markers_and_outcome():
    cfg = load()
    import re

    comp = {m: re.compile(x["re"]) for m, x in v4(cfg)["vogel"]["markers"].items()}
    low = norm("He shall not save them in their sins; whoso dieth in his sins, the lake of fire "
               "and brimstone; let us eat and drink, for tomorrow we die.")  # fmt: skip
    c = marker_counts(low, comp)
    assert (
        c["saved_in_sins"] == 1 and c["die_in_sins"] == 1 and c["lake_of_fire"] == 1
    )  # overlapping phrases count once
    assert c["eat_drink_merry"] == 1
    b1, b2, b3 = ("b1_anti_universalist_1775_1829", "b2_universalist_1783_1824",
                  "b3_eternal_punishment_1665_1740")  # fmt: skip
    dist = {b1: {b2: 0.3, b3: 0.2}, "book": {b1: 0.1, b2: 0.4, b3: 0.3}}
    assert vogel_outcome(dist, True).startswith("old case")
    dist[b1][b3] = 0.5
    assert vogel_outcome(dist, True).startswith("period-specific")
    assert vogel_outcome(dist, False).startswith("not readable")
