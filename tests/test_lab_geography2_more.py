"""BOM-116 What's left: scholar tables beside the model's; the maps panel (lab.geography2_more)."""

import json

from lab import geography2_more as m


def rel(kind, **kw):
    return {"kind": kind, "refs": ["x"], **kw}


def test_chunks_keep_lines_whole_and_bounded():
    text = "\n".join(" ".join(["w"] * 30) for _ in range(10))
    got = m.chunks(text, 100)
    assert len(got) == 4 and all(len(c.split()) <= 100 for c in got)
    assert sum(len(c.split()) for c in got) == 300


def test_compare_directions_and_reversals():
    a = rel("direction", a="manti", b="zarahemla", dir="S")
    assert m.compare(a, rel("direction", a="manti", b="zarahemla", dir="SW")) == "stated"
    assert m.compare(a, rel("direction", a="zarahemla", b="manti", dir="N")) == "stated"
    assert m.compare(a, rel("direction", a="manti", b="zarahemla", dir="N")) == "contradicted"
    assert m.compare(a, rel("direction", a="manti", b="zarahemla", dir="E")) == "other value"
    h = rel("higher", a="nephi", b="zarahemla")
    assert m.compare(h, rel("higher", a="zarahemla", b="nephi")) == "contradicted"
    s = rel("sea", a="moroni", side="E")
    assert m.compare(s, rel("sea", a="moroni", side=None)) == "stated"


def test_score_counts_each_relation_once():
    scholar = [
        rel("direction", a="manti", b="zarahemla", dir="S"),
        rel("higher", a="nephi", b="zarahemla"),
        rel("water", a="east sea"),
        rel("near", a="bountiful", b="desolation"),
    ]
    model = [
        rel("direction", a="zarahemla", b="manti", dir="N"),
        rel("higher", a="zarahemla", b="nephi"),
        rel("near", a="bountiful", b="zarahemla"),
    ]
    s = m.score(scholar, model)
    assert s["counts"] == {
        "stated": 1,
        "contradicted": 1,
        "absent, a place not named": 2,
    }
    assert s["coverage"] == 0.25 and len(s["contradictions"]) == 1


def test_on_places_and_agreed():
    t = [rel("near", a="a", b="b"), rel("near", a="a", b="c")]
    assert m.on_places(t, {"a", "b"}) == [t[0]]
    first = [rel("near", a="a", b="b", window="w1", ref="r"), rel("water", a="a", window="w1",
                                                                   ref="r")]  # fmt: skip
    second = [rel("near", a="b", b="a", window="w1", ref="r")]
    got = m.agreed(first, second, set())
    assert [r["kind"] for r in got] == ["near"]


def test_set_aside_moves_unreadable(tmp_path, monkeypatch):
    monkeypatch.setattr(m, "out", lambda p: p)
    f = tmp_path / "answers.jsonl"
    rows = [
        {"id": "t:1", "reply": "[]"},
        {"id": "t:2", "reply": "no idea"},
        {"id": "t:3#2", "reply": "NONE"},
        {"id": "t:4#2", "reply": "garbled"},
    ]
    f.write_text("".join(json.dumps(r) + "\n" for r in rows))
    assert m.set_aside(f) == {"kept": 2, "set_aside": 2}
    kept = [json.loads(x)["id"] for x in f.read_text().splitlines()]
    assert kept == ["t:1", "t:3#2"]
    side = tmp_path / "answers_unreadable.jsonl"
    assert len(side.read_text().splitlines()) == 2
