"""BOM-119 follow-up: agentive "of" and -th plural candidates are found by rule; replies parsed."""

from lab.emode import _two_batches, eth_stems, parse_two, two_candidates

T = {
    "agent_preps": ["of", "by"],
    "agent_min_len": 4,
    "th_extra": ["doth", "hath", "saith"],
    "th_not_after": ["he", "she", "it"],
    "before": 3,
    "after": 2,
}


def test_eth_stems():
    assert "believe" in eth_stems("believeth")
    assert "run" in eth_stems("runneth")
    assert "deny" in eth_stems("denieth")
    assert "go" in eth_stems("goeth")
    assert eth_stems("eth") == []


def test_candidates_find_both_features_and_skip_certain_singulars():
    lex = frozenset({"drink", "know", "go"})
    text = (
        "But men drinketh damnation. He knoweth all. "
        "Moses was commanded of the Lord, and hath gone."
    )
    got = two_candidates(text, lex, T)
    assert [c["word"] for c in got["th"]] == ["drinketh", "hath"]  # "he knoweth" not asked
    assert [(c["word"], c["prep"]) for c in got["agent"]] == [("commanded", "of")]
    assert "⟦commanded of⟧" in got["agent"][0]["ctx"]
    assert "⟦drinketh⟧" in got["th"][0]["ctx"]


def test_reply_parsing_and_batches():
    assert parse_two("1: 2\n2: 5\n3: 6\n1: 2", 3, 5) == {1: 2, 2: 5}
    assert parse_two("1: 1\n1: 3", 1, 3) == {}
    items = [{"item": f"i{k}", "ctx": f"text {k}"} for k in range(45)]
    jobs = _two_batches(items, 20, "main_th", "s", "th")
    assert [len(j["items"]) for j in jobs] == [20, 20, 5]
    assert sorted(i for j in jobs for i in j["items"]) == sorted(i["item"] for i in items)
    assert "[20]" in jobs[0]["prompt"] and jobs[0]["id"] == "main_th-b0001"


def test_kappa():
    from lab.emode import kappa

    assert kappa([1, 1, 0, 0], [1, 1, 0, 0]) == 1.0
    assert kappa([1, 0, 1, 0], [0, 1, 0, 1]) == -1.0
    assert kappa([], []) is None
