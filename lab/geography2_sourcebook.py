"""BOM-116, Source Book addendum: the published models graded on their own placements.

Sorenson's *The Geography of Book of Mormon Events: A Source Book* (FARMS 1990/1992; held
privately) summarises 62 models, each with key placements. Each entry is read by a model
(**simulated judging by an AI model**: sonnet first, a blind second reading by opus) for the
modern place it names for each of a fixed list of the book's places; each name is located in
GeoNames (no model). At each model's points the book's own coded statements (the second design's
table, features and ``holds`` rule) are scored, against random placements of the same places in
the model's own disc (placebo 1, the extractor check's comparison) and against the model's layout
moved whole to random land centres (placebo 2). Clark's ten points are graded their way
(``lab.geography2.grade_setting``) at the same placements.

Card: ``data/private/lab/owner/2026-12-05-geography-sourcebook-models/card.md``; settings
``lab.geography2.sourcebook``. Results hold names, GeoNames ids, coordinates and numbers, never
Source Book text; the judge jobs quote the entries and stay in the card's private folder.

Usage::

    python -m lab.geography2_sourcebook jobs        # split the entries, write judge jobs (seconds)
    python -m lab.geography2_sourcebook run         # read, locate, score every entry (2-5 min)
    python -m lab.geography2_sourcebook set-aside ANSWERS.jsonl  # move unreadable replies aside
"""

from __future__ import annotations

import argparse
import io
import json
import re
import unicodedata
import zipfile
from pathlib import Path

import numpy as np

from lab import geography as g1
from lab import geography2 as g2
from lab import geography2_earth as ge
from lab.paths import NOTES, out
from metadata import config

OUT = g2.OUT
CARD = NOTES / "owner" / "2026-12-05-geography-sourcebook-models"
JOBS = {"first": CARD / "jobs_first.jsonl", "second": CARD / "jobs_second.jsonl"}
ANSWERS = {"first": CARD / "answers_first.jsonl", "second": CARD / "answers_second.jsonl"}
GEONAMES = g1.GEONAMES
TYPES = ("town", "river", "lake", "sea", "isthmus", "hill", "region")
GENERIC = re.compile(
    r"\b(?:the|of|de|del|la|el|los|las|river|rio|lake|lago|laguna|isthmus|istmo|gulf|golfo|bay|"
    r"bahia|sea|mar|hill|cerro|mount|mountain|volcan|ocean|oceano|city|ciudad|ruins?|site|"
    r"valley|valle|state|estado|department|departamento)\b"
)


def settings(cfg: dict) -> dict:
    return cfg["lab"]["geography2"]["sourcebook"]


# --------------------------------------------------------------------------- entries


def entries(text: str, s: dict) -> list[dict]:
    """Part 2's model entries: from the title line above each "Originator" line to the next."""
    m0 = re.search(s["start"], text)
    m1 = re.search(s["end"], text[m0.start() :]) if m0 else None
    if not m0 or not m1:
        return []
    lines = text[m0.start() : m0.start() + m1.start()].splitlines()
    starts = []
    for i, ln in enumerate(lines):
        if re.match(r"\s*Origina\s?tors?\s*:", ln):
            j = i - 1
            while j > 0 and not lines[j].strip():
                j -= 1
            starts.append(j)
    got = []
    for k, st in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(lines)
        title = re.sub(r"\s+", " ", lines[st]).strip()
        name = re.split(r"\s*\(", title)[0].strip().strip('"').strip("'")
        got.append({"id": entry_id(name, got), "title": title, "text": "\n".join(lines[st:end])})
    return got


def entry_id(name: str, before: list[dict]) -> str:
    base = re.sub(r"[^a-z0-9]+", "_", fold(name)).strip("_")
    ids = {e["id"] for e in before}
    n, eid = 2, base
    while eid in ids:
        eid, n = f"{base}_{n}", n + 1
    return eid


