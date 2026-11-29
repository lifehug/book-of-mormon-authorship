"""Every file or folder in the lab's source folders has a register entry (lab.sources)."""

import json

import pytest

from lab import sources


def test_every_held_source_is_registered():
    if not sources.OPEN.is_dir() and not sources.PRIVATE.is_dir():
        pytest.skip("no lab source folders on this machine")
    missing = sources.unregistered()
    assert not missing, (
        "register these with `python -m lab.sources add PATH --name ...` "
        f"(see .claude/skills/lab-add-source): {missing}"
    )


def test_coverage_rule(tmp_path, monkeypatch):
    monkeypatch.setattr(sources, "OPEN", tmp_path / "open")
    monkeypatch.setattr(sources, "PRIVATE", tmp_path / "private")
    g = tmp_path / "open" / "grp"
    (g / "folder").mkdir(parents=True)
    (g / "folder" / "a.txt").write_text("x")
    (g / "loose.txt").write_text("x")
    (g / "SOURCES.md").write_text("notes")
    (g / "half.part").write_text("x")
    inside = {"x": {"path": str(g / "folder" / "a.txt")}}
    assert sources.unregistered(inside) == [sources._rel(str(g / "loose.txt"))]
    whole = {"x": {"path": str(g / "folder")}, "y": {"path": str(g / "loose.txt")}}
    assert sources.unregistered(whole) == []


def test_add_computes_size_and_checksum(tmp_path, monkeypatch):
    monkeypatch.setattr(sources, "BY_HAND", tmp_path / "by_hand.json")
    monkeypatch.setattr(sources, "RECORD", tmp_path / "record.json")
    monkeypatch.setattr(sources, "out", lambda p: p)
    f = tmp_path / "book.txt"
    f.write_text("hello")
    res = sources.add(str(f), "book", "grp", "BOM-1", "https://x", "public domain", "by hand")
    assert res["book"]["bytes"] == 5 and len(res["book"]["sha256"]) == 64
    assert "book" in json.loads((tmp_path / "by_hand.json").read_text())
    with pytest.raises(SystemExit):
        sources.add(str(f), "book", "grp", "BOM-1", "https://x", "public domain", "by hand")
