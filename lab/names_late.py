"""BOM-108 addendum (2026-12-08): Third Intermediate and Late Period Egyptian names.

The names come from the Trismegistos People records fetched by ``python -m lab.sources tm``
(CC BY-SA 4.0), one JSON line per id in ``names/trismegistos_people/part_<n>.jsonl``. Only
finished parts (1,000 lines) are read, so the run can go while the fetch is still writing; the
output carries an id-coverage stamp. Persons dated wholly inside a window of BC centuries, in
Egypt or Nubia, give the list; their TM standard forms are put into the 26-sound inventory of
``lab.names`` by ``tm_sounds`` and enter the same comparisons as the other lists: (A) every sound
list plus this one, (B) King James, classical and this list head to head, (C) near matches. The
card, written first, is ``data/private/lab/owner/2026-12-08-names-late-period/card.md``; settings
are ``lab.names.late_period``. The output holds names, TM person ids, counts and scores.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np

from lab import names as nm

TM = nm.N / "trismegistos_people"
PART = 1000
PERSON_NAME = "http://lawd.info/ontology/PersonalName"
PERIOD = "http://www.cidoc-crm.org/html/5.0.4/cidoc-crm.htmlE4_Period"
DATE = "http://purl.org/dc/terms/date"
REGION = "http://dbpedia.org/ontology/region"
CENTURY = re.compile(r"(BC|AD)\s*(\d\d)")
TM_RULES = (
    ("sch", "x"), ("sh", "x"), ("tj", "c"), ("dj", "j"), ("ch", "z"), ("kh", "z"), ("ph", "f"),
    ("th", "t"), ("oe", "u"), ("ou", "u"), ("y", "i"), ("c", "k"), ("q", "k"), ("x", "ks"),
    ("z", "s"),
)  # fmt: skip


def tm_sounds(raw: str) -> str:
    """TM's Latin-letter standard form in the 26 sounds; digraphs read within hyphen parts."""
    parts = [nm.norm(p) for p in re.split(r"[-\s]+", raw)]
    return nm._dedouble("".join(nm._rules(p, TM_RULES) for p in parts if p))


def name_forms(raw: str) -> list[str]:
    """The usable forms in one PersonalName value: split at alias, damaged parts dropped,
    brackets removed with their letters kept, hyphens and spaces kept for ``tm_sounds``."""
    got = []
    parts = []
    alt = re.compile(r"\s\(([^)?]*[A-Za-z][^)?]*)\)")  # after a space, letters, no "?"
    for part in re.split(r"\s+alias\s+", raw or ""):
        # an alternative name in parentheses is a name of its own (card addendum, 2026-12-08)
        parts += [alt.sub("", part), *alt.findall(part)]
    for part in parts:
        part = part.strip()
        if not part or "..." in part or "?" in part or not nm.norm(part):
            continue
        got.append(re.sub(r"[\[\]()]", "", part))
    return got


def finished_parts(folder: Path = TM, max_id: int | None = None) -> list[Path]:
    """Parts with all their lines written; the part being written (fewer lines) is skipped.
    With ``max_id``, only parts wholly at or below it (to rerun on the same ids)."""
    got = []
    for p in sorted(folder.glob("part_*.jsonl")):
        if max_id is not None and (int(p.stem.split("_")[1]) + 1) * PART > max_id:
            continue
        with p.open() as fh:
            if sum(1 for _ in fh) >= PART:
                got.append(p)
    return got


def in_window(dates: list[str], lo: int, hi: int) -> bool:
    found = [m for d in dates for m in CENTURY.findall(d)]
    return bool(found) and all(era == "BC" and lo <= int(c) <= hi for era, c in found)


def select(records, window: list[int], w: dict) -> dict[str, list[int]]:
    """Name form -> TM person ids, for persons inside ``window`` (BC centuries, low and high)."""
    lo, hi = window
    got: dict[str, list[int]] = {}
    for pid, person in records:
        if not in_window([d["value"] for d in person.get(DATE, [])], lo, hi):
            continue
        periods = " ".join(p["value"] for p in person.get(PERIOD, [])).lower()
        if any(x.lower() in periods for x in w["drop_periods"]):
            continue
        region = (person.get(REGION) or [{}])[0].get("value", "")
        if not region.startswith(tuple(w["regions"])):
            continue
        for n in person.get(PERSON_NAME, []):
            for form in name_forms(n.get("value", "")):
                got.setdefault(form, []).append(pid)
    return got


def read_people(parts: list[Path]):
    """(id, person record) for every person in the given parts; counts in ``stamp``."""
    for p in parts:
        for line in p.read_text().splitlines():
            row = json.loads(line)
            reply = row["reply"]
            if not reply:
                continue
            for key, person in reply.items():
                if "/person/" in key:
                    yield row["id"], person
                    break