def prompt(entry: dict, places: list[str]) -> str:
    plist = "\n".join(f"- {p}" for p in places)
    return (
        "Below is one entry from a 1992 reference book that summarises a published or circulated "
        "proposal for where the events of the Book of Mormon took place. The text was scanned and "
        "has OCR errors; read through them. Report only what this entry itself says.\n\n"
        "For each Book of Mormon place in the list, give the modern place the entry names for it: "
        "a name a gazetteer would hold (a town, an archaeological site, a river, a lake, a hill or "
        "mountain, an isthmus, a bay or sea, a state or department, a named valley). Correct OCR "
        "errors and use the usual modern spelling. If the entry says 'near X', 'the valley of X', "
        "'the basin of the X River' or similar, give X with X's own type. For a city, prefer the "
        "town or archaeological site named; for a land with no city, the most specific named area. "
        "If the entry offers alternatives or numbered variants, give the first one it names. "
        "Give null when the entry names nothing for the place, or only an area too large to stand "
        "as a point (a country, a continent, 'Mesoamerica', 'South America', 'North America').\n\n"
        f"Places:\n{plist}\n\n"
        "Also give the entry's area focus in a few words, and whether the entry says the book's "
        "'north' is a different compass direction (degrees, clockwise positive: 45 means the "
        "book's north is true northeast; -45 true northwest; null if it says nothing).\n\n"
        "Reply with JSON only, in this form:\n"
        '{"area_focus": "...", "north_turned_degrees": null, "places": {"narrow neck": '
        '{"name": "Isthmus of Panama", "country": "PA", "state": null, "type": "isthmus"}, '
        '"Zarahemla": {"name": "Santa Rosa", "country": "MX", "state": "Chiapas", "type": "town"}, '
        '"Moron": null, ...}}\n'
        "country is the ISO 3166 two-letter code; state is the first-level division (state, "
        "department, province) the place lies in, when the entry says or it is plain from the "
        "entry, else null; type is one of "
        + ", ".join(TYPES)
        + ". Include every listed place as a key.\n\n"
        f"ENTRY:\n{entry['text']}"
    )


def parse(reply: str, places: list[str]) -> dict | None:
    """The reply's JSON object, cleaned; None when it cannot be read or misses the places."""
    t = reply.strip()
    i, j = t.find("{"), t.rfind("}")
    if i < 0 or j < i:
        return None
    try:
        d = json.loads(t[i : j + 1])
    except json.JSONDecodeError:
        return None
    if not isinstance(d, dict) or not isinstance(d.get("places"), dict):
        return None
    got = {}
    for p in places:
        v = d["places"].get(p)
        if isinstance(v, dict) and isinstance(v.get("name"), str) and v["name"].strip():
            got[p] = {
                "name": v["name"].strip(),
                "country": str(v.get("country") or "").upper()[:2],
                "state": v["state"].strip() if isinstance(v.get("state"), str) else None,
                "type": v.get("type") if v.get("type") in TYPES else None,
            }
        else:
            got[p] = None
    turn = d.get("north_turned_degrees")
    turn = float(turn) if isinstance(turn, (int, float)) else None
    focus = d.get("area_focus") if isinstance(d.get("area_focus"), str) else ""
    return {"area_focus": focus[:60], "north_turned_degrees": turn, "places": got}


def cmd_jobs(cfg: dict) -> dict:
    s = settings(cfg)
    ents = entries(Path(s["text"]).read_text(), s)
    for k in JOBS:
        rows = [{"id": e["id"], "prompt": prompt(e, s["places"])} for e in ents]
        out(JOBS[k]).write_text("".join(json.dumps(r) + "\n" for r in rows))
    return {
        "label": "Source Book model entries split for simulated reading (sonnet, then opus blind)",
        "entries": len(ents),
        "ids": [e["id"] for e in ents],
        "words": {e["id"]: len(e["text"].split()) for e in ents},
        "models": {"first": s["first_model"], "second": s["second_model"]},
    }


def set_aside(answers: Path, places: list[str]) -> dict:
    """Move unreadable replies to ``<stem>_unreadable.jsonl`` so the next pass asks again."""
    if not answers.exists():
        return {"kept": 0, "set_aside": 0}
    keep, bad = [], []
    for line in answers.read_text().splitlines():
        if line.strip():
            (keep if parse(json.loads(line)["reply"], places) else bad).append(line)
    if bad:
        with out(answers.with_name(answers.stem + "_unreadable.jsonl")).open("a") as fh:
            fh.write("".join(x + "\n" for x in bad))
        tmp = answers.with_suffix(".tmp")
        out(tmp).write_text("".join(x + "\n" for x in keep))
        tmp.replace(answers)
    return {"kept": len(keep), "set_aside": len(bad)}


