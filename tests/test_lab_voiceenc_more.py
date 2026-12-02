"""BOM-101 more writers: the extended set leaves the six as they were; the new filters and the
paired scores behave as stated (no model, no corpus text)."""

import numpy as np

from lab import twovoices as tv
from lab import voiceenc_more as vm
from metadata import config


def _unit(*xs):
    v = np.array(xs, dtype=float)
    return v / np.linalg.norm(v)


def test_the_six_are_unchanged_in_the_extended_set():
    six = {w: s for w, s in tv.SPEC.items() if w not in tv.EXCLUDED_AFTER_CHECK}
    assert {w: vm.WRITERS[w] for w in six} == six
    assert not set(vm.MORE) & set(tv.SPEC)
    assert all(w in vm.HAND for w in six)


def test_every_new_writer_has_both_voices_with_rules_and_a_hand_check_or_a_shortfall():
    for w, s in vm.MORE.items():
        for v in tv.VOICES:
            assert s[v] and s[f"{v}_rule"]
            for src in s[v]:
                assert src[0] in ("file", "door", "glob")
                for a, b in src[2] or []:
                    assert 0 <= a < b
        # Brothers is specified only so the rule can count him short
        assert w in vm.HAND or w == "richard_brothers"
    assert "richard_brothers" not in vm.CHECKED


def test_refs_filter_drops_reference_notes_and_their_continuations_only():
    lines = ["I saw an angel.", "See Isaiah 14:12-20; Ezekiel", "28:1-19", "", "Then I saw."]
    assert tv.drop_refs(lines) == ["I saw an angel.", "", "", "", "Then I saw."]


def test_narrow_filter_drops_long_lines_with_spaces_collapsed():
    short = "Dear  Sir, — I  congratulate  you,  not  on  any"
    long_ = "^ John Flaxman (1755-1826), the celebrated sculptor and draughts-"
    assert tv.drop_wide([short, long_], 56) == [short, ""]


def test_settings_are_in_the_config():
    m = config.load()["lab"]["voice_encoder_more"]
    assert m["voice"] in m["snapshots"]
    assert set(m["never_seen"]) >= set(vm.MORE) - {"richard_brothers"}
    names = vm.encoders(config.load())
    assert list(names)[:2] == ["bom30", "v2"] and all(s in names for s in m["snapshots"])


def test_macro_of_averages_the_kept_writers_both_directions():
    r = {"a|ordinary_to_prophetic": 1.0, "a|prophetic_to_ordinary": 0.0, "b|x": 0.5}
    assert vm.macro_of(r, ["a"]) == 0.5
    assert vm.macro_of(r, ["c"]) is None


def test_paired_draws_give_zero_difference_for_the_same_vectors():
    z = {
        w: {
            "prophetic": np.array([_unit(*p)] * 3),
            "ordinary": np.array([_unit(*p) + 0.01] * 3),
        }
        for w, p in (("a", (1, 0, 0)), ("b", (0, 1, 0)), ("c", (0, 0, 1)))
    }
    cfg = {
        "seed": 1,
        "lab": {
            "voice_encoder_more": {"resamples": 5, "seed": "t"},
            "two_voices": {"train_chunks": 2},
        },
    }
    res = vm.paired({"v2": z, "step_00250": z}, cfg, {"all": ["a", "b", "c"], "new": ["c"]})
    assert res["macro"]["v2"]["all"] == [1.0, 1.0, 1.0]
    assert res["difference_from_v2"]["step_00250"]["new"] == [0.0, 0.0, 0.0]
