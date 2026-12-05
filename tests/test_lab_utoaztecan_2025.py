"""BOM-117: Stubbs 2025 helpers on synthetic text (no copyrighted text in tests)."""

from lab import utoaztecan_2025 as s25


def test_compare_tables_identical_and_differing():
    a = {"p": {"b": {"initial": {"p"}, "medial": {"p"}}}}
    assert s25.compare_tables(a, a)["identical"]
    b = {"p": {"b": {"initial": {"b"}, "medial": {"p"}}}}
    res = s25.compare_tables(a, b)
    assert not res["identical"] and res["cells_differing"] == ["p:b"]


def test_ne_form_skips_labels():
    assert s25.ne_form("Hebrew participle pone ‘turn’ ") == "pone"
    assert s25.ne_form("Sem/Hebrew *sikkab ‘x’") == "*sikkab"
    assert s25.gloss("Aramaic dkr ‘male’") == "male"


def test_examples_parse_and_dedupe():
    lines = [
        "Chapter Five",
        "5.1 The first part",
        "1(527) brq ‘a’        > UA *pirok ‘a’",
        "2(10) dkr ‘b’",
        "       > UA *taka ‘b’",
        "3(527) brq ‘a’        > UA *pirok ‘a’",
        "Chapter Eight",
    ]
    ex = s25.examples(lines)
    assert [e["set"] for e in ex] == [527, 10]
    assert ex[1]["ua_part"].strip().startswith("UA *taka")
    assert all(e["section"] == "5.1" for e in ex)


def test_permutation_counts_real_matches():
    col = {"m": {"initial": {"m"}, "medial": {"m"}}, "n": {"initial": {"n"}, "medial": {"n"}}}
    recs = [
        {"machine_readable": True, "stratum": "p", "ne_rows": ["m"], "ua_symbols": ["m"]},
        {"machine_readable": True, "stratum": "p", "ne_rows": ["n"], "ua_symbols": ["n"]},
    ]
    res = s25.permutation(recs, {"p": col}, shuffles=200, seed=1)
    assert res["p"]["real"] == 2 and res["all"]["real"] == 2
    assert 0.5 < res["p"]["shuffled_mean"] < 1.5