# --------------------------------------------------------------------------- locating


def fold(x: str) -> str:
    x = unicodedata.normalize("NFKD", x)
    x = "".join(c for c in x if not unicodedata.combining(c)).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", x)).strip()


def key(x: str) -> str:
    """A name folded and stripped of generic words (river, rio, isthmus of, ...)."""
    k = re.sub(r"\s+", " ", GENERIC.sub(" ", fold(x))).strip()
    return k or fold(x)


def class_ok(fclass: str, fcode: str, kind: str | None, s: dict) -> bool:
    if kind is None:
        return False
    code = f"{fclass}.{fcode}"
    return any(code.startswith(p) for p in s["feature_classes"][kind])


def gazetteer(names: set[str]) -> dict[str, dict[str, list[dict]]]:
    """GeoNames rows by full folded name (``full``) and by stripped key (``key``) for every
    query name; a row matches on its name, ASCII name or any alternate name."""
    fulls, keys = {fold(n) for n in names}, {key(n) for n in names}
    got: dict[str, dict[str, list[dict]]] = {"full": {}, "key": {}}
    member = "allCountries.txt"  # read, not written
    with zipfile.ZipFile(GEONAMES) as z, z.open(member) as fh:
        for line in io.TextIOWrapper(fh, encoding="utf-8"):
            f = line.split("\t")
            alts = {f[1], f[2], *f[3].split(",")} if f[3] else {f[1], f[2]}
            fo = {fold(n) for n in alts if n}
            hf, hk = fo & fulls, {key(n) for n in fo} & keys
            if not hf and not hk:
                continue
            row = {"geonameid": int(f[0]), "name": f[1], "lat": float(f[4]),
                   "lon": float(f[5]), "fclass": f[6], "fcode": f[7], "cc": f[8],
                   "admin1": f[10], "population": int(f[14] or 0)}  # fmt: skip
            for q in hf:
                got["full"].setdefault(q, []).append(row)
            for q in hk:
                got["key"].setdefault(q, []).append(row)
    return got


def admin1_of(state: str | None, country: str, gaz: dict) -> str | None:
    """The GeoNames admin1 code of a stated state, from its own ADM1 row."""
    if not state:
        return None
    for tier in ("full", "key"):
        k = fold(state) if tier == "full" else key(state)
        rows = [
            r
            for r in gaz[tier].get(k, [])
            if r["fcode"] == "ADM1" and (not country or r["cc"] == country)
        ]
        if rows:
            return rows[0]["admin1"]
    return None


def locate(q: dict, gaz: dict, s: dict) -> dict | None:
    """The card's rule (as amended before scoring): full-name matches first, else stripped-key
    matches of the stated type only; same country; inside the stated state when any candidate
    is; the stated type's classes (full names: else any class); larger population; lower id."""
    full = gaz["full"].get(fold(q["name"]), [])
    rows, strict = (full, False) if full else (gaz["key"].get(key(q["name"]), []), True)
    cand = [r for r in rows if not q["country"] or r["cc"] == q["country"]]
    a1 = admin1_of(q.get("state"), q["country"], gaz)
    in_state = [r for r in cand if a1 and r["admin1"] == a1]
    cand = in_state or cand
    typed = [r for r in cand if class_ok(r["fclass"], r["fcode"], q["type"], s)]
    pool = typed if (typed or strict) else cand
    if not pool:
        return None
    r = sorted(pool, key=lambda r: (-r["population"], r["geonameid"]))[0]
    return {k: r[k] for k in ("geonameid", "name", "lat", "lon", "fclass", "fcode", "cc")} | {
        "by_type": bool(typed)
    }


def ne_river(name: str, earth: ge.Earth) -> str | None:
    k = key(name)
    return next((r["name"] for r in earth.rivers if r.get("name") and key(r["name"]) == k), None)


# --------------------------------------------------------------------------- scoring


def disc(points: list[tuple[float, float]], s2: dict) -> dict:
    pts = np.array(points)
    lat, lon = float(np.median(pts[:, 0])), float(np.median(pts[:, 1]))
    d, _ = ge.dist_bearing(lat, lon, pts[:, 0], pts[:, 1])
    need = float(np.quantile(d, s2["part_a"]["true_cover"])) * 2
    sizes = s2["part_a"]["sizes_km"]
    return {
        "lat": round(lat, 4),
        "lon": round(lon, 4),
        "diameter": next((x for x in sizes if x >= need), sizes[-1]),
    }


