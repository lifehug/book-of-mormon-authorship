"""BOM-119 follow-up: the did-kinds questions and Carmack's narrower counts."""

from lab.emode import _batches, _quote, did_passages, narrow_counts, parse_kinds, wilson

LEX = frozenset({"go", "take", "preach", "bind"})
CFG = {"lab": {"emode": {"carmack_features": {"lest_window": 3}}}}


def test_passages_mark_the_counted_did_and_skip_neither():
    text = "And they did go forth.\nNeither did they take it. And he did preach unto them."
    ps = did_passages(text, LEX, 3, 3, 3)
    assert [p["rule_kind"] for p in ps] == ["adjacent", "adjacent"]
    assert "⟦did⟧ go" in ps[0]["ctx"] and "⟦did⟧ preach" in ps[1]["ctx"]
    assert text[ps[1]["offset"] : ps[1]["offset"] + 3] == "did"


def test_reply_parsing_drops_doubles_and_out_of_range():
    reply = "1: 1\n2: 4\n[3]: 2\n3: 5\n12: 1\n4 - 6\nnotes"
    assert parse_kinds(reply, 4) == {1: 1, 2: 4, 4: 6}
    assert parse_kinds("I cannot tell.", 3) == {}


def test_batches_keep_every_item_once_and_number_passages():
    items = [{"item": f"t@{i}", "ctx": f"x ⟦did⟧ go {i}"} for i in range(23)]
    jobs = _batches(items, 10, "main", "s")
    assert [len(j["items"]) for j in jobs] == [10, 10, 3]
    assert sorted(i for j in jobs for i in j["items"]) == sorted(i["item"] for i in items)
    assert "[10]\n" in jobs[0]["prompt"] and "\n1 = PLAIN NARRATIVE" in jobs[0]["prompt"]


def test_wilson_and_quote():
    lo, hi = wilson(30, 40, 1.96)
    assert lo < 0.75 < hi
    assert wilson(0, 0, 1.96) is None
    q = _quote("a b c d e f g h ⟦did⟧ go i j k l m n o p", 6)
    assert "**did**" in q and q.startswith("... ") and len(q.split()) <= 8


def test_narrow_counts_follow_carmacks_definitions():
    text = (
        "After he had spake unto them, they yieldeth unto him. Lest there shall arise "
        "contentions. The more part of them which were there. He suffered them that they "
        "should go. They were desirous that they might go, and desirous to see."
    )
    c = narrow_counts(text, CFG)
    assert c["had_spake"] == 1 and c["th_after_pronoun"] == 1
    assert c["lest_shall"] == 1 and c["more_part_of"] == 1
    assert c["suffer_fin"] == 1 and c["desirous_fin"] == 1 and c["desirous_inf"] == 1
