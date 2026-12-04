"""BOM-124: the New Testament-only phrase sets, hit counting and the leave-one-out hold."""

from lab.ntwording import (
    Kjv,
    Stream,
    Universe,
    auc,
    build_grams,
    measure,
    merge_runs,
    scan,
    tokens,
)

ROWS = [
    {"book": "GEN", "section": "OT", "text": "In the beginning God created the heaven."},
    {"book": "EXO", "section": "OT", "text": "In the beginning God created the heaven again."},
    {"book": "MAT", "section": "NT", "text": "Verily I say unto you that he shall live."},
    {"book": "JOH", "section": "NT", "text": "Verily I say unto you that light came."},
    {"book": "TOB", "section": "Apocrypha", "text": "Verily I say unto you that tobit wept."},
]


def _setup():
    kjv = Kjv(ROWS)
    uni = Universe(kjv, build_grams(kjv, [4]))
    return kjv, uni


def test_tokens_lower_and_letters_only():
    assert tokens("And God said, Let there be!") == ["and", "god", "said", "let", "there", "be"]


def test_apocrypha_removes_a_phrase_from_the_new_testament_set():
    _kjv, uni = _setup()
    # "verily i say unto" is in the Apocrypha here, so it is distinctive of neither side.
    assert "verily i say unto" not in uni.ids
    assert "in the beginning god" in uni.ids


def test_merge_runs_joins_overlaps_only():
    runs = merge_runs([(0, 4, 1), (2, 6, 2), (6, 10, 3)])
    assert [(s, e) for s, e, _ in runs] == [(0, 6), (6, 10)]


def test_old_testament_phrase_is_ot_distinctive_and_leave_one_out_holds_the_book():
    kjv, uni = _setup()
    words = tokens("in the beginning god created")
    st = Stream()
    st.add(len(words), scan(words, uni, [4]))
    allowed = [True] * len(uni.grams)
    full = measure(st, allowed, uni)
    assert full["ot_hits"] == 1 and full["nt_hits"] == 0
    # With Genesis held out the phrase is still in Exodus, so it stays OT-distinctive.
    assert measure(st, allowed, uni, hold=kjv.bit["GEN"])["ot_hits"] == 1


def test_allowed_filter_drops_a_phrase():
    _kjv, uni = _setup()
    words = tokens("in the beginning god created")
    st = Stream()
    st.add(len(words), scan(words, uni, [4]))
    assert measure(st, [False] * len(uni.grams), uni)["ot_hits"] == 0


def test_auc_perfect_and_tied():
    assert auc([3, 4], [1, 2]) == 1.0
    assert auc([1, 1], [1, 1]) == 0.5


def _para(seq, book, words, hits, narrator="Mormon", dictation=0):
    return {"seq": seq, "book": book, "chapter_1830": 1, "quoted": False, "narrator": narrator,
            "dictation": dictation, "words": words, "hits": hits}  # fmt: skip


def test_hit_blocks_count_hits_and_rest():
    from lab.ntwording import hit_blocks

    paras = [_para(1, "Alma", 5, [0, 3]), _para(2, "Helaman", 4, [1])]
    rows, starts = hit_blocks(paras, 4)
    assert rows == [(2, 2), (1, 3), (0, 1)]  # hits by their first word; 9 words in all
    assert sum(a + b for a, b in rows) == 9
    assert [s["book"] for s in starts] == ["Alma", "Alma", "Helaman"]


def test_fit_order_finds_the_switch_and_groups_beat_it_when_true():
    from lab.ntwording import fit_groups, fit_order, hit_blocks

    low = [_para(i, "Alma", 1000, list(range(0, 1000, 100)), dictation=i) for i in range(10)]
    high = [_para(10 + i, "3 Nephi", 1000, list(range(0, 1000, 20)), dictation=10 + i)
            for i in range(10)]  # fmt: skip
    f = fit_order(*hit_blocks(low + high, 1000))
    assert f["break_block"] == 10 and f["break_at"]["book"] == "3 Nephi"
    assert f["per_10k_before"] == 100.0 and f["per_10k_after"] == 500.0
    g = fit_groups(low + high, lambda p: p["book"])
    assert g["groups"]["3 Nephi"]["per_10k"] == 500.0
    assert g["bic"] < f["bic"]  # the same split with no place to choose costs less


def test_quotation_runs_mark_words_inside_long_king_james_runs():
    from lab.ntwording import kjv_runs, marked

    grams = kjv_runs(ROWS, 4)
    words = "and so verily i say unto you that we went".split()
    m = marked(words, grams, 4)
    assert m == [False, False, True, True, True, True, True, True, False, False]


def test_pieces_follow_the_list_in_use():
    from lab import ntwording as nw

    words = "and so verily i say unto you that we went".split()
    nw.KJV_RUNS.clear()
    nw.IN_USE.clear()
    nw.IN_USE.add(("2 Nephi", 9))
    assert nw.pieces("2 Nephi", 9, words) == [(True, words)]
    assert nw.pieces("Alma", 1, words) == [(False, words)]
    nw.KJV_RUNS.update({"n": 4, "grams": nw.kjv_runs(ROWS, 4)})
    got = nw.pieces("Alma", 1, words)
    assert [q for q, _ in got] == [False, True, False]
    assert got[1][1] == "verily i say unto you that".split()
    nw.KJV_RUNS.clear()