def tm_list(cfg: dict, classical: set[str], max_id: int | None = None) -> dict:
    """The two windows' lists with the coverage stamp."""
    w = cfg["lab"]["names"]["late_period"]
    parts = finished_parts(max_id=max_id)
    people = list(read_people(parts))
    last = max((int(p.stem.split("_")[1]) for p in parts), default=-1)
    ids = [int(p.stem.split("_")[1]) for p in parts]
    stamp = {
        "finished_parts": len(parts),
        "ids_covered": len(parts) * PART,
        "highest_id_covered": (last + 1) * PART if parts else 0,
        "gaps": sorted(set(range(last + 1)) - set(ids)),
        "persons_read": len(people),
        "provisional": (last + 1) * PART < w["fetch_last_id"],
        "fetch_last_id": w["fetch_last_id"],
    }
    lists = {}
    for key in ("wide", "late"):
        forms = select(people, w[f"centuries_bc_{key}"], w)
        greek = {f for f in forms if nm.norm(f) in classical}
        kept = {f: v for f, v in forms.items() if f not in greek}
        lists[key] = {
            "persons": len({i for v in kept.values() for i in v}),
            "forms": len(kept),
            "dropped_as_classical": sorted(greek),
            "by_form": kept,
        }
    return {"stamp": stamp, "lists": lists}


def to_tm_sounds(by_form: dict[str, list[int]], min_len: int) -> dict[str, list[int]]:
    got: dict[str, list[int]] = {}
    for f, ids in by_form.items():
        s = tm_sounds(f)
        if len(s) >= min_len:
            got.setdefault(s, []).extend(ids)
    return got