def book_features(table: list[dict], s2: dict) -> list[dict]:
    """The extractor check's feature set: strong direction, days, higher, sea, water; weak near."""
    feats = [
        f
        for f in g2.features(table, s2)
        if f["kind"] in ("direction", "days", "higher", "sea", "water")
    ]
    return feats + [f for f in g2.features(table, s2, "weak") if f["kind"] == "near"]


def share(feats: list[dict], pos: dict, earth: ge.Earth, s2: dict) -> tuple[int, float | None]:
    ok = [h for f in feats if (h := g2.holds(f, pos, earth, s2)) is not None]
    return len(ok), (sum(ok) / len(ok) if ok else None)


def scattered(names, region, n, rng) -> list[dict]:
    got = []
    for _ in range(n):
        rho = region["diameter"] / 2 * np.sqrt(rng.random(len(names)))
        lat, lon = ge.destination(region["lat"], region["lon"], rng.random(len(names)) * 360, rho)
        got.append({p: (float(a), float(b)) for p, a, b in zip(names, lat, lon, strict=True)})
    return got


def moved(pos: dict, region: dict, centres: list[tuple[float, float]]) -> list[dict]:
    names = sorted(pos)
    lat = np.array([pos[p][0] for p in names])
    lon = np.array([pos[p][1] for p in names])
    d, b = ge.dist_bearing(region["lat"], region["lon"], lat, lon)
    got = []
    for clat, clon in centres:
        la, lo = ge.destination(clat, clon, b, d)
        got.append({p: (float(x), float(y)) for p, x, y in zip(names, la, lo, strict=True)})
    return got


def score_a(feats, pos, region, earth, s2, s, rng, centres) -> dict:
    n, sh = share(feats, pos, earth, s2)
    if n < s["min_statements"]:
        return {"statements_scored": n, "stopped": f"fewer than {s['min_statements']} statements"}
    names = sorted(pos)
    p1 = [
        share(feats, r, earth, s2)[1] or 0.0
        for r in scattered(names, region, s["random_placements"], rng)
    ]
    p2 = [share(feats, r, earth, s2)[1] or 0.0 for r in moved(pos, region, centres)]
    pct1, pct2 = g1.percentile(sh, p1), g1.percentile(sh, p2)
    rows = [
        {k: f[k] for k in ("kind", "a", "b", "dir", "side") if f.get(k)} | {"holds": h}
        for f in feats
        if (h := g2.holds(f, pos, earth, s2)) is not None
    ]
    return {
        "statements_scored": n,
        "statements": rows,
        "share": round(sh, 4),
        "scattered_median": round(float(np.median(p1)), 4),
        "scattered_p99": round(float(np.percentile(p1, 99)), 4),
        "scattered_percentile": pct1,
        "moved_median": round(float(np.median(p2)), 4),
        "moved_percentile": pct2,
        "better_than_chance": pct1 is not None and pct1 >= s["percentile_bar"],
    }  # fmt: skip


def score_b(setting: dict, rotation: int, region, earth, s2, s, rng) -> dict:
    """Clark's ten points their way, and the share of gradable features against placebo 1."""
    grades = g2.grade_setting(setting, rotation, earth, s2)
    rows = [f["grade"] for g in grades.values() for f in g["features"]]
    gradable = [r for r in rows if r in ("pass", "fail")]
    res = {
        "points": {p: g["verdict"] for p, g in grades.items()},
        "features_gradable": len(gradable),
        "features_passing": sum(r == "pass" for r in gradable),
    }
    if not gradable:
        return res
    feats = g2.clark_features(s2)
    pos = {p: (v["lat"], v["lon"]) for p, v in setting.items() if "lat" in v}
    rivers = {p: v["river"] for p, v in setting.items() if "river" in v}
    water = {f["a"] for f in feats if f["kind"] == "water"}
    tw, theta = s2["their_way"], 45 * rotation

    def frac(ps: dict) -> float:
        g = [g2.grade_feature(f, ps, rivers, theta, earth, s2, tw, water) for f in feats]
        g = [x for x in g if x in ("pass", "fail")]
        return sum(x == "pass" for x in g) / len(g) if g else 0.0

    sh = res["features_passing"] / len(gradable)
    p1 = (
        [frac(r) for r in scattered(sorted(pos), region, s["random_placements"], rng)]
        if pos
        else []
    )
    res |= {
        "share": round(sh, 4),
        "scattered_median": round(float(np.median(p1)), 4) if p1 else None,
        "scattered_percentile": g1.percentile(sh, p1) if p1 else None,
    }
    return res


