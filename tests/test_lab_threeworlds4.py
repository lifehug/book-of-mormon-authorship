"""BOM-109 fourth design: settings, added words, cuts, the switched absence rule, the D2 recode,
the kept-feature rule and the D2 check's grading (lab.threeworlds4). No corpus text and no judge:
every case is built by hand."""

import copy

import pytest

from lab import threeworlds2 as tw
from lab import threeworlds3 as t3
from lab import threeworlds3_features as feat3
from lab import threeworlds4 as t4
from lab import threeworlds4_features as feat4
from metadata import config


@pytest.fixture(scope="module")
def cfg():
    return copy.deepcopy(config.load())


def test_every_analytic_value_is_in_the_config(cfg):
    s4 = t4.settings4(cfg)
    for k in ("absence", "absence_variants", "fiction_rows", "kept_rule", "kept_min_settled",
              "drop_rows", "rows_pooled", "d2_features", "d2_seed", "d2_bar_synthetic",
              "d2_real_n", "d2_bar_agree", "d2_second_reader", "cuts", "texts_add", "merge",
              "marker_context", "excluded"):  # fmt: skip
        assert k in s4
    assert s4["absence"] == "silence_nonfiction"
    assert set(s4["absence_variants"]) == {"explicit", "silence_nonfiction"}
    assert s4["kept_rule"] == "two_of_three" and s4["kept_min_settled"] == 2
    assert s4["d2_bar_synthetic"] == 0.85 and s4["d2_bar_agree"] == 0.8
    assert len(s4["d2_features"]) == 12 and "book" not in s4["fiction_rows"]
    assert "landa_tozzer_1941" in s4["excluded"]


def test_overlay_adds_texts_and_drops_newspapers(cfg):
    before = copy.deepcopy(cfg)
    c4 = t4.cfg4(cfg)
    assert cfg == before  # not mutated
    s = tw.settings(c4)
    s3 = tw.settings(t3.cfg3(cfg))
    assert s["seed"] == s3["seed"] and s["sample_per_feature"] == s3["sample_per_feature"]
    assert "s_newspapers" not in s["rows_pooled"]["america_1820s"]
    assert "s_newspapers" in s3["rows_pooled"]["america_1820s"]  # the third design is untouched
    for n in t4.settings4(cfg)["texts_add"]:
        assert n in s["texts"]
    assert "roys_chumayel_1933" in s["texts"]
    assert set(t4.settings4(cfg)["merge"].values()) <= set(s["texts"])


def test_added_words_are_new_and_known_features():
    third = t3.features3
    with third():
        old = {f: {w for w, _c in rows} for f, rows in tw.MARKERS.items()}
    with t4._markers(feat4.added_table()):
        added = {f: {w for w, _c in rows} for f, rows in tw.MARKERS.items()}
    assert set(added) <= set(feat3.FEATURES)
    for f, words in added.items():
        assert not words & old[f], f  # none is a marker of the third design
    assert tw.feat.__name__ == "lab.threeworlds2_features"  # restored


def test_added_hits_context_and_overlap(cfg):
    far = " ".join(["and then they went on"] * 10)
    text = (
        "The priests climbed the cues of the city. They ate fowls of the country and Indian "
        "fowl. They made pulque from the aloe of Mexico. " + far + " Myrrh and aloes were sold "
        "in the old market. The teocalli stood high. They drew their blood at the feast."
    )
    spans, hits = t4.added_hits(text, cfg)
    got = sorted({f for f, _a, _b in hits})
    assert got == ["maguey_pulque", "pyramids", "turkeys"]
    words = [" ".join(text[spans[i][0] : spans[i][1]] for i in range(a, b)) for f, a, b in hits]
    assert "aloe" in words and "aloes" not in words  # Jerusalem's aloes have no Mexican word near
    assert "teocalli" not in words  # a third-design marker, not an added hit


