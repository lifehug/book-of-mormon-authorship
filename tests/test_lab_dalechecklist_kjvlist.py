"""BOM-112 What's left: the checklist drawn from the King James histories (kjvlist).
No judge and no corpus text: the lead arithmetic and its bootstrap on hand-made sets."""

from lab import dalechecklist as dc
from lab import dalechecklist_kjvlist as kl
from metadata import config


def test_settings():
    s = kl.settings(config.load())
    assert s["source_text"] == "kjv_historical_books" and s["draw_model"] == "opus"
    assert sum(s["category_counts"]) == 131 and s["kjv_bar"] == 0.75


def test_draw_prompt_names_no_people():
    assert "Do not name Israel, Judah" in kl.DRAW and "states or shows" in kl.DRAW
    assert "simulated judging by an AI model" in kl.DRAW


def test_lead_and_difference():
    items = [f"i{k}" for k in range(10)]
    sets = {dc.BOM: set(items[:8]), "a": set(items[:3]), "b": set(items[:5])}
    assert kl.lead(sets, items, dc.BOM, ["a", "b"]) == 0.3
    same = kl.lead_difference(sets, sets, items, items, ["a", "b"], 200, 1)
    assert same["point"] == 0.0 and same["reading"] == "not specific to the Maya"
    flat = {dc.BOM: set(items[:5]), "a": set(items[:5]), "b": set()}
    more = kl.lead_difference(sets, flat, items, items, ["a", "b"], 200, 1)
    assert more["point"] == 0.3


def test_parsers():
    assert kl.parse_draw("political | Kings rule cities.\nnoise") == [
        ("political", "Kings rule cities.")
    ]
    assert kl.parse_draw("nothing here") is None
