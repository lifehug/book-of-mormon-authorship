"""BOM-137: the use question's parser, prompt and check items."""

import json

from lab import anachronism_use as au
from metadata import config

USES = ["NOTE", "QUOTED", "VISION", "FIGURE", "NAME", "THING"]


def test_config_order_and_rates():
    s = au.settings(config.load())
    assert s["uses"] == USES
    assert s["rates"]["things"] == ["THING"]
    assert "NOTE" not in s["rates"]["own_words"]


def test_parse_reads_all_or_nothing():
    ok = json.dumps({"uses": [{"n": 1, "use": "thing"}, {"n": 2, "use": "FIGURE"}]})
    assert au.parse(ok, 2, USES) == ["THING", "FIGURE"]
    assert au.parse(ok, 3, USES) is None  # an item missing stays unreadable
    bad = json.dumps({"uses": [{"n": 1, "use": "OBJECT"}]})
    assert au.parse(bad, 1, USES) is None
    assert au.parse("no json", 1, USES) is None


def test_prompt_lists_uses_in_order():
    p = au.prompt("Israel", "a passage", ["clock", "sword"], USES)
    assert p.startswith(au.SIMULATED)
    assert [p.index(u + " =") for u in USES] == sorted(p.index(u + " =") for u in USES)
    assert "1. clock\n2. sword" in p


def test_check_items_eight_per_use():
    path = au.CARD / "check_items.json"
    if not path.exists():  # private repository not cloned
        return
    items = [x[1] for p in au.check_items()["passages"] for x in p["items"]]
    assert len(items) == 48
    assert all(items.count(u) == 8 for u in USES)


def test_parts_cover_the_book_once():
    from lab.numbers import EDITION

    parts = au.settings(config.load())["parts"]
    listed = [b for bs in parts.values() for b in bs]
    assert len(listed) == len(set(listed))
    held = {json.loads(x)["book"] for x in EDITION.read_text().splitlines()
            if json.loads(x).get("kind") == "body"}  # fmt: skip
    assert set(listed) == held


def test_part_of_takes_the_majority():
    parts = {"small": ["Omni", "Words of Mormon"], "abridgment": ["Mosiah"]}
    books = ["Omni"] * 4 + ["Words of Mormon"] * 2 + ["Mosiah"] * 3 + ["Mosiah"] * 3
    assert au.part_of(0, 6, books, parts) == "small"
    assert au.part_of(1, 6, books, parts) == "abridgment"
    tie = ["Omni"] * 3 + ["Mosiah"] * 3
    assert au.part_of(0, 6, tie, parts) == "small"  # a tie goes to the earlier part


def test_word_books_follow_the_text():
    from lab.numbers import bom_text

    books = au.word_books()
    assert len(books) == len(bom_text(False).split())
    assert books[0] == "1 Nephi" and books[-1] == "Moroni"
