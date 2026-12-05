"""BOM-108 addendum: transcription units, learned rendering rules, King James recombinations."""

from collections import Counter

from lab.names_render import (
    close_share,
    cuneiform_units,
    dahpn_units,
    edit_distance,
    kjv_form,
    kjv_splices,
    learn,
    render,
    rules_from,
    strip_points,
)


def test_dahpn_units_keep_marks_and_brackets_and_drop_morpheme_signs():
    assert dahpn_units("Ma_[n]tȧn_ay") == ["m", "a", "[n]", "t", "ȧ", "n", "a", "y"]
    assert dahpn_units("ʾȧḥ_ī-šaḥr") == ["ʾ", "ȧ", "ḥ", "ī", "š", "a", "ḥ", "r"]
    assert dahpn_units("Šabʿ:at (Śabʿ:at)") == ["š", "a", "b", "ʿ", "a", "t"]
    assert dahpn_units("<i>(ha=)Mō*lïk:t</i>")[0] == "(ha)"


def test_cuneiform_units_fold_indices_and_write_a_plene_vowel_once():
    assert cuneiform_units("Ad-na-a-a") == ["a", "d", "n", "a"]
    assert cuneiform_units("Ya-ú-ḫa-zi") == ["y", "a", "u", "ḫ", "a", "z", "i"]


def test_strip_points_drops_cantillation_and_folds_finals_for_consonants():
    assert strip_points("נֹ֖חַ") == strip_points("נֹחַ")
    assert strip_points("אָדָם", vowels=False) == "אדמ"


def test_kjv_form_drops_possessives():
    assert kjv_form(Counter({"noahs": 50, "noah": 44})) == "noah"
    assert kjv_form(None) is None


def test_learned_rules_render_unseen_combinations():
    pairs = [
        (list("šam"), "sham"),
        (list("šab"), "shab"),
        (list("bam"), "bam"),
        (list("mab"), "mab"),
        (list("šim"), "shim"),
        (list("bim"), "bim"),
    ]
    prob = learn(pairs, 3, 10)
    rules = rules_from(pairs, prob, 3)
    assert rules["aligned"] == len(pairs)
    assert render(list("mabš"), rules, 1) == "mabsh"
    assert render(["[y]", "b"], rules, 1) == "b"  # an unseen bracketed unit is not said


def test_splices_are_new_names_of_the_asked_lengths():
    kjv = ["abraham", "nephtoah", "lehabim", "jeremiah", "ishmael"]
    got = kjv_splices(kjv, [5, 6], 20, 2, 1)
    assert got and all(len(x) in (5, 6) and x not in kjv for x in got)


def test_close_share_counts_exact_one_letter_and_splice():
    res = close_share(["abram", "abraz", "zzzzz"], {"abram", "ishmael"}, 3, 50, 1)
    assert res["share"][0] == round(2 / 3, 3)
    assert edit_distance("abram", "abraham") == 2
