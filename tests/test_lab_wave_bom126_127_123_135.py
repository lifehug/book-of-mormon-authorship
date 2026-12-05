"""BOM-123, BOM-126, BOM-127, BOM-135 What's left (2026-12-04): the pure parts, on invented text."""

from lab import claimed_sources_davis as davis
from lab import claimed_sources_donofrio as don
from lab import combinations_second as second
from lab import mserrors_more as more
from lab import sermon_verses as sv
from metadata import config

CFG = config.load()


# ---- BOM-123 ---------------------------------------------------------------------------------


def test_kappa_and_agreement():
    assert second.kappa([("a", "a"), ("b", "b"), ("a", "a"), ("b", "b")]) == 1.0
    assert second.kappa([("a", "b"), ("b", "a")]) < 0
    ag = second.agreement(
        {"1": "freemasonry", "2": "crime"}, {"1": "freemasonry", "2": "political"}
    )
    assert ag["items"] == 2 and ag["same_label"] == 1
    assert ag["freemasonry_or_not_agreement"] == 1.0
    assert ag["disagreements"] == {"crime -> political": 1}


def test_pick_takes_every_use_in_the_years_and_a_seeded_rest():
    lab = {f"w{i}": [1800 + i, "works", "political"] for i in range(40)}
    s = {"years": [1827, 1830], "other_years": 5, "seed": 1}
    got = second.pick(lab, ["bom|1"], s)
    assert got[:4] == ["w27", "w28", "w29", "w30"] and "bom|1" in got and len(got) == 10
    assert got == second.pick(lab, ["bom|1"], s)


# ---- BOM-135 ---------------------------------------------------------------------------------


def test_verse_list_and_points():
    assert sv.verse_list("3, 5-7", 32) == [3, 5, 6, 7]
    assert sv.verse_list("NONE", 32) == []
    assert sv.verse_list("verses 3 and 4", 32) == [3, 4]
    assert sv.verse_list("40", 32) is None
    assert sv.verse_list("see above", 32) is None
    job = {"points": 3, "verses": 32}
    assert sv.parse_points("1: 2, 3\n2: NONE\n3: 30-32", job) == [[2, 3], [], [30, 31, 32]]
    assert sv.parse_points("1: 2\n3: 4", job) is None
    assert sv.parse_head("VERSES: 1, 9", {"verses": 32}) == [1, 9]


def test_lis_and_order():
    assert sv.lis([1, 3, 2, 4, 4]) == 4
    m = sv.measure([[1], [], [5, 6], [9]], 200, "t")
    assert m["matched"] == 3 and m["in_order"] == 3 and m["order_p"] > 0
    assert sv.order_p([1], 10, "t") == 1.0


def test_heads_cut_in_order(tmp_path):
    text = "Doctrine. This is evident, 1. A one. 2. B two. IMPROVEMENT. 1. C three. 2. D four."
    pats = [
        ["proof 1", r"1\.\s+A"],
        ["proof 2", r"2\.\s+B"],
        ["lesson 1", r"1\.\s+C"],
        ["lesson 2", r"2\.\s+D"],
    ]
    got = sv.heads(text, pats, "IMPROVEMENT")
    assert [n for n, _ in got] == ["proof 1", "proof 2", "lesson 1", "lesson 2"]
    assert got[1][1] == "2. B two." and got[3][1] == "2. D four."
    f = tmp_path / "v.txt"
    f.write_text(
        "2 Nephi Chapter 28\n\n28:1 First verse\nwrapped.\n28:2 Second.\n\n2 Nephi Chapter 29\n"
    )
    assert sv.chapter_verses(f, "2 Nephi", 28) == ["First verse wrapped.", "Second."]


# ---- BOM-126 ---------------------------------------------------------------------------------


def test_parse_elements_needs_all_fourteen():
    reply = "\n".join(f"{i}: {'YES - here' if i % 2 else 'NO'}" for i in range(1, 15))
    got = davis.parse_elements(reply)
    assert got is not None and sum(got) == 7 and got[0] is True
    assert davis.parse_elements("1: YES") is None


def test_foxe_sections_and_clean():
    f = {
        "heading": r"(?i)\bmartyrdom\b",
        "any_heading": r"(?i)^(the |an )?(martyrdom|account)\b",
        "max_heading_chars": 200,
        "min_words": 3,
        "max_words": 50,
    }
    text = "The Martyrdom of A\nhe was burnt ſoon after\nAn Account of the Church\nlong text"
    secs = davis.foxe_sections(text, f)
    assert len(secs) == 1 and "soon" in secs[0]["text"] and "Church" not in secs[0]["text"]
    assert davis.clean("a 〈◊〉 b") == "a b"


def test_donofrio_parse_pairs():
    page = """Compare the following parallels from Warren's History.
 Warren
 Book of Mormon
 the cause of liberty (p. 24)
 the cause of liberty (Alma 51:17)
 a free people (p. 33)
a free government (p. 65)
 a free people (Alma 21:21)
a free government (Alma 46:35)
"""
    items = don.parse(page, "Compare the following")
    assert len(items) == 2 and items[0]["table"] == "Warren"
    assert items[1]["bom"][1] == {
        "phrase": "a free government",
        "ref": "Alma 46:35",
        "norm": "a free government",
    }
    assert don.norm("liberty & property ... wives") == "liberty and property"
    assert don.band(3, 5).startswith("rare") and don.band(0, 5) == "in no work"


# ---- BOM-127 ---------------------------------------------------------------------------------


def test_skousen_items_through_the_rule():
    j = more.ms.Judge(CFG, {"there", "their", "weed", "reed", "also", "always"})
    assert j.near(more.synthetic(["there"], ["their"])) == "sound_alike"
    assert j.near(more.synthetic(["weed"], ["reed"])) != "sound_alike"
    item = {"ms": "printers", "written": ["cause"], "intended": ["cease"]}
    evs = [
        {"group": "printers", "D": ["cause"], "I": ["cease"], "class": "spelling"},
        {"group": "original", "D": ["cause"], "I": ["cease"], "class": "other"},
    ]
    assert [e["class"] for e in more.find_events(item, evs)] == ["spelling"]
    assert more.split_pages([{"page": 3, "text": "Chapter 26th And it came"}]) == [3]


def test_donofrio_holds_one_pass():
    don._init(["the cause of liberty", "a free people", "of liberty"])
    words = "in the cause of liberty and of liberty".split()
    assert don.holds(words) == [0, 2]


def test_sentinel_pages_and_counter_check(tmp_path):
    from lab import combinations_sentinel as sen

    (tmp_path / "wayne_sentinel_18280718_p1.txt").write_text("An  Anti-Masonic\nmeeting")
    (tmp_path / "notes.txt").write_text("x")
    pages = sen.sentinel_pages(tmp_path)
    assert pages == [
        {"paper": "sentinel", "date": "1828-07-18", "page": 1, "text": "an anti-masonic meeting"}
    ]
    years = {
        "sentinel|1824": {"words": 1000, "anti_mason_words": 0},
        "sentinel|1828": {"words": 1000, "anti_mason_words": 3},
    }
    s = {"before": [1823, 1825], "after": [1827, 1830], "anti_ratio_min": 20}
    assert sen.counter_check(years, s)["passed"]
    assert sen.reflector_pages(tmp_path / "absent") == []