def known_answer(cfg: dict, earth: ge.Earth) -> dict:
    """The extractor check rerun on the Bible with this module's scoring; must match check.json."""
    s2 = g2.settings(cfg)
    first, _ = g2.tables_from_answers(cfg, "check")
    tab = first["kjv_narrative"]["table"]
    coords = g2.openbible_coords()
    region = g2.true_region("kjv_narrative", tab, s2, coords)
    ref = g2.extractor_check(tab, coords, region, earth, s2, s2["seed"])
    feats = book_features(tab, s2)
    placed = {p for f in feats for p in (f.get("a"), f.get("b")) if p} & set(coords)
    n, sh = share(feats, {p: coords[p] for p in placed}, earth, s2)
    want = json.loads((OUT / "check.json").read_text())["extractor"]["kjv_narrative"]
    return {
        "statements_scored": n,
        "share": round(sh, 4),
        "extractor_percentile": ref["percentile"],
        "check_json_share": want["true_share"],
        "passed": round(sh, 4) == want["true_share"] and (ref["percentile"] or 0) >= 99,
    }


def readings(cfg: dict) -> tuple[list[dict], dict, dict]:
    s = settings(cfg)
    ents = entries(Path(s["text"]).read_text(), s)
    got = {}
    for k in ANSWERS:
        ans = g2.load_answers(ANSWERS[k])
        got[k] = {
            e["id"]: parse(ans[e["id"]], s["places"]) if e["id"] in ans else None for e in ents
        }
    return ents, got["first"], got["second"]


def kappa_bin(a: list[bool], b: list[bool]) -> float | None:
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return round((po - pe) / (1 - pe), 4) if pe < 1 else 1.0


def cmd_run(cfg: dict) -> dict:
    s, s2 = settings(cfg), g2.settings(cfg)
    ents, first, second = readings(cfg)
    open_ = [e["id"] for e in ents if first[e["id"]] is None or second[e["id"]] is None]
    if open_:
        return {"stopped": f"not attempted: entries not yet read twice {open_}"}
    earth = ge.Earth(cfg)
    ka = known_answer(cfg, earth)
    if not ka["passed"]:
        return {"known_answer": ka, "stopped": "the known-answer check did not reproduce"}
    names = {
        n
        for rd in (first, second)
        for r in rd.values()
        for v in r["places"].values()
        if v
        for n in (v["name"], v.get("state"))
        if n
    }
    gaz = gazetteer(names)

    def located(r: dict) -> dict:
        return {p: (locate(v, gaz, s) if v else None) for p, v in r["places"].items()}

    loc1 = {e["id"]: located(first[e["id"]]) for e in ents}
    loc2 = {e["id"]: located(second[e["id"]]) for e in ents}
    # agreement
    a1, a2, near, both = [], [], 0, 0
    for e in ents:
        for p in s["places"]:
            x, y = loc1[e["id"]][p], loc2[e["id"]][p]
            a1.append(x is not None)
            a2.append(y is not None)
            if x and y:
                both += 1
                near += ge.dist_bearing(x["lat"], x["lon"], y["lat"], y["lon"])[0] <= s["agree_km"]
    agreement = {
        "items": len(a1),
        "located_first": sum(a1),
        "located_second": sum(a2),
        "located_kappa": kappa_bin(a1, a2),
        "both_located": both,
        "within_agree_km": int(near),
        "share_within": round(near / both, 4) if both else None,
    }
    # the book's tables
    book_first, _ = g2.tables_from_answers(cfg, "book")
    btab = book_first["book_of_mormon"]
    quoted = {w["id"] for w in g2.load_windows()["book_of_mormon"]["windows"] if w["quoted"]}
    tables = {
        "all": btab["table"],
        "without_quoted": g2.build_table(
            [r for r in btab["relations"] if r["window"] not in quoted], set(s2["generic_places"])
        ),
    }
    feats = {k: book_features(t, s2) for k, t in tables.items()}
    rng = np.random.default_rng(s2["seed"])
    models = {}
    for e in ents:
        eid = e["id"]
        res = {
            "title_short": eid,
            "area_focus": first[eid]["area_focus"],
            "north_turned_degrees": first[eid]["north_turned_degrees"],
        }
        for which in ("first", "agreed"):
            place = {}
            for p in s["places"]:
                x, y = loc1[eid][p], loc2[eid][p]
                if x and (
                    which == "first"
                    or (
                        y
                        and ge.dist_bearing(x["lat"], x["lon"], y["lat"], y["lon"])[0]
                        <= s["agree_km"]
                    )
                ):
                    place[p] = x
            res[which] = score_model(eid, place, first[eid], res, feats, earth, s, s2, rng)
        models[eid] = res
    return {
        "label": "Published models from Sorenson's Source Book (1992) graded on their own "
        "placements; placements read by simulated judging by an AI model (sonnet; blind second "
        "reading by opus), located in GeoNames",
        "known_answer": ka,
        "agreement": agreement,
        "entries": len(ents),
        "book_features": {k: len(v) for k, v in feats.items()},
        "yardstick_share": s["yardstick_share"],
        "models": models,
    }


