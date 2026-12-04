"""BOM-111 What's left: Kirchhoff readings parse, his list swaps in and out, Landa is cleaned."""

import json

from lab import inventory as inv
from lab import inventory_more as m
from metadata import config


def s() -> dict:
    return m.settings(config.load())


def test_trait_readings_parse_and_refuse_partial_replies():
    reply = json.dumps(
        {
            "traits": [
                {"n": 1, "material": "yes", "kind": "tool_weapon",
                 "terms": ["Macuahuitl", "obsidian sword", "corn", "a b c"]},
                {"n": 2, "material": "no", "kind": "", "terms": []},
            ]
        }
    )  # fmt: skip
    got = m.parse_traits(reply, 2, s())
    assert got[0] == {"material": True, "kind": "tool_weapon",
                      "terms": ["macuahuitl", "obsidian sword"]}  # fmt: skip
    assert got[1]["material"] is False
    assert m.parse_traits(reply, 3, s()) is None  # a trait left unanswered
    assert m.parse_traits('{"traits": [{"n": 1, "material": "maybe"}]}', 1, s()) is None
    bad_kind = '{"traits": [{"n": 1, "material": "yes", "kind": "weapon", "terms": []}]}'
    assert m.parse_traits(bad_kind, 1, s()) is None


def test_kirchhoff_list_swaps_in_and_restores_the_model_list():
    items = [
        {"id": "I13", "group": "I", "kind": "tool_weapon",
         "terms_union": ["macuahuitl", "obsidian sword"], "terms_intersection": ["macuahuitl"]},
        {"id": "IIj5", "group": "II", "kind": "plant_food",
         "terms_union": ["avocado"], "terms_intersection": []},
    ]  # fmt: skip
    lx = m.kirchhoff_lexicon(items, "union")
    assert set(lx["items"]) == {"I13", "IIj5"}
    assert lx["items"]["I13"]["category"] == "tools_weapons"
    assert "obsidian swords" in lx["multi"]
    assert set(m.kirchhoff_lexicon(items, "intersection")["items"]) == {"I13"}
    before = len(inv.LEMMAS)
    with m.using(lx):
        words = inv.words_of("two obsidian swords, a macuahuitl and avocados; a sword")
        assert [lm for _, lm in inv.occurrences(words)] == ["I13", "I13", "IIj5"]
        rates = m.group_rates(
            {"t": {"whole": {"I13": 2, "IIj5": 1}, "words": 10000, "world": "x"}}, lx
        )
        assert rates["t"]["group_I_per_10k"] == 2 and rates["t"]["group_II_III_per_10k"] == 1
    assert len(inv.LEMMAS) == before and "sword" in inv.INDEX


def test_gates_text_keeps_landa_and_drops_notes_and_navigation(tmp_path, monkeypatch):
    raw = (
        "=== ybac04.htm ===\nMap page | Internet Sacred Text Archive\nGates's map\n"
        "=== ybac05.htm ===\nI. Description | Internet Sacred Text Archive\nSacred Texts\n"
        "Yucatan, by Diego de Landa, tr. William Gates, [1937], at sacred-texts.com\n"
        "Yucatan is not an island.\np. 2\nThey grow maize.\nFootnotes\n2:* A note by Gates.\n"
        "Next: II.\n=== ybac57.htm ===\nAdditional document\nat sacred-texts.com\nNot Landa.\n"
    )
    f = tmp_path / "gates.txt"
    f.write_text(raw)
    monkeypatch.setattr(m, "GATES", f)
    got = m.gates_text(s())
    assert got == "Yucatan is not an island.\nThey grow maize."


def test_use_replies_need_every_item():
    job = {"items": ['"sword"', '"lamb"']}
    ok = '{"uses": [{"n": 1, "use": "THING"}, {"n": 2, "use": "FIGURE"}]}'
    assert m.parse_use_job(ok, job) == ["THING", "FIGURE"]
    assert m.parse_use_job('{"uses": [{"n": 1, "use": "THING"}]}', job) is None
