"""BOM-107: the ported Dubremetz-Nivre and Schneider detectors find a textbook antimetabole and
read the shipped model."""

from lab.chiasmus_detectors import (
    absurd,
    best_f1,
    dn_candidates,
    dn_features,
    dn_model,
    dn_score,
    sch_candidates,
    sch_features,
)


def toy() -> dict:
    tok = "all for one , and one for all .".split()
    return {"tok": tok, "lem": [t.lower() for t in tok], "tag": ["DT", "IN", "CD", ",", "CC",
            "CD", "IN", "DT", "."], "pos": ["DET", "ADP", "NUM", "PUNCT", "CCONJ", "NUM", "ADP",
            "DET", "PUNCT"], "dep": ["x"] * 9, "sent": [0] * 9, "unit": ["u"] * 9}  # fmt: skip


def test_absurd_words_are_not_candidates() -> None:
    assert absurd(",") and absurd("-") and absurd("'")
    assert not absurd("all")


def test_dn_finds_all_for_one_and_scores_it() -> None:
    d = toy()
    cands = list(dn_candidates(d["lem"], 30))
    assert (0, 2, 5, 7) in cands
    from pathlib import Path

    import pytest

    if not Path("data/corpus/lab/sources/chiasmus/chiasmus_detector_dubremetz/model.pkl").exists():
        pytest.skip("the Dubremetz-Nivre model file is local data (data/corpus), absent in CI")
    coef, b0, stop = dn_model()
    assert len(coef) == 17 and "the" in stop
    f = dn_features(d, 0, 2, 5, 7, set(stop))
    assert len(f) == 17
    assert 0.0 < dn_score(f, coef, b0) < 1.0


def test_schneider_candidates_and_features() -> None:
    d = toy()
    cands = list(sch_candidates(d["pos"], 20, {"PUNCT"}))
    assert (0, 2, 5, 7) in cands
    f = sch_features(d, (0, 2, 5, 7), [None] * 9)
    assert len(f) == 33


def test_best_f1_picks_the_separating_threshold() -> None:
    r = best_f1([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9])
    assert r["threshold"] == 0.8 and r["f1"] == 1.0
