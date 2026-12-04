"""BOM-124 follow-ups: reading the grades, agreement, intervals, verses holding a phrase."""

from lab.ntgrades import kappa, parse, verses_holding, wilson, windows


def test_parse_reads_the_first_word_only():
    assert parse("PROBABLE - shared wording and context") == "PROBABLE"
    assert parse("**none**: too general") == "NONE"
    assert parse("I think it is precise") is None


def test_kappa_perfect_and_weighted():
    a = ["PRECISE", "PROBABLE", "POSSIBLE", "NONE"]
    assert kappa(a, a) == 1.0
    b = ["PROBABLE", "POSSIBLE", "NONE", "NONE"]
    assert kappa(a, b) < kappa(a, b, weighted=True)


def test_wilson_interval_holds_the_share():
    lo, hi = wilson(20, 100)
    assert lo < 0.2 < hi
    assert wilson(0, 0) is None


def test_verses_holding_matches_whole_words():
    joined = [" are not of the world ", " they are not of the worldly "]
    assert verses_holding(["not", "of", "the", "world"], joined) == [0]


def test_windows_are_end_to_end():
    assert windows(list("abcdefg"), 3) == ["a b c", "d e f"]


def test_answers_in_reads_parts_not_the_second_reading(tmp_path):
    import json

    from lab.ntgrades import answers_in

    def put(name, rid, reply):
        (tmp_path / name).write_text(json.dumps({"id": rid, "reply": reply}) + "\n")

    put("answers_grades_part1.jsonl", "a", "NONE")
    put("answers_grades_part2.jsonl", "b", "PRECISE")
    put("answers_grades_second_part1.jsonl", "c", "NONE")
    put("answers_grades_part1_unreadable.jsonl", "d", "hmm")
    assert answers_in(tmp_path / "answers_grades.jsonl") == {"a": "NONE", "b": "PRECISE"}