def lev(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def near_share(names: list[str], base: set[str], boot: int, seed: int) -> dict:
    """Share of names equal to or one edit from a name in ``base``, with a resampled interval."""
    hit = np.array([n in base or nm.one_edit(n, base) for n in names], dtype=float)
    exact = np.array([n in base for n in names], dtype=float)
    rng = np.random.default_rng(seed)
    draws = [hit[rng.integers(0, len(hit), len(hit))].mean() for _ in range(boot)]
    return {
        "names": len(names),
        "near": [
            round(float(hit.mean()), 3),
            round(float(np.percentile(draws, 2.5)), 3),
            round(float(np.percentile(draws, 97.5)), 3),
        ],
        "exact": round(float(exact.mean()), 3),
    }


def separates(book: list[float], controls: dict[str, list[float]]) -> bool:
    """The card's bar: the book's lower bound above every invention control's upper bound."""
    return all(book[1] > c[2] for c in controls.values())


def nearest(name: str, base: dict[str, list[int]], k: int) -> list[dict]:
    ranked = sorted(base, key=lambda b: (lev(name, b), b))[:k]
    return [{"form": b, "distance": lev(name, b), "tm_person_id": base[b][0]} for b in ranked]


def run(cfg: dict, max_id: int | None = None) -> dict:
    w = cfg["lab"]["names"]
    lp = w["late_period"]
    sets, missing, english = nm.reference_sets(cfg)
    classical = set(sets.get("classical", []))
    tm = tm_list(cfg, classical, max_id)
    res: dict = {
        "settings": lp,
        "coverage": tm["stamp"],
        "sound_rule": "tm_sounds: " + ", ".join(f"{a}->{b}" for a, b in TM_RULES),
        "not_attempted": missing,
    }
    # the reference lists in sounds, as in ``lab.names sounds``
    raw = nm.raw_lists(cfg)
    snd = {
        k: nm.to_sounds(v, "english", w["len_min_any"])
        for k, v in sets.items()
        if nm.SOUND_RULES.get(k) == "english"
    }
    for k, v in raw.items():
        snd[k] = nm.to_sounds(v, nm.SOUND_RULES[k], w["len_min_any"])
    for k in ("kjv_names_scholarly", "kjv_names_german_bible", "census_given"):
        snd.pop(k, None)
    tm_snd = {k: to_tm_sounds(v["by_form"], w["len_min_any"]) for k, v in tm["lists"].items()}
    res["lists"] = {
        k: {
            "persons": v["persons"],
            "name_forms": v["forms"],
            "sound_forms": len(tm_snd[k]),
            "window_bc_centuries": lp[f"centuries_bc_{k}"],
            "dropped_as_classical": v["dropped_as_classical"],
            "forms": {f: ids[: lp["ids_kept"]] for f, ids in sorted(v["by_form"].items())},
        }
        for k, v in tm["lists"].items()
    }
    # the targets, every one in English spelling, as in ``lab.names sounds``
    kjv = set(sets["kjv"])
    real = kjv | classical | set(sets.get("census_1790", []))
    invented = nm.invented_sets(cfg, english, real)
    bible = nm.bible_style_invented(cfg, english, real)
    bom = nm.bom_names(cfg, english, kjv)["coined"]
    pooled = {n for k in ("spalding", "swift", "ossian") for n in invented.get(k, [])}
    letters = {
        "book_of_mormon": bom,
        "invented_pooled": sorted(pooled),
        "spenser": invented.get("spenser", []),
        "eri": bible.get("eri", []),
    }
    targets = {k: nm.to_sounds(v, "english", w["len_min_any"]) for k, v in letters.items() if v}
    targets["book_of_mormon_letters_shuffled"] = nm.shuffled(targets["book_of_mormon"], w["seed"])
    letters["book_of_mormon_letters_shuffled"] = nm.shuffled(bom, w["seed"])
    controls = ("invented_pooled", "eri", "book_of_mormon_letters_shuffled")
    for key in ("wide", "late"):
        label = "egyptian_late"
        base = tm_snd[key]
        out: dict = {}
        # A: every sound list plus this one
        ref = {**snd, label: sorted(base)}
        ref = {
            k: v
            for k, v in ref.items()
            if sum(w["len_min"] <= len(n) <= w["len_max"] for n in v) >= w["min_set"]
        }
        r = nm.design(ref, targets, w, lp["seed"])
        out["A_all_sound_lists"] = _block(r, w, label, controls)
        # B: King James, classical and this list
        three = {k: ref[k] for k in lp["three_lists"] if k in ref}
        three[label] = ref[label]
        fit_n = min(sum(w["len_min"] <= len(n) <= w["len_max"] for n in v) for v in three.values())
        wb = dict(w)
        if fit_n >= w["english_match_n"] + w["english_test_n"]:
            wb.update(match_n=w["english_match_n"], test_n=w["english_test_n"])
        r = nm.design(three, targets, wb, lp["seed"] + 1)
        out["B_three_lists"] = _block(r, wb, label, controls)
        out["B_three_lists"]["match_n"] = wb["match_n"]
        # C: near matches, in sounds and in letters
        bset = set(base)
        lset = {nm.norm(f) for f in tm["lists"][key]["by_form"]}
        tg = {**targets, "kjv": snd["kjv"]}
        lt = {**{k: v for k, v in letters.items() if v}, "kjv": sets["kjv"]}
        c = {
            "sounds": {
                k: near_share(v, bset, lp["bootstrap"], lp["seed"] + 2) for k, v in tg.items()
            },
            "letters": {
                k: near_share(v, lset, lp["bootstrap"], lp["seed"] + 3) for k, v in lt.items()
            },
        }
        snd_book = c["sounds"]["book_of_mormon"]["near"]
        c["book_separates_in_sounds"] = separates(
            snd_book, {k: c["sounds"][k]["near"] for k in controls if k in c["sounds"]}
        )
        c["book_separates_in_letters"] = separates(
            c["letters"]["book_of_mormon"]["near"],
            {k: c["letters"][k]["near"] for k in controls if k in c["letters"]},
        )
        book_s = dict(zip(bom, (nm.english_sounds(n) for n in bom), strict=True))
        c["book_matches_in_sounds"] = {
            n: {"sounds": s, "matches": [m for m in nearest(s, base, 5) if m["distance"] <= 1]}
            for n, s in book_s.items()
            if len(s) >= w["len_min_any"] and (s in bset or nm.one_edit(s, bset))
        }
        out["C_near_matches"] = c
        out["named_cases"] = {
            n: {
                "sounds": nm.english_sounds(n),
                "nearest_in_sounds": nearest(nm.english_sounds(n), base, lp["nearest_shown"]),
                "nearest_in_letters": [
                    {"form": f, "distance": lev(n, nm.norm(f)), "tm_person_id": ids[0]}
                    for f, ids in sorted(
                        tm["lists"][key]["by_form"].items(),
                        key=lambda kv: (lev(n, nm.norm(kv[0])), kv[0]),
                    )[: lp["nearest_shown"]]
                ],
                "match_in_sounds": nearest(nm.english_sounds(n), base, 1)[0]["distance"] <= 1,
            }
            for n in lp["named_cases"]
        }
        res[key] = out
    res["targets"] = {k: len(v) for k, v in targets.items()}
    return res


def _block(r: dict, w: dict, label: str, controls: tuple[str, ...]) -> dict:
    """One design's figures for the new list: recall, every target's share, the card's bar."""
    ok = nm.passed(r, w)
    shares = {
        k: {"names": v["names"], "to_" + label: v["share"][label], "to_kjv": v["share"].get("kjv")}
        | ({"to_egyptian_mk": v["share"]["egyptian"]} if "egyptian" in v["share"] else {})
        for k, v in r["targets"].items()
    }
    block = {
        "sets": r["sets"],
        "chance": r["chance"],
        "held_out_recall": r["held_out_recall"],
        "mean_recall": r["mean_recall"],
        "passed_held_out": ok,
        "kjv_held_out_sent_to_" + label: r["confusion_rows_true_cols_assigned"]["kjv"][label],
        "held_out_" + label + "_sent_to": r["confusion_rows_true_cols_assigned"][label],
        "shares" if ok else "shares_for_the_record": shares,
    }
    if ok:
        book = r["targets"]["book_of_mormon"]["share"][label]
        block["book_separates"] = separates(
            book, {k: r["targets"][k]["share"][label] for k in controls if k in r["targets"]}
        )
    else:
        block["stopped"] = "the held-out check missed; no reading is drawn from this design"
    return block
