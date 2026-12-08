"""BOM-108 addendum: the Trismegistos Late Period list is selected and read as the card says."""

import json

from lab.names_late import (
    DATE,
    PERIOD,
    PERSON_NAME,
    REGION,
    finished_parts,
    in_window,
    lev,
    name_forms,
    near_share,
    select,
    separates,
    tm_sounds,
)

W = {"drop_periods": ["Ptolemaic", "Roman"], "regions": ["Egypt", "Aethiopia"]}


def person(name, date, region="Egypt, Thebes", period=None):
    p = {
        PERSON_NAME: [{"value": name, "lang": "la"}],
        DATE: [{"value": date}],
        REGION: [{"value": region}],
    }
    if period:
        p[PERIOD] = [{"value": period}]
    return p


def test_tm_sounds_reads_digraphs_inside_hyphen_parts_only():
    assert tm_sounds("Anch-her-sa-iset") == "anzhersaiset"
    assert tm_sounds("Djed-chi") == "jedzi"
    assert tm_sounds("Tjai-her") == "caiher"
    assert tm_sounds("P-ha-s") == "phas"  # p and h in different parts: not ph
    assert tm_sounds("Psammetichos") == "psametizos"
    assert tm_sounds("Maäkhonsou") == "maazonsu"  # the diaeresis: two vowels said


def test_name_forms_split_alias_and_drop_damaged_parts():
    assert name_forms("Amasis alias Nefer-ib-ra-nechet") == ["Amasis", "Nefer-ib-ra-nechet"]
    assert name_forms("... alias Amasis") == ["Amasis"]
    assert name_forms("Psentaes (?)") == []
    assert name_forms("Anch-moet-nefer(et)") == ["Anch-moet-neferet"]
    assert name_forms("...") == []


def test_an_alternative_name_in_parentheses_is_its_own_name():
    assert name_forms("Pai-anch (Piye)") == ["Pai-anch", "Piye"]
    assert name_forms("Petesemtheus (Potasimto) alias Horos") == [
        "Petesemtheus",
        "Potasimto",
        "Horos",
    ]
    assert name_forms("Pesemetjek-men-(er-)neheh") == ["Pesemetjek-men-er-neheh"]


def test_window_wants_every_century_bc_and_inside():
    assert in_window(["BC07 BC06"], 4, 7)
    assert in_window(["BC08 BC07"], 4, 11)
    assert not in_window(["BC08 BC07"], 4, 7)
    assert not in_window(["BC04 BC03"], 4, 7)
    assert not in_window(["BC01 AD01"], 1, 11)
    assert not in_window([], 4, 7)


def test_select_keeps_ids_and_drops_period_region_and_date():
    recs = [
        (1, person("Horos", "BC06")),
        (2, person("Horos", "BC05")),
        (3, person("Teos", "BC04", period="Ptolemaic")),
        (4, person("Inaros", "BC05", region="Attica")),
        (5, person("Peteesis", "BC03")),
        (6, person("Pa-aa", "BC07", region="Aethiopia")),
    ]
    assert select(recs, [4, 7], W) == {"Horos": [1, 2], "Pa-aa": [6]}


def test_finished_parts_skip_the_part_being_written(tmp_path):
    (tmp_path / "part_0000.jsonl").write_text(
        "\n".join(json.dumps({"id": i, "reply": None}) for i in range(1, 1001)) + "\n"
    )
    (tmp_path / "part_0001.jsonl").write_text(json.dumps({"id": 1001, "reply": None}) + "\n")
    assert [p.name for p in finished_parts(tmp_path)] == ["part_0000.jsonl"]


def test_near_share_and_the_bar():
    r = near_share(["horos", "horus", "zzzzz", "teos"], {"horos", "teos"}, 50, 1)
    assert r["near"][0] == 0.75 and r["exact"] == 0.5
    assert lev("korihor", "herihor") == 2
    assert separates([0.5, 0.4, 0.6], {"a": [0.2, 0.1, 0.3], "b": [0.3, 0.2, 0.35]})
    assert not separates([0.5, 0.4, 0.6], {"a": [0.4, 0.3, 0.45]})
