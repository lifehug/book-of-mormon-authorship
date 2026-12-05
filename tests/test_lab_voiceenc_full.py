"""BOM-101 full size: the two-voice sides keep the writer's own scripture voice and drop King James
quotations; two-voice steps pair one author's two voices; the Mac run's draws are unchanged; the
pod driver's snapshot list and spend projection."""

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

from lab import voiceenc as ve
from lab import voiceenc_pod as vp
from tests.test_lab_voiceenc import _cfg


def _full(**over):
    cfg = _cfg()
    cfg["lab"]["voice_encoder_full"] = {"voice_step_share": 0.5, "scripture_min_markers": 2,
                                        "ordinary_max_markers": 0, "seed": "f", **over}  # fmt: skip
    return cfg


def test_marker_counts_and_quotations():
    data = np.array([[5, 5, 1, 2], [1, 2, 3, 4], [5, 6, 6, 9]], dtype=np.uint16)
    assert ve.marker_counts(data, np.array([5, 6], dtype=np.uint16), block=2).tolist() == [2, 0, 3]
    bible = np.array([[1, 2, 3, 4, 7, 7]], dtype=np.uint16)
    kh = np.unique(ve.gram_hashes(bible, 3))
    assert ve.quoting(data, kh, 3, block=1).tolist() == [False, True, False]


def test_voice_sides_need_a_full_episode_each_side_and_skip_quotes():
    works = [{"split": "train", "author": "a", "rows": [0, 1, 2, 3]},
             {"split": "train", "author": "a", "rows": [4, 5]},
             {"split": "train", "author": "b", "rows": [6, 7, 8]}]  # fmt: skip
    counts = np.array([3, 0, 4, 0, 5, 1, 3, 0, 0])
    v = {"scripture_min_markers": 3, "ordinary_max_markers": 0}
    sides = ve.voice_sides(works, counts, quotes=set(), v=v, per=2)
    assert sides == [{"split": "train", "author": "a", "scripture": [0, 2, 4],
                      "ordinary": [1, 3]}]  # fmt: skip
    assert ve.voice_sides(works, counts, quotes={0, 2}, v=v, per=2) == []  # 4 alone is too few


def _voice_draws(tmp_path):
    from tests.test_lab_voiceenc import _draws

    _draws(tmp_path)  # works.parquet and pairs.parquet
    rows = [{"split": "train" if i < 8 else "validation", "author": f"author{i:02d}",
             "scripture": [8 * i, 8 * i + 1], "ordinary": [8 * i + 2, 8 * i + 3]}
            for i in range(12)]  # fmt: skip
    pq.write_table(pa.Table.from_pylist(rows), tmp_path / "voice_rows.parquet")
    data = np.arange(96 * 16, dtype=np.uint16)
    return ve.Draws(
        _full(), data=data, d=tmp_path, full=True, voice=tmp_path / "voice_rows.parquet"
    )


def test_voice_steps_pair_one_authors_two_voices(tmp_path):
    dr = _voice_draws(tmp_path)
    kinds = [dr.plan(i, 4)[0] for i in range(200)]
    assert 60 < kinds.count("voice") < 140  # about half
    i = kinds.index("voice")
    kind, picks = dr.plan(i, 4)
    assert len({a for a, _, _ in picks}) == 4
    assert all((w1, w2) == (ve.SCRIPTURE, ve.ORDINARY) for _, w1, w2 in picks)
    assert all(a < "author08" for a, _, _ in picks)  # training authors only
    vv = dr.voice_verification_set("validation", 4, 2, "t")
    assert len(vv["items"]) == 4 and vv["a"].shape == (4, 2, 16)
    for k, js in enumerate(vv["neg"]):
        assert k not in js and len(js) == 2


def test_mac_draws_unchanged_without_voice_steps(tmp_path):
    from tests.test_lab_voiceenc import _draws

    mac = _draws(tmp_path)
    assert all(mac.plan(i, 4)[0] != "voice" for i in range(50))
    assert mac.voice == {}