def score_model(eid, place, reading, res, feats, earth, s, s2, rng) -> dict:
    """Score A (both tables, each rotation) and Score B for one entry's located places."""
    pts = {p: (v["lat"], v["lon"]) for p, v in place.items()}
    row: dict = {
        "located": {
            p: {k: v[k] for k in ("geonameid", "name", "lat", "lon", "fcode", "cc")}
            for p, v in place.items()
        },
        "not_located": sorted(p for p, v in reading["places"].items() if v and p not in place),
    }
    if len(pts) < 2:
        return row | {"stopped": "fewer than two places located"}
    region = disc(list(pts.values()), s2)
    row["disc"] = region
    pos = {}
    for p, xy in pts.items():
        pos[g2.norm(p)] = xy
        for al in s["aliases"].get(p, []):
            pos[al] = xy
    rots = [0]
    if reading["north_turned_degrees"]:
        r = round(reading["north_turned_degrees"] / 45)
        rots += [r] if r else []
    if eid.startswith(re.sub(r"[^a-z0-9]+", "_", fold(s["sorenson_entry"]))):
        rots += s["sorenson_extra_rotations"]
    rots = list(dict.fromkeys(rots))
    centres_all = g2.land_centres(earth, region["diameter"], s2)
    idx = rng.choice(len(centres_all), min(s["moved_centres"], len(centres_all)), replace=False)
    centres = [centres_all[i] for i in idx]
    setting = {p: {"lat": v[0], "lon": v[1]} for p, v in pts.items()}
    if "Sidon" in place and place["Sidon"]["fcode"].startswith("STM"):
        nr = ne_river(place["Sidon"]["name"], earth)
        if nr:
            setting["Sidon"] = {"river": nr}
    row["sidon_natural_earth"] = setting.get("Sidon", {}).get("river")
    row["rotations"] = {}
    for rot in rots:
        a = {
            k: score_a(g2.rotate(f, rot), pos, region, earth, s2, s, rng, centres)
            for k, f in feats.items()
        }
        row["rotations"][str(rot)] = {
            "book": a,
            "clark": score_b(setting, rot, region, earth, s2, s, rng),
        }
    return row


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["jobs", "run", "set-aside"])
    ap.add_argument("answers", nargs="?", type=Path)
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "set-aside":
        print(json.dumps(set_aside(a.answers, settings(cfg)["places"])))
        return 0
    fn, path = {
        "jobs": (cmd_jobs, OUT / "sourcebook_jobs.json"),
        "run": (cmd_run, OUT / "result_sourcebook.json"),
    }[a.cmd]
    res = fn(cfg)
    g2.write(path, res)
    print(json.dumps({k: v for k, v in res.items() if k != "models"}, indent=1, default=str)[:4000])
    return 1 if "stopped" in res else 0


if __name__ == "__main__":
    raise SystemExit(main())
