"""BOM-120: the one-break fit finds a planted switch and none where there is none; the Metcalfe
recount compares cells, reads the switch and parses the 1920 verse text."""

from lab.wherefore import agrees, blocks, compare, grouped, one_break, switch, tw, verses_1920


def test_blocks_count_the_two_words():
    words = ["wherefore", "a", "therefore", "b"] * 3
    assert blocks(words, 4) == [(1, 1)] * 3


def test_one_break_finds_the_planted_switch():
    rows = [(0, 9)] * 10 + [(8, 1)] * 6
    fit = one_break(rows)
    assert fit["break_block"] == 10
    assert fit["sharpness"] > 0.8
    assert fit["deviance"] > 50


def test_one_break_is_flat_without_a_switch():
    fit = one_break([(1, 9)] * 12)
    assert fit["deviance"] < 1e-6


def test_grouped_gives_a_share_per_group():
    res = grouped({"a": (9, 1), "b": (1, 9)})
    assert res["groups"]["a"][2] == 0.9


# Metcalfe 1993 recount (`python -m lab.wherefore metcalfe`)
M = {"tol_abs": 2, "tol_rel": 0.03}


def test_tw_counts_in_metcalfes_order():
    assert tw(["wherefore", "therefore", "therefore", "where", "fore"]) == [2, 1]


def test_agreement_uses_the_larger_of_the_two_tolerances():
    assert agrees(288, 286, M)  # within 2
    assert not agrees(19, 22, M)  # 3 off, 3% of 22 is under 1
    assert agrees(209, 200, M) is False and agrees(206, 200, M)  # 3% of 200 is 6


def test_compare_names_the_cells_that_disagree_and_the_missing_rows():
    res = compare({"Alma": [288, 3]}, {"Alma": (286, 3), "Ether": (24, 63)}, M)
    assert not res["reproduced"]
    assert res["disagree"] == ["Ether: not counted"]
    assert res["rows"]["Alma"]["agree"]


def test_switch_reads_the_mosiah_first_order():
    table = {"Mosiah": (9, 1), "Mormon": (5, 0), "Ether": (2, 8), "1 Nephi": (1, 9)}
    assert switch(table) == {"first_wherefore_book": "Ether", "holds": True}
    table["Mormon"] = (1, 5)
    assert switch(table)["holds"] is False


def test_verses_1920_assigns_books_and_reads_the_4_nephi_form():
    text = (
        "1 Nephi Chapter 1\n\n1:1 And therefore I\nwrote wherefore.\n\n1:2 Wherefore.\n\n"
        " FOURTH NEPHI\n\n4 Nephi 1:1 Therefore they\nhad all things.\n\n"
        "4 Nephi 1:2 And so.\n"
    )
    vs = verses_1920(text)
    assert [(b, c, v, tw(w)) for b, c, v, w in vs] == [
        ("1 Nephi", 1, 1, [1, 1]),
        ("1 Nephi", 1, 2, [0, 1]),
        ("4 Nephi", 1, 1, [1, 0]),
        ("4 Nephi", 1, 2, [0, 0]),
    ]


def test_revelation_periods_split_and_skip_other_author():
    from lab.wherefore import revelation_periods

    rows = [
        {"date": "1828-07-01", "therefore": 2, "wherefore": 0, "words": 600, "other_author": False},
        {"date": "1829-06-01", "therefore": 2, "wherefore": 2, "words": 800, "other_author": True},
        {"date": "1829-06-15", "therefore": 0, "wherefore": 1, "words": 500, "other_author": False},
        {"date": "1831-01-02", "therefore": 1, "wherefore": 5, "words": 900, "other_author": False},
    ]
    p = revelation_periods(rows, "1829-06-01", "1830-12-31")
    assert p["before"] == {"therefore": 2, "wherefore": 0, "words": 600, "revelations": 1}
    assert p["after"] == {"therefore": 0, "wherefore": 1, "words": 500, "revelations": 1}


def test_blocks_count_any_pair():
    from lab.wherefore import FOSTER_PAIR, blocks

    words = ["whosoever", "x", "whoso", "whoso", "therefore", "y"]
    assert blocks(words, 3, FOSTER_PAIR) == [(1, 1), (1, 0)]
    assert blocks(words, 3) == [(0, 0), (0, 1)]


# Translators (`python -m lab.wherefore translators`)


def test_cluster_ignores_a_stray_find():
    from lab.wherefore import cluster

    assert cluster([100, 120, 140, 9000], 400) == [100, 120, 140]
    assert cluster([5], 400) == [5]
    assert cluster([], 400) == []


def test_locate_books_finds_planted_books_in_a_stream():
    from lab import hebrewtranslators as H
    from lab.wherefore import locate_books

    def verses(book, n, word):
        tag = "abcdefghij"
        return [
            (f"{book}.1.{i}", f"{word}{tag[i]} alpha{tag[i]}{word} beta{word}{tag[i]}".split(), [])
            for i in range(n)
        ]

    canon = {"Aaa": verses("Aaa", 8, "red"), "Bbb": verses("Bbb", 8, "blue")}
    # Bbb printed first: the locator follows the printed order.
    toks = [w for b in ("Bbb", "Aaa") for v in canon[b] for w in v[1]]
    tx = H.Text(" ".join(toks), 6)
    t = {"first_verses": 3, "last_verses": 3, "min_found": 2, "max_spread": 400}
    loc = {"anchors": 3, "max_candidates": 6000, "span_factor": 1.3, "min_cover": 0.5,
           "min_context": 0.2, "context_words": 80, "context_weight": 0.5, "number_bonus": 0.15,
           "number_reach": 20, "pad_extra": 3, "pad_cap": 12, "stem_len": 6}  # fmt: skip
    spans, missing, _cut = locate_books(tx, canon, ["Aaa", "Bbb"], t, loc, other="")
    assert missing == []
    assert [b for _, _, b in spans] == ["Bbb", "Aaa"]
    assert spans[0][0] == 0 and spans[1][1] == len(toks)


def test_bible_fits_tells_order_from_book():
    from lab.wherefore import bible_fits

    # A switch in text order inside one book (order), against a switch exactly at a book line.
    early = ["therefore"] * 30 + ["x"] * 170
    late = ["wherefore"] * 30 + ["x"] * 170
    inside = [("Gen", early * 6 + late * 6), ("Exod", late * 6)]
    res = bible_fits(inside, 200, 10, {})["therefore_wherefore"]
    assert res["verdict"]["order_against_book"] == "order"
    at_line = [("Gen", early * 6), ("Exod", late * 6), ("Lev", early * 6)]
    res = bible_fits(at_line, 200, 10, {})["therefore_wherefore"]
    assert res["verdict"]["order_against_book"] == "book"