def test_select_score_uses_both_sets_when_present():
    assert ve.select_score({"auc": 0.8}) == 0.8
    assert abs(ve.select_score({"auc": 0.8, "voice_auc": 0.6}) - 0.7) < 1e-12


def test_snapshot_list_and_projection():
    names = vp.snapshot_names(20000, 250)
    assert len(names) == 80 and names[0] == "step_00250.pt" and names[-1] == "step_20000.pt"
    assert vp.snapshot_names(30, 250) == ["step_00030.pt"]
    # 10,000 steps left at 0.9 s = 2.5 h; fetching is quicker, so training sets the time
    p = vp.projection(10.0, 2.69, 10000, 0.9, 10, 150, tail_hours=0.4)
    assert abs(p - (10.0 + 2.69 * 2.9)) < 1e-9
    # fetching behind training sets the time instead
    assert vp.projection(0.0, 2.0, 0, 1.0, 120, 150, tail_hours=0.0) == 2.0 * 5.0
    assert vp.spend({}) == 0.0


def test_kept_step_is_the_last_kept_snapshot():
    from lab import voiceenc_full_eval as vfe

    lines = ['{"step": 0, "validation_auc": 0.8}', '{"step": 250, "kept": true}',
             '{"step": 251, "loss": 1.0}', '{"step": 500, "kept": true}',
             '{"step": 750}']  # fmt: skip
    assert vfe.kept_step(lines) == 500
    assert vfe.kept_step(['{"step": 1}']) is None


def test_verdict_reads_the_never_seen_interval():
    from lab import voiceenc_full_eval as vfe

    def sc(ns, six, w):
        return {
            "cross_voice_macro": {"never_seen": ns, "six": six},
            "known_answer": {"cosine": {"prophetic": {"macro": w}, "ordinary": {"macro": w}}},
        }

    more = {"scores": {"bom30": sc(0.66, 0.70, 0.9), "v2": sc(0.73, 0.75, 0.9),
                       "k": sc(0.80, 0.80, 0.9)},
            "paired": {"difference_from_v2": {"k": {"never_seen": [0.01, 0.07, 0.12],
                                                    "six": [0.01, 0.05, 0.09]}}}}  # fmt: skip
    held = {"encoders": {"v2": {"all": {"auc": 0.81}}, "k": {"all": {"auc": 0.82}}}}
    nob = {"encoders": {"v2": {"all": {"auc": 0.955}}, "k": {"all": {"auc": 0.95}}}}
    cfg = {"lab": {"voice_encoder": {"within_voice_tolerance": 0.03}}}
    v = vfe.verdict(more, held, nob, "k", cfg)
    assert v["never_seen_vs_v2"] == "yes" and v["gain"] and v["mac_rule"]["A"]
    more["paired"]["difference_from_v2"]["k"]["never_seen"] = [-0.01, 0.07, 0.12]
    assert vfe.verdict(more, held, nob, "k", cfg)["never_seen_vs_v2"] == "cannot tell"
    more["scores"]["k"]["cross_voice_macro"]["never_seen"] = 0.70
    v = vfe.verdict(more, held, nob, "k", cfg)
    assert v["never_seen_vs_v2"] == "no" and not v["gain"]


def test_no_cap_means_no_stop_but_a_funds_warning(monkeypatch):
    monkeypatch.setattr(vp, "log", lambda m: None)
    s = {"balance_before": 146.0}
    assert vp.over_cap(s, 50.0, {"cap_usd": 40}) and not s.get("warned")
    assert not vp.over_cap(s, 50.0, {"cap_usd": None, "warn_usd": 80})
    assert not s.get("warned")
    assert not vp.over_cap(s, 90.0, {"cap_usd": None, "warn_usd": 80}) and s["warned"]
