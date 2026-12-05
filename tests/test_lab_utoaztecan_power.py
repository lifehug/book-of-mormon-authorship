"""Pure functions of lab.utoaztecan_power (BOM-117, 2026-12-04): planting, draws, samples."""

import numpy as np

from lab import utoaztecan as u
from lab import utoaztecan_power as pw

P, T, S, K, M, N, R, W, J, Z = range(10)
UA_CLASS = {"p": "P", "t": "T", "k": "K", "m": "M", "’": "0", "w": "W"}
COLUMN = {
    "p": {"initial": {"p"}, "medial": {"p"}},
    "h": {"initial": {"ø"}, "medial": {"ø"}},
    "k": {"initial": {"k"}, "medial": set()},
    "’": {"initial": {"w", "’"}, "medial": {"w", "’"}},
}


def test_his_loan_follows_the_table():
    rng = np.random.default_rng(0)
    assert pw.his_loan(["p", "k"], COLUMN, UA_CLASS, rng) == (P, K)  # empty medial: initial's set
    assert pw.his_loan(["p", "l"], COLUMN, UA_CLASS, rng) == (P, R)  # no row: own class
    assert pw.his_loan(["h", "p"], COLUMN, UA_CLASS, rng) == (Z, P)  # lost: a vowel, class 0
    assert pw.his_loan([], COLUMN, UA_CLASS, rng) is None
    seen = {pw.his_loan(["’"], COLUMN, UA_CLASS, rng)[0] for _ in range(50)}
    assert seen == {W, Z}  # both allowed reflexes turn up


def test_plant_his_way_changes_only_the_picked_meanings():
    rng = np.random.default_rng(1)
    a1, a2 = np.array([T, T, T]), np.array([T, T, T])
    n1, n2 = pw.plant_his_way(a1, a2, ["1", "2", "3"], ["2"], {"2": ["p", "k"]}, COLUMN,
                              UA_CLASS, rng)  # fmt: skip
    assert n1.tolist() == [T, P, T] and n2.tolist() == [T, K, T]
    assert a1.tolist() == [T, T, T]


def test_planted_layer_is_found_and_none_is_not():
    rng = np.random.default_rng(2)
    n = 120
    b1 = rng.integers(0, 10, n)
    a1 = rng.integers(0, 10, n)
    level = 0.01 / 12
    assert not pw.detect(a1, b1, 2000, rng, level, 0.01)[0]
    a1[:80] = (b1[:80] + 3) % 10  # a regular layer over two thirds of the list
    assert pw.detect(a1, b1, 2000, rng, level, 0.01)[0]


def test_citing_tells_yaqui_from_arizona_yaqui():
    sets = {1: {"lines": ["Yq kitte 'grind'"]}, 2: {"lines": ["AYq mahai"]}, 3: {"lines": ["Tr"]}}
    assert pw.citing(sets, ["Yq"]) == [1]
    assert pw.citing(sets, ["Yq", "AYq"]) == [1, 2]


def test_set_stratum_order():
    s = {"lines": ["12 *pa [e1p]"], "chapter_stratum": "kw"}
    assert u.set_stratum(s, {}) == "e"  # his tag first
    s = {"lines": ["12 *pa"], "chapter_stratum": "kw"}
    assert u.set_stratum(s, {"ne_language": "Sem-p"}) == "p"  # then his index label
    assert u.set_stratum(s, {}) == "kw"  # then the chapter
    assert u.set_stratum({"lines": [""], "chapter_stratum": None}, {}) is None


def test_wold_split_and_draw():
    rows = [
        {"ID": "a", "Language_ID": "X", "Parameter_ID": "1", "Segments": "p a",
         "Borrowed": "1. clearly borrowed"},
        {"ID": "b", "Language_ID": "X", "Parameter_ID": "2", "Segments": "t a",
         "Borrowed": "1. clearly borrowed"},
        {"ID": "c", "Language_ID": "X", "Parameter_ID": "3", "Segments": "k a",
         "Borrowed": "5. no evidence for borrowing"},
        {"ID": "d", "Language_ID": "X", "Parameter_ID": "1", "Segments": "m a",
         "Borrowed": "5. no evidence for borrowing"},
    ]  # fmt: skip
    params = {"1": "10", "2": "20", "3": "30"}
    sources = {"a": "Spanish", "b": "Nahuatl"}
    loans, native = pw.wold_split(
        rows,
        params,
        "X",
        "Spanish",
        {"1. clearly borrowed"},
        {"5. no evidence for borrowing"},
        sources,
    )
    assert loans == {"10": (P, u.NONE)}  # b is a loan, but not from Spanish
    assert native == {"30": (K, u.NONE)}  # 10's native word is dropped: the meaning is a loan
    donor = {"10": (P, T), "30": (S, T)}
    a, b = pw.draw(loans, native, donor, 2, 1, np.random.default_rng(0))
    assert sorted(a.tolist()) == [P, K] and sorted(b.tolist()) == [P, S]
    assert pw.draw(loans, native, donor, 3, 1, np.random.default_rng(0)) is None


def test_multi_draw_uses_shared_loans():
    splits = {
        "A": ({"1": (P, T)}, {"2": (K, T), "3": (M, T)}),
        "B": ({"1": (P, R)}, {"2": (S, T), "3": (N, T)}),
    }
    donor = {"1": (P, T), "2": (T, T), "3": (R, T)}
    got = pw.multi_draw(splits, donor, 3, 1, 0.5, 2, np.random.default_rng(0))
    varieties, d = got
    assert len(varieties) == 2 and d.tolist()[0] == P  # the loan meaning comes first
    assert varieties[0][1].tolist()[0] == P
    assert pw.multi_draw(splits, donor, 3, 2, 0.5, 2, np.random.default_rng(0)) is None


def test_agree_jobs_split_by_language():
    jobs = [{"id": f"map-oshl-{i}-H{i}", "prompt": "q"} for i in range(10)] + [
        {"id": f"map-cdo-{i}-C{i}", "prompt": "q"} for i in range(10)
    ]
    a = pw.agree_jobs(jobs, 3, 7)
    assert a == pw.agree_jobs(jobs, 3, 7)
    assert sum(j["id"].startswith("map-oshl-") for j in a) == 3
    assert sum(j["id"].startswith("map-cdo-") for j in a) == 3
    assert all(j["id"].endswith("#2") for j in a)


def test_sets_jobs_and_kappa():
    jobs = [{"id": "set-5", "prompt": "q"}, {"id": "gloss-5", "prompt": "g"}]
    assert pw.sets_jobs(jobs) == [{"id": "set-5#2", "prompt": "q"}]
    assert pw.kappa([("a", "a"), ("b", "b")]) == {"items": 2, "observed": 1.0, "kappa": 1.0}
    k = pw.kappa([("a", "a"), ("a", "b"), ("b", "a"), ("b", "b")])
    assert k["observed"] == 0.5 and k["kappa"] == 0.0
    assert pw.kappa([]) == {"items": 0}


def test_readings_strip_the_second_id():
    reply = (
        '{"ne_language": "Hebrew", "ne_form": "pr", "ne_gloss": "x", "ua_form": "pa", '
        '"ua_gloss": "y", "stratum": "Semitic-p"}'
    )
    got = pw._readings([{"id": "set-12#2", "reply": reply}, {"id": "set-13#2", "reply": "no"}])
    assert got[12]["stratum"] == "Semitic-p" and got[13] is None
