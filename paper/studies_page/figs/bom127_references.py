"""BOM-127 What's left: the dictated references in other scribes' hands, beside Cowdery's.

The same bars as ``bom127_soundalike`` (sound-alike share of one-word corrections, split into
"there"/"their" and other pairs), for the Bible revision's manuscripts by scribe: the Old
Testament drafts from data/lab/reruns/manuscript_errors/result.json and the New Testament
revisions from data/lab/reruns/manuscript_errors/more.json (python -m lab.mserrors_more run).
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

RESULT = Path("data/lab/reruns/manuscript_errors/result.json")
MORE = Path("data/lab/reruns/manuscript_errors/more.json")


def _base():
    path = Path(__file__).parent / "bom127_soundalike.py"
    spec = importlib.util.spec_from_file_location("figs_bom127_soundalike", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _row(label: str, sub: str, mode: str, d: dict) -> tuple:
    tt = d["sound_alike_there_their"]
    k = d["sound_alike"]["k"]
    return (label, sub, mode, tt, k - tt, d["one_word_substitutions"])


def figure() -> str:
    res, more = json.loads(RESULT.read_text()), json.loads(MORE.read_text())
    g, nt = res["groups"], more["new_testament"]
    cow_o = g["original"]["by_hand"]["Oliver Cowdery"]
    cow_p = g["printers"]["by_hand"]["Oliver Cowdery"]
    hand = nt["per_hand"]
    rig = hand["nt2_dictated: Sidney Rigdon"]
    rows = [
        "The Book of Mormon, Oliver Cowdery",
        _row("Original manuscript", "", "dictated", cow_o),
        _row("Printer's manuscript", "", "copied", cow_p),
        "Old Testament revision (chosen before)",
        _row("First draft", "", "dictated", g["ot1_dictated"]),
        _row("Second draft, copy", "John Whitmer", "copied", g["ot2_copy"]),
        "Old Testament revision (found after)",
        _row("Second draft, later pages", "Rigdon and others", "dictated", g["ot2_other_hands"]),
        "New Testament revision (chosen before)",
        _row("First draft", "Sidney Rigdon", "dictated", nt["groups"]["nt1_dictated"]),
        _row(
            "Second draft, later pages",
            "Sidney Rigdon",
            "dictated",
            {**rig, "one_word_substitutions": rig["one_word_substitutions"]},
        ),
        _row("Second draft, later pages", "all scribes", "dictated", nt["groups"]["nt2_dictated"]),
        _row("Second draft, copy", "John Whitmer", "copied", nt["groups"]["nt2_copy"]),
    ]
    v = nt["dictated_pool_against_copy"]
    return (
        '<figure class="fig"><h4>Dictated in other hands</h4>'
        '<p class="sub">Of the corrections that swap one word for another, the share where the '
        "two words sound alike, by manuscript and scribe.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>"there" and "their"</span>'
        '<span><i style="background:var(--s1)"></i>every other sound-alike pair</span></div>'
        + _base()._svg(rows)
        + "<figcaption>The New Testament drafts were chosen from the Joseph Smith Papers' own "
        "notes before any correction was counted. Their dictated pages pooled have "
        f"{v['dictated']['k']} sound-alikes in {v['dictated']['n']:,}; the copied pages "
        f"{v['copy']['k']} in {v['copy']['n']:,}. Sorted by the same written rule from the "
        "Joseph Smith Papers transcripts. Hover a bar for its counts.</figcaption></figure>"
    )
