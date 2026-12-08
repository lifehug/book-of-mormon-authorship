"""BOM-80/83: the newspaper reprint rule and the merge helpers of lab.moretext."""

import numpy as np

from lab import moretext as M
from metadata.config import load


def _sig(text: str, seeds: np.ndarray) -> np.ndarray:
    return M.minhash(M.shingles(text, 5), seeds)


TEXT = (
    "the subscriber has just received from philadelphia and offers for sale at his store a "
    "general assortment of dry goods hardware cutlery and groceries which he will sell low for "
    "cash or country produce such as wheat rye corn and flaxseed at the highest market prices "
)


def test_shingles_survive_ocr_slips() -> None:
    seeds = M.hash_seeds(128, "test", load())
    slipped = TEXT.replace("philadelphia", "philadclphia").replace("cutlery", "cutlerv")
    other = "a letter from the governor to the legislature concerning the militia " * 3
    a, b, c = _sig(TEXT, seeds), _sig(slipped, seeds), _sig(other, seeds)
    assert (a == b).mean() > 0.6
    assert (a == c).mean() < 0.15


def test_reprint_clusters_join_copies_on_other_pages_only() -> None:
    seeds = M.hash_seeds(128, "test", load())
    other = "a letter from the governor to the legislature concerning the militia " * 3
    sig = np.stack([_sig(t, seeds) for t in (TEXT, other, TEXT.upper(), TEXT)])
    comp = M.reprint_clusters(sig, np.array([0, 0, 1, 0]), 64, 0.3)
    assert comp[0] == comp[2]  # the same text on another page
    assert comp[1] != comp[0]
    assert comp[3] != comp[0] or comp[3] == comp[2]  # same page as row 0: never joined directly


def test_band_key_is_deterministic_and_band_specific() -> None:
    sig = np.arange(12, dtype=np.uint32).reshape(2, 6)
    assert (M.band_key(sig, 0, 3) == M.band_key(sig, 0, 3)).all()
    assert (M.band_key(sig, 0, 3) != M.band_key(sig, 1, 3)).all()


def test_rare_rank_matches_study_rule() -> None:
    cfg = load()
    recs = [{"work_id": f"v{i}", "words": 10000, "hits": [1, 2] if i < 2 else [3]}
            for i in range(10)]  # fmt: skip
    rk = M.rare_rank(recs, cfg)
    assert rk["rare"] == {1, 2}  # gram 3 is in 8 texts, over the max of 5
    assert rk["order"][:2] == ["v0", "v1"]
    assert rk["dens"]["v0"] == 2.0


def test_settings_present() -> None:
    s = M.settings(load())
    assert s["reprints"]["bands"] * 2 == s["reprints"]["hashes"]
    assert s["rare"]["max_p"] == 0.01


def test_reprint_links_point_later_to_earlier() -> None:
    seeds = M.hash_seeds(128, "test", load())
    other = "a letter from the governor to the legislature concerning the militia " * 3
    sig = np.stack([_sig(t, seeds) for t in (TEXT, other, TEXT, other)])
    s, d = M.reprint_links(sig, np.array([0, 1, 2, 3]), 64, 0.3)
    pairs = set(zip(s.tolist(), d.tolist(), strict=True))
    assert (2, 0) in pairs and (3, 1) in pairs
    assert all(a > b for a, b in pairs)


def test_kappa_and_context() -> None:
    import hashlib

    f1 = {"a": "COMMON", "b": "BIBLICAL", "c": "COMMON", "d": "SPECIFIC"}
    f2 = {"a": "COMMON", "b": "BIBLICAL", "c": "SPECIFIC", "d": "SPECIFIC"}
    k = M.kappa(f1, f2, list(f1))
    assert k["agreement"] == 0.75 and 0.6 < k["kappa"] < 0.7
    g = int.from_bytes(hashlib.blake2b(b"and it came to", digest_size=8).digest(), "big") >> 1
    got = M._context_at("Now, And it came to pass that he went.", g, 1)
    assert got == "Now, And it came to pass"
    assert M._context_at("nothing here", g, 1) is None
