"""BOM-100 follow-up: the converged voice reference's own pieces behave as stated (no model,
no text)."""

import numpy as np

from eval.list_size import scale_scores
from lab.voiceref_conv import list_accuracy, reading, rename, split_val, stop_rule, strict_scale


def test_split_val_takes_the_tail():
    tr, va = split_val(list(range(100)), 0.1)
    assert tr == list(range(90)) and va == list(range(90, 100))
    assert split_val([1, 2], 0.1) == ([1], [2])  # at least one token


def test_stop_rule_patience_min_delta_and_cap():
    # improves to epoch 2, then two epochs without a gain of at least 0.01: stop, keep 2
    assert stop_rule([3.0, 2.9, 2.8, 2.795, 2.81], 0.01, 2, 40) == (True, 2, "converged")
    # one epoch without improving is not enough
    assert stop_rule([3.0, 2.9, 2.8, 2.8], 0.01, 2, 40)[0] is False
    # a small gain below min_delta does not reset the count, nor move the best
    assert stop_rule([3.0, 2.9, 2.895, 2.892], 0.01, 2, 40) == (True, 1, "converged")
    # the cap
    stop, best, why = stop_rule([3.0, 2.0, 1.0], 0.01, 2, 2)
    assert stop and best == 2 and why.startswith("not converged")


def test_strict_scale_matches_the_study_and_skips_own_rows():
    rng = np.random.default_rng(0)
    names = ["a", "b", "c", "d"]
    row_author = ["a"] * 3 + ["b"] * 3 + ["c"] * 3 + ["d"] * 3
    X = rng.normal(size=(12, 4))
    late = {"c", "d"}
    got = strict_scale(X, row_author, names, late)
    cohort = X[:6].copy()  # a's and b's rows scale c's and d's
    cohort[:3, 0] = np.nan
    cohort[3:, 1] = np.nan
    assert np.allclose(got[6:], scale_scores(X[6:], cohort))


def test_a_per_test_shift_never_changes_the_unscaled_lists():
    rng = np.random.default_rng(1)
    names = ["a", "b", "c"]
    X = rng.normal(size=(6, 3))
    rows = {"a": [0, 1], "b": [2, 3], "c": [4, 5]}
    lists = {a: {"random": {2: [sorted([a, o]) for o in names if o != a]}, "similar": {3: [names]}}
             for a in names}  # fmt: skip
    shifted = X - rng.normal(size=(6, 1)) * 5
    assert list_accuracy(X, rows, names, lists) == list_accuracy(shifted, rows, names, lists)
    perfect = np.array([[0, 1, 1], [0, 1, 1], [1, 0, 1], [1, 0, 1], [1, 1, 0], [1, 1, 0.0]])
    acc = list_accuracy(perfect, rows, names, lists)
    assert all(v == 1.0 for t in acc.values() for n in t.values() for v in n.values())


def test_reading_and_rename():
    assert reading(-0.01, 0.02, 0.05) == "keeps accuracy"
    assert reading(-0.2, -0.06, 0.05) == "costs accuracy"
    assert reading(-0.2, 0.01, 0.05) == "cannot tell"
    assert rename({"voice_out_scaled": {"x_voice_out": 1}, "k": [1]}, "voice_out", "conv") == {
        "conv_scaled": {"x_conv": 1},
        "k": [1],
    }