def test_cut_markers():
    raw = "contents: BOOK ONE ... BOOK TWO\nBOOK ONE\ntext of one\nBOOK TWO\ntext of two"
    assert t4.cut(raw, "BOOK ONE", "BOOK TWO", 2) == "BOOK ONE\ntext of one"
    assert t4.cut(raw, "BOOK ONE", None, 2).endswith("text of two")
    assert t4.cut(raw, "BOOK THREE", None) is None
    assert t4.cut(raw, "BOOK ONE", "BOOK NINE", 2) is None  # never cut elsewhere


def _ments(fid, have_ids, topic_have, words=50000):
    sample = [{"id": i, "feature": fid} for i in have_ids]
    mates = [f for f, v in feat3.FEATURES.items() if v[1] == feat3.FEATURES[fid][1] and f != fid]
    for n in range(topic_have):
        sample.append({"id": f"m{n}", "feature": mates[0]})
    return sample, words


def test_absence_rule_switch(cfg):
    s = tw.settings(t4.cfg4(cfg))
    sample, words = _ments("horses", [], 3)
    parsed = {f"m{n}": ("S", "H", "M") for n in range(3)}
    third = t4.stated(sample, parsed, words, s, "third", False)
    assert third["horses"] == "absent"
    assert t4.stated(sample, parsed, words, s, "explicit", False)["horses"] == "not stated"
    assert t4.stated(sample, parsed, words, s, "silence_nonfiction", False)["horses"] == "absent"
    assert t4.stated(sample, parsed, words, s, "silence_nonfiction", True)["horses"] == "not stated"
    lack = sample + [{"id": "l", "feature": "horses"}]
    parsed_l = {**parsed, "l": ("S", "L", "M")}
    for mode in ("third", "explicit", "silence_nonfiction"):
        assert t4.stated(lack, parsed_l, 1000, s, mode, True)["horses"] == "absent"
    with t3.features3():  # set to "third", the switch is the second design's own rule
        assert third == tw.stated(sample, parsed, words, s)


def test_d2_recode(cfg):
    sample = [{"id": f"x|swine|{n}", "feature": "swine"} for n in range(4)]
    sample.append({"id": "x|maize|0", "feature": "maize"})
    parsed = {x["id"]: ("S", "H", "M") for x in sample}
    answers = {"x|swine|0#d2": "N", "x|swine|1#d2": "B", "x|swine|2#d2": "K"}
    got, st = t4.recode(sample, parsed, answers, cfg, log=False)
    assert got["x|swine|0"] == ("S", "W", "M") and got["x|swine|1"] == ("S", "B", "M")
    assert got["x|swine|2"] == ("S", "H", "M")
    assert "x|swine|3" not in got and st["open"] == 1  # no second answer: open, never "stands"
    assert got["x|maize|0"] == ("S", "H", "M") and st["asked"] == 4  # not a D2 feature


def _values(table):
    return {f: {w: {"value": v} for w, v in zip(feat3.WORLDS, vals, strict=True)}
            for f, vals in table.items()}  # fmt: skip


def test_kept_two_of_three():
    u, p, a = "unsettled", "present", "absent"
    values = _values({"horses": (p, u, a, p), "coins": (p, u, u, u), "maize": (a, p, p, p),
                      "elephants": (a, a, a, a), "firearms": (u, a, u, p),
                      "swine": (a, a, a, p)})  # fmt: skip
    keep, dropped = t4.kept_features(values, "two_of_three", 2)
    assert sorted(keep) == ["horses", "maize", "swine"]
    assert set(dropped["unsettled"]) == {"coins", "firearms"}
    assert dropped["concordant"] == ["elephants"]
    keep3, _d = t4.kept_features(values, "third", 2)
    assert "horses" not in keep3 and "maize" in keep3


