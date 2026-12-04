"""YAML reads bare no, on, yes and off as booleans, so a word list holding them silently drops the
word (found 2026-12-04: "on" in lab.lectures_theirway.phipps_words, "no" in lab.chiasmus.stopwords,
"no" and "on" in lab.luke12_commentaries.stop_words). Quote such words."""

import yaml


def _lists(d, path=""):
    if isinstance(d, dict):
        for k, v in d.items():
            yield from _lists(v, f"{path}.{k}")
    elif isinstance(d, list):
        yield path, d
        for x in d:
            yield from _lists(x, path + "[]")


def test_no_booleans_inside_word_lists():
    cfg = yaml.safe_load(open("config/preregistered.yaml", encoding="utf-8"))
    bad = [
        p
        for p, xs in _lists(cfg)
        if any(isinstance(x, str) for x in xs) and any(isinstance(x, bool) for x in xs)
    ]
    assert not bad, f"quote bare no/on/yes/off in: {bad}"
