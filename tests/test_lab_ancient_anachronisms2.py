"""BOM-136: Sacred Texts pages are read without notes, the wave-2 config keeps BOM-134's method,
and the planted check gates the score."""

import json

import pytest

from lab import ancient_anachronisms as aa
from lab import ancient_anachronisms2 as w2
from metadata import config

PAGE = """<html><head><title>A Book: Chapter 1 | Internet Sacred Text Archive</title></head>
<body><center><a href="index.htm">Index</a> <a href="p0.htm">Previous</a></center><hr/>
<h3>CHAPTER I.</h3>
<p><span class="margnote"><font size="-1">5.</font></span>The king rode out <a href="#fn_1">
<font size="1">1</font></a> to the river.{p. 20}</p>
<font size=2><p>[1. An editor's note about chariots.]</p></font>
<p>[paragraph continues] And he returned.</p>
<p>Next: Chapter 2</p>
<h3>Footnotes</h3><p>1. A footnote about steel.</p>
</body></html>"""


def test_page_text_keeps_the_text_and_drops_notes_and_navigation():
    got = aa.page_text(PAGE)
    assert "The king rode out" in got and "to the river." in got and "And he returned." in got
    for gone in ("Previous", "Index", "chariots", "steel", "5.", "{p. 20}", "paragraph", "Next:"):
        assert gone not in got


def test_sacred_html_skips_front_matter_and_named_pages(tmp_path, monkeypatch):
    d = tmp_path / "book"
    d.mkdir()
    (d / "b00.htm").write_text(PAGE.replace("Chapter 1", "Preface").replace("king", "editor"))
    (d / "b01.htm").write_text(PAGE)
    (d / "b02.htm").write_text(PAGE.replace("king", "queen"))
    (d / "index.htm").write_text(PAGE.replace("king", "contents"))
    monkeypatch.setattr(aa, "LAB_SOURCES", tmp_path)
    got = aa.sacred_html({"dir": "book", "skip_pages": r"^b02\.htm$"})
    assert "king" in got and "editor" not in got and "queen" not in got and "contents" not in got
    assert aa.sacred_html({"dir": "absent"}) is None


def test_wave2_config_keeps_bom134_method_and_groups_every_text():
    cfg = config.load()
    m = w2.merged(cfg)
    base, s = cfg["lab"]["ancient_anachronisms"], m["lab"]["ancient_anachronisms"]
    for k in ("seed", "passage_words", "passages_per_text", "list_model", "code_model"):
        assert s[k] == base[k]
    assert set(s["texts"]) == set(w2.wave2(cfg)["texts"])
    assert {t["group"] for t in s["texts"].values()} == {"genuine", "pseudepigraphon"}
    assert base["texts"]["book_of_mormon"]["kind"] == "bom"  # wave 1 untouched


def test_here_restores_the_wave1_folders():
    before = (aa.CARD, aa.OUT, aa.LOGS)
    with pytest.raises(RuntimeError), w2.here():
        assert aa.CARD == w2.CARD
        raise RuntimeError
    assert (aa.CARD, aa.OUT, aa.LOGS) == before


def _cfg():
    kinds = {"clock": {"sentence": "A clock struck.", "match": ["clock"]}}
    return {"lab": {
        "ancient_anachronisms": {"seed": 1, "passage_words": 5, "passages_per_text": 3,
                                 "planted": {"kinds": kinds},
                                 "texts": {"g": {"group": "genuine", "setting": "S"}}},
        "ancient_anachronisms_wave2": {"planted": {"per_kind": 2, "seed_salt": "x",
                                                   "bar": 0.9}},
    }}  # fmt: skip


def _jsonl(path, rows):
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))


def test_planted_check_counts_own_text_plants_and_gates(tmp_path, monkeypatch):
    cfg = _cfg()
    samples = {"g": [(0, "One two. Three four five."), (1, "Six seven. Eight nine ten.")]}
    jobs = w2.planted_jobs(cfg, samples)
    assert len(jobs) == 2 and all("A clock struck." in j["passage"] for j in jobs)
    monkeypatch.setattr(aa, "CARD", tmp_path)
    monkeypatch.setattr(aa, "LOGS", tmp_path / "logs")
    _jsonl(tmp_path / "jobs_check_list.jsonl", jobs)
    a, b = (j["id"] for j in jobs)
    _jsonl(tmp_path / "answers_check_list.jsonl", [
        {"id": a, "reply": '{"own_text": "yes", "items": ["clock"]}'},
        {"id": b, "reply": '{"own_text": "no", "items": []}'}])  # fmt: skip
    _jsonl(tmp_path / "jobs_check_code.jsonl", [{"id": a, "text": "g", "items": ["clock"]}])
    found = '{"codes": [{"n": 1, "code": "NOT_ATTESTED_THERE_THEN", "kind": "IN_THE_STORY"}]}'
    _jsonl(tmp_path / "answers_check_code.jsonl", [{"id": a, "reply": found}])
    res = w2.run_check(cfg)
    assert res["plants"] == 1 and res["not_own_text"] == 1 and res["found"] == 1
    assert res["passed"]
    missed = found.replace("NOT_ATTESTED_THERE_THEN", "ATTESTED").replace("IN_THE_STORY", "")
    _jsonl(tmp_path / "answers_check_code.jsonl", [{"id": a, "reply": missed}])
    res = w2.run_check(cfg)
    assert not res["passed"] and res["missed"] == [a]