def test_d2_synthetic_and_grading(cfg):
    syn = t4.d2_synthetic(cfg)
    assert len(syn) == 40 and len({r["id"] for r in syn}) == 40
    keys = [r["key"] for r in syn]
    assert keys.count("K") == 15 and keys.count("N") == 15 and keys.count("B") == 10
    meta = {"d2_synthetic": syn, "d2_real": ["r1", "r2"]}
    key = {r["id"]: r["key"] for r in syn}
    real = {"r1#d2": "K", "r1#d2#opus": "K", "r2#d2": "N", "r2#d2#opus": "B"}
    res = t4.d2_check(meta, {**key, **real}, cfg, log=False)
    assert res["passed"] and res["synthetic"]["right_binary_share"] == 1.0
    assert res["real"]["agree_binary"] == 1.0 and res["real"]["agree_three_way"] == 0.5
    naive = {r["id"]: "K" for r in syn}
    assert not t4.d2_check(meta, {**naive, **real}, cfg, log=False)["passed"]
    assert t4.d2_check(meta, key, cfg, log=False)["state"] == "open"


def test_d2_prompt_is_neutral():
    q = t4.prompt_d2("horses (kept, ridden or driven)", "the people", "they rode [[horses]]")
    for word in ("Mormon", "Nephi", "Lehi", "Joseph Smith", "anachronism"):
        assert word.lower() not in q.lower()
    assert "Reply with one letter: N, B or K." in q
    assert t4.d2_letter("N") == "N" and t4.d2_letter("**B**") == "B" and t4.d2_letter("x") is None


def test_ids_and_variants():
    assert t4.is_vocab("diaz|pyramids|v3") and not t4.is_vocab("diaz|pyramids|3")
    assert set(t4.VARIANTS) >= {"third_recomputed", "D1_explicit", "D1_silence_nonfiction",
                                "D4_no_newspapers", "D5_two_of_three",
                                "D1_silence_nonfiction_D4_D5"}  # fmt: skip


def test_held_out_scores_a_text_against_profiles_without_it(cfg, monkeypatch):
    """BOM-109 What's left: a held-out text is scored against world values built without it."""
    f1, f2, f3 = list(feat3.FEATURES)[:3]
    worlds = {"near_east": ("native", ("present", "absent", "present")),
              "mesoamerica": ("native", ("absent", "present", "absent")),
              "america_1820s": ("s_antiquities", ("absent", "absent", "present"))}  # fmt: skip
    texts, states = [], {}
    for w, (row, vals) in worlds.items():
        for k in range(3):
            n = f"{w}_{k}"
            texts.append({"name": n, "role": "reference", "row": row, "world": w})
            states[n] = {**dict.fromkeys(feat3.FEATURES, "not stated"),
                         **dict(zip((f1, f2, f3), vals, strict=True))}  # fmt: skip
    ments = {t["name"]: {"words": 50000} for t in texts}
    seen = []

    def fake_score(ts, *_a, **_k):
        seen.append(len(ts))
        return {t["name"]: states[t["name"]] for t in ts}, {}, {}

    monkeypatch.setattr(t4, "score_texts", fake_score)
    res = t4.held_out(cfg, texts, ments, {}, {"absence": "silence_nonfiction",
                                              "kept": "two_of_three", "d2": True})  # fmt: skip
    assert seen == [9] and res["complete"]
    assert set(res["by_world"]) == {"near_east", "mesoamerica", "america_1820s"}
    for n, r in res["texts"].items():
        assert r["sides_with_own"], (n, r)  # each matches its own world's other two texts
    assert res["wrong_world_passes"] == 0


def test_parse_job_reads_d2_letters_for_made_up_and_real_ids():
    assert t4.parse_job("K", {"id": "d2syn|swine|own_plain"}) == "K"
    assert t4.parse_job("N", {"id": "diaz|swine|3#d2"}) == "N"
    assert t4.parse_job("B", {"id": "diaz|swine|3#d2#opus"}) == "B"
    assert t4.parse_job("S,H,M", {"id": "diaz|swine|3"}) == ("S", "H", "M")
    assert t4.parse_job("maybe", {"id": "diaz|swine|3"}) is None
    assert t4.parse_job(None, {"id": "d2syn|x|y"}) is None


def test_jobs_keep_the_check_draw_once_made():
    """A later jobs run (for d2_new) reuses the D2 check's real draw instead of redrawing it."""
    import inspect

    src = inspect.getsource(t4.cmd_jobs)
    assert 'meta_of().get("d2_real") or d2_real_draw(pool, cfg)' in src
