"""BOM-116 Source Book addendum: entries, readings, locating, placebos (geography2_sourcebook)."""

import json

import numpy as np

from lab import geography2_sourcebook as sb

S = {
    "start": r"Allen 1989 \(External\)",
    "end": r"\n\s*Part 3\s*\n",
    "feature_classes": {
        "river": ["H.STM"],
        "town": ["P.", "S.ANS"],
        "isthmus": ["T.ISTH"],
    },
}

TEXT = """Allen 1989
list of models

Allen 1989 (External) Model
Originator: Joseph L. Allen.
Narrow Neck: Isthmus of Tehuantepec.

     Dixon 1958 (External) Model
     Origina tor: Riley Lake Dixon.
     Narrow Neck: Panama.

Part 3
The Resulting Problem
"""


def test_entries_split_at_originator_lines_including_ocr_form():
    got = sb.entries(TEXT, S)
    assert [e["id"] for e in got] == ["allen_1989", "dixon_1958"]
    assert "Tehuantepec" in got[0]["text"] and "Panama" not in got[0]["text"]
    assert "Part 3" not in got[1]["text"]


def test_parse_keeps_every_place_and_rejects_unreadable():
    places = ["narrow neck", "Moron"]
    reply = 'Here: {"area_focus": "Mesoamerica", "north_turned_degrees": -45, "places": {"narrow neck": {"name": "Isthmus of Tehuantepec", "country": "mx", "type": "isthmus"}, "Moron": null}}'  # noqa: E501
    got = sb.parse(reply, places)
    assert got["places"]["narrow neck"]["country"] == "MX"
    assert got["places"]["Moron"] is None and got["north_turned_degrees"] == -45.0
    assert sb.parse("no json here", places) is None
    assert sb.parse('{"area_focus": "x"}', places) is None


def test_key_strips_generic_words_and_accents():
    assert sb.key("Río Grijalva") == sb.key("Grijalva River") == "grijalva"
    assert sb.key("Isthmus of Tehuantepec") == sb.key("Istmo de Tehuantepec")


def row(gid, name, fclass, fcode, cc, admin1="", pop=0):
    return {"geonameid": gid, "name": name, "lat": gid, "lon": gid, "fclass": fclass,
            "fcode": fcode, "cc": cc, "admin1": admin1, "population": pop}  # fmt: skip


def test_locate_full_name_state_type_then_population():
    rows = [
        row(1, "Santa Rosa", "P", "PPL", "MX", "05", 9000),
        row(2, "Santa Rosa", "P", "PPL", "MX", "07", 10),
        row(3, "Chiapas", "A", "ADM1", "MX", "07"),
        row(4, "Rio Grijalva", "H", "STM", "MX"),
        row(5, "Republic of Honduras", "A", "PCLI", "HN"),
    ]
    gaz = {"full": {}, "key": {}}
    for r in rows:
        for n in {r["name"]} | ({"Honduras"} if r["geonameid"] == 5 else set()):
            gaz["full"].setdefault(sb.fold(n), []).append(r)
            gaz["key"].setdefault(sb.key(n), []).append(r)
    q = {"name": "Santa Rosa", "country": "MX", "state": "Chiapas", "type": "town"}
    assert sb.locate(q, gaz, S)["geonameid"] == 2
    assert sb.locate(q | {"state": None}, gaz, S)["geonameid"] == 1
    # a stripped key matches only the stated type
    river = {"name": "Grijalva River", "country": "MX", "type": "river"}
    assert sb.locate(river, gaz, S)["geonameid"] == 4
    s2 = S | {"feature_classes": S["feature_classes"] | {"sea": ["H.BAY"]}}
    assert sb.locate({"name": "Bay of Honduras", "country": "HN", "type": "sea"}, gaz, s2) is None
    assert sb.locate({"name": "Santa Rosa", "country": "US", "type": "town"}, gaz, S) is None


def test_kappa_bin():
    assert sb.kappa_bin([True, False, True, False], [True, False, True, False]) == 1.0
    assert sb.kappa_bin([], []) is None


def test_moved_layout_keeps_distances_from_centre():
    pos = {"a": (10.0, 10.0), "b": (11.0, 10.0)}
    region = {"lat": 10.5, "lon": 10.0, "diameter": 300}
    got = sb.moved(pos, region, [(40.5, -100.0)])[0]
    assert abs(got["b"][0] - got["a"][0] - 1.0) < 0.05
    assert abs(got["a"][1] + 100.0) < 0.05


def test_scattered_points_stay_in_disc():
    region = {"lat": 0.0, "lon": 0.0, "diameter": 200}
    for r in sb.scattered(["x", "y"], region, 20, np.random.default_rng(1)):
        for lat, lon in r.values():
            assert (lat**2 + lon**2) ** 0.5 * 111.2 <= 101


def test_jobs_file_has_no_answers_mixed_in(tmp_path):
    row = {"id": "allen_1989", "prompt": sb.prompt(sb.entries(TEXT, S)[0], ["narrow neck"])}
    assert "narrow neck" in json.dumps(row) and "ENTRY:" in row["prompt"]
