"""BOM-137 follow-ups: the translation-word question's prompt, parser and check items; the second
setting's config and check items."""

import json

from lab import anachronism_rules as ar
from lab import ancient_anachronisms as a1
from metadata import config


def test_words_parse_all_or_nothing():
    ok = json.dumps({"answers": [{"n": 1, "answer": "yes", "native": "a war club"},
                                 {"n": 2, "answer": "NO", "native": "ignored"}]})  # fmt: skip
    got = ar.words_parse(ok, 2)
    assert got == [{"answer": "YES", "native": "a war club"}, {"answer": "NO", "native": None}]
    assert ar.words_parse(ok, 3) is None  # an item missing stays unreadable
    assert ar.words_parse(json.dumps({"answers": [{"n": 1, "answer": "MAYBE"}]}), 1) is None
    assert ar.words_parse("not json", 1) is None


def test_words_prompt_states_the_rule_and_label():
    p = ar.words_prompt("Israel, about 900 BC", "a passage", ["clock", "sword"])
    assert p.startswith(ar.SIM_WORDS)
    assert "'horse' for another animal" in p and "macuahuitl" in p
    assert "1. clock\n2. sword" in p


def test_config_bars():
    s = ar.settings(config.load())
    w, h = s["translation_words"], s["second_setting"]
    assert w["check_bar"] <= 48 and w["check_bar_per_answer"] <= 24
    assert h["check_bar"] <= 32 and h["switch_bar"] <= 8
    assert "North America" in h["setting"]
    assert "." not in h["setting"]  # BOM-137's setting regex stops at the first "."


def test_second_setting_uses_the_coding_prompt():
    s = ar.settings(config.load())["second_setting"]
    p = a1.code_prompt(s["setting"], "a passage", ["horse"])
    assert s["setting"] in p and "NOT_ATTESTED_THERE_THEN" in p


def test_check_items_balanced():
    path = ar.WORDS / "check_items.json"
    if path.exists():  # private repository cloned
        keys = [x[1] for p in ar.words_check_items()["passages"] for x in p["items"]]
        assert len(keys) == 48 and keys.count("YES") == 24
        words = [x[0].lower() for p in ar.words_check_items()["passages"] for x in p["items"]]
        assert not any("horse" in x or x == "sword" for x in words)  # the rule's own examples
    path = ar.SETTING / "check_items.json"
    if path.exists():
        items = [x for p in ar.setting_check_items()["passages"] for x in p["items"]]
        assert len(items) == 16 and sum(x[1] != x[2] for x in items) == 8
        assert all(x[1] in a1.CODES and x[2] in a1.CODES for x in items)


def test_reread_and_heartland_words_settings():
    s = ar.settings(config.load())
    r, h = s["reread"], s["heartland_words"]
    assert r["model"] == "sonnet" and "kings" in r["named_words"]
    assert h["check_bar"] <= 16 and h["check_bar_per_answer"] <= 8 and h["kappa_bar"] == 0.6
    path = ar.REREAD / "check_items.json"
    if path.exists():  # private repository cloned
        items = [x for p in ar.hw_check_items()["passages"] for x in p["items"]]
        assert len(items) == 16 and sum(x[1] == "YES" for x in items) == 8
        assert not any("horse" in x[0].lower() or x[0].lower() == "sword" for x in items)


def test_changes_and_paired_boot():
    x = ["ATTESTED", "ATTESTED", "CANNOT_TELL", "NOT_ATTESTED_THERE_THEN"]
    y = ["ATTESTED", "CANNOT_TELL", "CANNOT_TELL", "NOT_ATTESTED_THERE_THEN"]
    c = ar.changes(x, y)
    assert c["changed"] == 1 and c["by_pair"] == {"ATTESTED->CANNOT_TELL": 1}
    assert ar.changes(x, x)["kappa"] == 1.0
    lo, hi = ar.paired_boot([0, 1, 2], [0, 1, 2], 300, 200, "t")
    assert lo == hi == 0.0
    lo, hi = ar.paired_boot([0, 0, 0], [1, 1, 1], 300, 200, "t")
    assert lo == hi == round(1e4 / 300, 2)
