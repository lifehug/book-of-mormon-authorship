"""BOM-111, What's left: a published item list (Kirchhoff 1943), Landa, and the book's figurative
items sorted.

Three additions to ``lab.inventory``, under the card addendum
``data/private/lab/owner/2026-12-04-inventory-whats-left/card.md`` (settings
``lab.inventory.whats_left``):

1. **Kirchhoff's list.** Every element of Kirchhoff's 1943 lists (I typically Mesoamerican, II
   shared, III absent), keyed in his words in the card folder, is read by two models blind to each
   other (**simulated judging by an AI model**): is it a material thing, and which English words
   name it. Items both call material, with the union of their terms, replace the model's list:
   the held-out check is rerun, the New World count is redone with group I.
2. **Landa** (Gates 1937, sections I-LII; Tozzer 1941 as a sensitivity) as a third kind of
   Mesoamerican text: where it lands, its New World rate, and what a profile built from it
   recognises.
3. **Figurative items.** Every item occurrence in the Book of Mormon is given one of BOM-137's six
   uses (NOTE, QUOTED, VISION, FIGURE, NAME, THING) by a model, with BOM-137's composed check
   and a blind second reading by another model; closeness is recomputed on THING occurrences.

Jobs and answers quote text and stay in the card folder; the result holds ids, names and counts.

Usage::

    python -m lab.inventory_more jobs      # write the Kirchhoff and use jobs (private); sizes
    python -m lab.inventory_more status    # answered, open and unreadable per jobs file
    python -m lab.inventory_more run       # -> data/lab/setting/inventory/result_more.json
"""

from __future__ import annotations

import argparse
import json
import random
import re
import subprocess
from collections import Counter
from contextlib import contextmanager

import numpy as np

from lab import anachronism_use as au
from lab import ancient_anachronisms as a1
from lab import inventory as inv
from lab.numbers import _file, bom_text
from lab.paths import LOGS, NOTES, out
from metadata import config

CARD = NOTES / "owner" / "2026-12-04-inventory-whats-left"
OUT = inv.OUT / "result_more.json"
SIMULATED = "SIMULATED JUDGING BY AN AI MODEL (lab.judge; BOM-111). "
GATES = inv.SETTING / "landa_gates_1937.txt"
TOZZER = inv.SETTING / "tozzer_landa_relacion_1941" / "mpl.305.897265.toz.18.1869_djvu.txt"
NATIVE_CHRONICLE = ("native", "chronicle")


def settings(cfg: dict) -> dict:
    return cfg["lab"]["inventory"]["whats_left"]


def _load(path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def _write_jobs(name: str, rows: list[dict]) -> None:
    out(CARD / name).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in rows))


# ------------------------------------------------------------------------------ 1. Kirchhoff


def traits() -> list[dict]:
    return json.loads((CARD / "kirchhoff_traits.json").read_text())["traits"]


def kirchhoff_prompt(batch: list[dict], s: dict) -> str:
    listed = "\n".join(f"{i + 1}. {t['trait']}" for i, t in enumerate(batch))
    kinds = ", ".join(s["kirchhoff_kinds"])
    return (
        SIMULATED + "Below are cultural traits, in Spanish, from Paul Kirchhoff's 1943 list of "
        f"traits of Mesoamerica.\n\n{listed}\n\nFor each trait: (a) is it, or does it name, a "
        "material thing (an animal, a plant or food, a material, a tool or weapon, a building or "
        "structure, clothing or ornament, or another object)? A practice, belief, custom, "
        "institution, calendar or idea is not a material thing, unless the trait names a "
        f"specific object. (b) if yes, its kind, one of: {kinds}. (c) if yes, up to "
        f"{s['kirchhoff_max_terms']} English words or two-word phrases (lower case) that an "
        "English book would use to name that specific thing, including any native name used in "
        "English (e.g. a Nahuatl word). Leave out words that mainly name an Old World thing, and "
        'leave out "corn". Reply with one line of JSON only: {"traits": [{"n": 1, "material": '
        '"yes" or "no", "kind": "...", "terms": ["...", ...]}, ...]} with one entry for every '
        "trait, in order (kind and terms empty when material is no)."
    )


def parse_traits(reply: str | None, n: int, s: dict) -> list[dict] | None:
    """One reading per trait, in order; None unless all ``n`` are readable."""
    r = a1._json(reply)
    if r is None or not isinstance(r.get("traits"), list):
        return None
    got: dict[int, dict] = {}
    for e in r["traits"]:
        if not isinstance(e, dict):
            return None
        try:
            i = int(e.get("n"))
        except (TypeError, ValueError):
            return None
        m = str(e.get("material", "")).strip().lower()
        if m not in ("yes", "no"):
            return None
        kind = str(e.get("kind") or "").strip().lower()
        terms = e.get("terms") or []
        if not isinstance(terms, list):
            return None
        clean = []
        for t in terms[: s["kirchhoff_max_terms"]]:
            t = re.sub(r"\s+", " ", str(t).strip().lower())
            if t and 1 <= len(t.split()) <= 2 and re.fullmatch(r"[a-z' -]+", t) and t != "corn":
                clean.append(t)
        if m == "yes" and kind not in s["kirchhoff_kinds"]:
            return None
        got[i] = {"material": m == "yes", "kind": kind if m == "yes" else None, "terms": clean}
    if sorted(got) != list(range(1, n + 1)):
        return None
    return [got[i] for i in range(1, n + 1)]


def kirchhoff_jobs(s: dict) -> list[dict]:
    ts = traits()
    k = s["kirchhoff_batch"]
    return [
        {
            "id": f"k{i // k:02d}",
            "traits": [t["id"] for t in ts[i : i + k]],
            "prompt": kirchhoff_prompt(ts[i : i + k], s),
        }
        for i in range(0, len(ts), k)
    ]


def read_kirchhoff(model: str, s: dict) -> dict:
    jobs = {j["id"]: j for j in _load(CARD / "jobs_kirchhoff.jsonl")}
    got, bad = {}, []
    for r in _load(CARD / f"answers_kirchhoff_{model}.jsonl"):
        j = jobs.get(r["id"])
        if j is None:
            continue
        p = parse_traits(r.get("reply"), len(j["traits"]), s)
        if p is None:
            bad.append({"id": r["id"], "reply": r.get("reply")})
            continue
        for tid, reading in zip(j["traits"], p, strict=True):
            got[tid] = reading
    unread = [b for b in bad if jobs[b["id"]]["traits"][0] not in got]
    if unread:
        out(LOGS / f"inventory_more_unparsed_kirchhoff_{model}.jsonl").write_text(
            "".join(json.dumps(b, ensure_ascii=False) + "\n" for b in unread)
        )
    open_ = [jid for jid, j in jobs.items() if j["traits"][0] not in got]
    return {"readings": got, "open_or_unreadable": open_}


def kirchhoff_items(cfg: dict) -> dict:
    """The agreed material traits with their terms; kappa on material yes/no."""
    s = settings(cfg)
    a_model, b_model = s["kirchhoff_models"]
    ra, rb = read_kirchhoff(a_model, s), read_kirchhoff(b_model, s)
    ts = traits()
    res: dict = {
        "label": SIMULATED.strip(),
        "traits": len(ts),
        "open": {a_model: ra["open_or_unreadable"], b_model: rb["open_or_unreadable"]},
    }
    if ra["open_or_unreadable"] or rb["open_or_unreadable"]:
        res["state"] = "open"
        return res
    A, B = ra["readings"], rb["readings"]
    ma = ["yes" if A[t["id"]]["material"] else "no" for t in ts]
    mb = ["yes" if B[t["id"]]["material"] else "no" for t in ts]
    k = a1.kappa(ma, mb)
    items, disagree = [], []
    for t in ts:
        x, y = A[t["id"]], B[t["id"]]
        if x["material"] != y["material"]:
            disagree.append(t["id"])
        if not (x["material"] and y["material"]):
            continue
        union = sorted(set(x["terms"]) | set(y["terms"]))
        inter = sorted(set(x["terms"]) & set(y["terms"]))
        items.append(
            {
                "id": t["id"],
                "group": t["group"],
                "kind": x["kind"],
                "kind_agrees": x["kind"] == y["kind"],
                "terms_union": union,
                "terms_intersection": inter,
            }
        )
    res.update(
        state="done",
        material={a_model: ma.count("yes"), b_model: mb.count("yes"), "both": len(items)},
        kappa_material=None if k is None else round(k, 4),
        material_disagreements=disagree,
        items=items,
    )
    return res


def kirchhoff_lexicon(items: list[dict], which: str) -> dict:
    """A lexicon in ``lab.inventory``'s shape: lemma = trait id; forms = the terms and plurals."""
    lx: dict = {"items": {}, "forms": {}, "multi": {}, "collisions": []}
    kinds = {
        "animal": "animals",
        "plant_food": "plants_foods",
        "material": "metals_materials",
        "tool_weapon": "tools_weapons",
        "building": "buildings",
    }
    for it in items:
        terms = it[f"terms_{which}"]
        if not terms:
            continue
        cat = kinds.get(it["kind"], it["kind"])
        cat = cat if cat in inv.CATEGORIES else "other"
        spec = {
            "category": cat,
            "lc": False,
            "guard": False,
            "forms": set(),
            "origin": {"K" + it["group"]},
        }
        for term in terms:
            for f in inv._plurals(term):
                if f in lx["forms"] and lx["forms"][f] != it["id"]:
                    lx["collisions"].append((f, lx["forms"][f], it["id"]))
                    continue
                lx["forms"][f] = it["id"]
                spec["forms"].add(f)
        if spec["forms"]:
            lx["items"][it["id"]] = spec
    lx["multi"] = {f: lm for f, lm in lx["forms"].items() if " " in f}
    return lx


@contextmanager
def using(lexicon: dict):
    """Run ``lab.inventory`` with another item list (its functions read these module globals)."""
    keep = (inv.LEX, inv.LEMMAS, inv.INDEX, inv.APART)
    inv.LEX = lexicon
    inv.LEMMAS = sorted(lexicon["items"])
    inv.INDEX = {lm: i for i, lm in enumerate(inv.LEMMAS)}
    inv.APART = set()
    try:
        yield
    finally:
        inv.LEX, inv.LEMMAS, inv.INDEX, inv.APART = keep


def group_rates(texts: dict[str, dict], lexicon: dict) -> dict:
    """Kirchhoff group I and group II-III items per 10,000 words, per text."""
    res = {}
    for name, t in texts.items():
        by = Counter()
        for lm, k in t["whole"].items():
            spec = lexicon["items"].get(lm)
            if spec:
                by["I" if "KI" in spec["origin"] else "II_III"] += k
        res[name] = {
            "world": t.get("world"),
            "register": t.get("register"),
            "group_I_per_10k": round(by["I"] * 1e4 / t["words"], 3),
            "group_II_III_per_10k": round(by["II_III"] * 1e4 / t["words"], 3),
            "items_named": sorted(lm for lm in t["whole"] if lm in lexicon["items"]),
        }
    return res


def range_by_world(rows: dict, key: str) -> dict:
    res: dict = {}
    for r in rows.values():
        g = r["world"] if r["world"] != "mesoamerica" else f"mesoamerica_{r['register']}"
        res.setdefault(g, []).append(r[key])
    return {
        g: {"min": min(v), "max": max(v), "median": float(np.median(v)), "n": len(v)}
        for g, v in sorted(res.items())
    }


# ------------------------------------------------------------------------------ 2. Landa


def gates_text(s: dict) -> str | None:
    raw = _file(GATES)
    if raw is None:
        return None
    lo, hi = s["landa_gates_files"]
    keep = []
    for part in re.split(r"^=== (ybac\d\d)\.htm ===$", raw, flags=re.M)[1:]:
        keep.append(part)
    body = []
    for name, text in zip(keep[0::2], keep[1::2], strict=True):
        if not lo <= int(name[4:]) <= hi:
            continue
        lines = text.splitlines()
        start = next((i + 1 for i, ln in enumerate(lines) if "at sacred-texts.com" in ln), 0)
        stop = next(
            (
                i
                for i, ln in enumerate(lines)
                if ln.strip() in ("Footnotes",) or ln.startswith("Next:")
            ),
            len(lines),
        )
        for ln in lines[start:stop]:
            if re.fullmatch(r"\s*p\. \d+\s*", ln) or ln.strip() == "Click to enlarge":
                continue
            body.append(ln)
    return "\n".join(body)


def tozzer_text() -> str | None:
    raw = _file(TOZZER)
    if raw is None:
        return None
    heads = [m.start() for m in re.finditer(r"TEXT AND NOTES \d+", raw)]
    if not heads:
        return None
    raw = raw[heads[0] : heads[-1]]
    keep = []
    for para in re.split(r"\n\s*\n", raw):
        p = para.strip()
        if not p or re.match(r"^\d{1,4}\s", p) or p.startswith("(Footnote"):
            continue
        if re.fullmatch(r"(TEXT AND NOTES \d+|\d+ LANDA.{0,20})", p):
            continue
        keep.append(p)
    return "\n\n".join(keep)


def recognition(sp: inv.Space, texts: dict, built_from: list[str], place: list[str]) -> dict:
    """A Mesoamerica profile from ``built_from`` (other worlds unchanged) placing ``place``."""
    mem = inv.members({k: v for k, v in texts.items() if v.get("world")})
    mem["mesoamerica"] = built_from
    prof = sp.profiles(mem)
    rows = {}
    for name in place:
        sc = inv.cosines(sp.whole[name], prof)
        ch = [inv.best(inv.cosines(x, prof)) for x in sp.chunks.get(name, [])]
        rows[name] = {
            "placed": inv.best(sc),
            "scores": sc,
            "chunks_in_mesoamerica": [sum(c == "mesoamerica" for c in ch), len(ch)],
        }
    hit = sum(r["placed"] == "mesoamerica" for r in rows.values())
    return {"built_from": built_from, "texts": rows, "in_mesoamerica": [hit, len(rows)]}


def landa_block(data: dict, ka: dict, landa: dict[str, dict], cfg: dict, book: dict) -> dict:
    """Landa placed, its rates, and recognition both ways; the book with Landa in Mesoamerica."""
    n = cfg["lab"]["inventory"]
    texts = dict(data["texts"])
    for name, c in landa.items():
        texts[name] = {**c, "world": None, "register": "relacion"}
    sp = inv.Space(texts, ka["weights"], np.ones(len(inv.LEMMAS)), cfg)
    res: dict = {}
    for name in landa:
        res[name] = {
            "words": landa[name]["words"],
            **inv.rates(landa[name]),
            "placed": inv.place(sp, name, landa[name], texts, cfg, True),
        }
    meso = {
        r: [k for k, t in texts.items() if t.get("world") == "mesoamerica" and t["register"] == r]
        for r in NATIVE_CHRONICLE
    }
    main = "landa_gates_1937"
    if main in landa:
        res["recognition"] = {
            "landa_profile_places_native": recognition(sp, texts, [main], meso["native"]),
            "landa_profile_places_chronicles": recognition(sp, texts, [main], meso["chronicle"]),
            "native_profile_places_landa": recognition(sp, texts, meso["native"], list(landa)),
            "chronicle_profile_places_landa": recognition(
                sp, texts, meso["chronicle"], list(landa)
            ),
            "bar": n["bar_register"],
        }
        withl = dict(texts)
        withl[main] = {**texts[main], "world": "mesoamerica"}
        sp2 = inv.Space(withl, ka["weights"], np.ones(len(inv.LEMMAS)), cfg)
        res["book_with_landa_in_mesoamerica"] = {
            k: {
                "scores": p["scores"],
                "closest": p["closest"],
                "closest_share": p["resampled"]["closest_share"],
            }
            for k, c in book.items()
            for p in [inv.place(sp2, "book_of_mormon", c, withl, cfg, False)]
        }
    return res


# ------------------------------------------------------------------------------ 3. uses


def book_occurrences() -> tuple[str, list[tuple[int, int]], list[tuple[int, str]], list[str]]:
    """The book's text as counted, each token's character span, item occurrences, tokens."""
    text = bom_text(False)
    t2 = inv.JOINED.sub(r"\1\2", text.replace(chr(0x17F), "s"))
    spans = [m.span() for m in inv.TOKEN.finditer(t2)]
    words = [inv.repair(w) for w in inv.TOKEN.findall(t2)]
    assert len(spans) == len(words)
    return t2, spans, inv.occurrences(words), words


def surface(words: list[str], pos: int, lemma: str) -> str:
    two = " ".join(words[pos : pos + 2]).lower()
    return two if two in inv.LEX["multi"] and inv.LEX["multi"][two] == lemma else words[pos]


def use_passages(s: dict) -> list[dict]:
    """One passage per ``use_passage_words`` words that holds at least one item occurrence."""
    t2, spans, occ, words = book_occurrences()
    size = s["use_passage_words"]
    by: dict[int, list[tuple[int, str]]] = {}
    for pos, lm in occ:
        by.setdefault(pos // size, []).append((pos, lm))
    rows = []
    for b, found in sorted(by.items()):
        a, z = b * size, min((b + 1) * size, len(words)) - 1
        seen: Counter = Counter()
        labels = []
        for pos, lm in found:
            w = surface(words, pos, lm)
            seen[w.lower()] += 1
            k = seen[w.lower()]
            labels.append(f'"{w}"' + (f" (occurrence {k} of this word here)" if k > 1 else ""))
        rows.append(
            {
                "id": f"p{b:04d}",
                "start": a,
                "positions": [p for p, _ in found],
                "lemmas": [lm for _, lm in found],
                "items": labels,
                "passage": t2[spans[a][0] : spans[z][1]],
            }
        )
    return rows


def use_jobs(cfg: dict) -> dict:
    s = settings(cfg)
    uses = cfg["lab"]["anachronism_use"]["uses"]
    ci = json.loads((au.CARD / "check_items.json").read_text())
    check = [
        {
            "id": p["id"],
            "items": [x[0] for x in p["items"]],
            "prompt": au.prompt(ci["setting"], p["text"], [x[0] for x in p["items"]], uses),
        }
        for p in ci["passages"]
    ]
    main = [
        {
            "id": r["id"],
            "items": r["items"],
            "lemmas": r["lemmas"],
            "positions": r["positions"],
            "prompt": au.prompt(s["use_setting"], r["passage"], r["items"], uses),
        }
        for r in use_passages(s)
    ]
    order = sorted(main, key=lambda j: j["id"])
    random.Random(s["use_agreement_seed"]).shuffle(order)
    agree, n = [], 0
    for j in order:
        if n >= s["use_agreement_items"]:
            break
        agree.append({**j, "id": j["id"] + "#2"})
        n += len(j["items"])
    for j in check + main + agree:
        j["prompt"] = j["prompt"].replace(au.SIMULATED, SIMULATED)
    _write_jobs("jobs_use_check.jsonl", check)
    _write_jobs("jobs_use_main.jsonl", main)
    half = (len(main) + 1) // 2
    _write_jobs("jobs_use_main_a.jsonl", main[:half])  # two shards, run side by side
    _write_jobs("jobs_use_main_b.jsonl", main[half:])
    _write_jobs("jobs_use_agree.jsonl", agree)
    return {
        "check": len(check),
        "main": [len(main), sum(len(j["items"]) for j in main)],
        "agree": [len(agree), n],
    }


def parse_kirchhoff_job(reply: str | None, job: dict) -> list[dict] | None:
    """For logs/lab/judge_runner_jobs.zsh: a reply is readable when every trait is answered."""
    if not _S:
        _S.update(settings(config.load()))
    return parse_traits(reply, len(job["traits"]), _S)


_S: dict = {}


def parse_use_job(reply: str | None, job: dict) -> list[str] | None:
    """For logs/lab/judge_runner_jobs.zsh: one of the six uses for every item, in order."""
    return au.parse(reply, len(job["items"]), _uses())


_USES: list[str] = []


def _uses() -> list[str]:
    """BOM-137's six uses, read once from the config."""
    if not _USES:
        _USES.extend(config.load()["lab"]["anachronism_use"]["uses"])
    return _USES


def read_uses(jobs_name: str, answers_name: str, uses: list[str], tag: str) -> dict:
    jobs = {j["id"]: j for j in _load(CARD / jobs_name)}
    got, bad = {}, {}
    for r in _load(CARD / answers_name):
        if r["id"] not in jobs:
            continue
        p = au.parse(r.get("reply"), len(jobs[r["id"]]["items"]), uses)
        if p is None:
            bad[r["id"]] = r.get("reply")
        else:
            got[r["id"]] = p
    unread = sorted(set(bad) - set(got))
    if unread:
        out(LOGS / f"inventory_more_unparsed_{tag}.jsonl").write_text(
            "".join(
                json.dumps({"id": i, "reply": bad[i]}, ensure_ascii=False) + "\n" for i in unread
            )
        )
    left = [i for i in jobs if i not in got and i not in bad]
    return {"jobs": jobs, "answers": got, "open": left, "unreadable": unread}


def uses_block(cfg: dict, data: dict, ka: dict) -> dict:
    s = settings(cfg)
    uses = cfg["lab"]["anachronism_use"]["uses"]
    chk = read_uses("jobs_use_check.jsonl", "answers_use_check.jsonl", uses, "use_check")
    main = read_uses("jobs_use_main.jsonl", "answers_use_main.jsonl", uses, "use_main")
    agr = read_uses("jobs_use_agree.jsonl", "answers_use_agree.jsonl", uses, "use_agree")
    st = {
        k: {
            "jobs": len(r["jobs"]),
            "answered": len(r["answers"]),
            "open": len(r["open"]),
            "unreadable": len(r["unreadable"]),
        }
        for k, r in (("check", chk), ("main", main), ("agree", agr))
    }
    res: dict = {"label": SIMULATED.strip(), "answers": st}
    if any(r["open"] or r["unreadable"] for r in (chk, main, agr)):
        res["state"] = "open"
        return res
    # the composed check
    key = {
        p["id"]: [x[1] for x in p["items"]]
        for p in json.loads((au.CARD / "check_items.json").read_text())["passages"]
    }
    right, of = Counter(), Counter()
    for pid, truth in key.items():
        for t, g in zip(truth, chk["answers"][pid], strict=True):
            of[t] += 1
            right[t] += t == g
    total = sum(right.values())
    per_use = {u: [right[u], of[u]] for u in uses}
    check_ok = total >= s["use_check_bar"] and all(
        r >= s["use_check_bar_per_use"] for r, _ in per_use.values()
    )
    # the second reading
    a, b = [], []
    for jid, second in agr["answers"].items():
        a += main["answers"][jid[:-2]]
        b += second
    lit = set(s["literal_uses"])
    k6 = a1.kappa(a, b)
    kb = a1.kappa([x in lit for x in a], [x in lit for x in b])
    res["check"] = {"right": total, "of": sum(of.values()), "per_use": per_use, "passed": check_ok}
    res["agreement"] = {
        "items": len(a),
        "kappa_six_uses": round(k6, 4),
        "kappa_thing_vs_not": round(kb, 4),
        "bar": s["use_kappa_bar"],
        "passed": kb >= s["use_kappa_bar"],
        "thing_share": {
            "first": round(sum(x in lit for x in a) / len(a), 4),
            "second": round(sum(x in lit for x in b) / len(b), 4),
        },
    }
    # the book's occurrences by use
    by_use, by_item = Counter(), {}
    literal: Counter = Counter()
    literal_pos: list[tuple[int, str]] = []
    for jid, j in main["jobs"].items():
        for pos, lm, u in zip(j["positions"], j["lemmas"], main["answers"][jid], strict=True):
            by_use[u] += 1
            by_item.setdefault(lm, Counter())[u] += 1
            if u in lit:
                literal[lm] += 1
                literal_pos.append((pos, lm))
    total_occ = sum(by_use.values())
    res["occurrences"] = {
        "total": total_occ,
        "by_use": dict(by_use),
        "thing_share": round(sum(by_use[u] for u in lit) / total_occ, 4),
    }
    cats: dict[str, Counter] = {}
    for lm, c in by_item.items():
        cat = inv.LEX["items"][lm]["category"] if lm in inv.LEX["items"] else "apart"
        cats.setdefault(cat, Counter()).update(c)
    res["by_category"] = {k: dict(v) for k, v in sorted(cats.items())}
    res["most_often_not_a_thing"] = [
        {
            "item": lm,
            "occurrences": sum(c.values()),
            "thing": sum(c[u] for u in lit),
            "by_use": dict(c),
        }
        for lm, c in sorted(
            by_item.items(), key=lambda kv: -(sum(kv[1].values()) - sum(kv[1][u] for u in lit))
        )[:25]
    ]
    # closeness on THING occurrences only (comparison texts unsorted)
    words = len(book_occurrences()[3])
    n = cfg["lab"]["inventory"]
    chunks: list[Counter] = [Counter() for _ in range(words // n["chunk_words"])]
    for pos, lm in literal_pos:
        if pos // n["chunk_words"] < len(chunks):
            chunks[pos // n["chunk_words"]][lm] += 1
    c = {"words": words, "whole": dict(literal), "chunks": [dict(x) for x in chunks]}
    sp = ka["spaces"]["as_is"]
    p = inv.place(sp, "book_of_mormon_things_only", c, data["texts"], cfg, True)
    res["closeness_things_only"] = {
        "reading_passed_checks": bool(check_ok and kb >= s["use_kappa_bar"]),
        "items": len([lm for lm in literal if lm in inv.INDEX]),
        "occurrences": sum(literal.values()),
        "scores": p["scores"],
        "closest": p["closest"],
        "resampled": p["resampled"],
        "chunks": p.get("chunks"),
        "by_category": {
            k: {"closest": v["closest"], "clear": v["clear"]} for k, v in p["by_category"].items()
        },
        "note": "comparison texts are counted whole, not sorted by use",
    }
    return res


# ------------------------------------------------------------------------------ commands


def run(cfg: dict) -> dict:
    s = settings(cfg)
    res: dict = {"settings": s, "label": SIMULATED.strip()}
    # main lexicon: Landa and the figurative sorting
    data = inv.load_counts(cfg)
    ka = inv.known_answer(data, cfg)
    book = {
        "all_text": inv.counted("book_of_mormon", bom_text(False), cfg),
        "without_quoted_chapters": inv.counted(
            "book_of_mormon_without_quoted", bom_text(True), cfg
        ),
    }
    landa_raw = {"landa_gates_1937": gates_text(s), "landa_tozzer_1941": tozzer_text()}
    res["not_attempted"] = [k for k, t in landa_raw.items() if not t]
    res["landa_words_kept"] = {k: len(t.split()) for k, t in landa_raw.items() if t}
    g, z = (
        res["landa_words_kept"].get("landa_gates_1937"),
        res["landa_words_kept"].get("landa_tozzer_1941"),
    )
    if g and z and z > 1.5 * g:  # POST HOC: the note rule failed to separate Tozzer's notes
        res["tozzer_not_used"] = (
            "post hoc: the rule kept far more words than Gates's translation of the same text, "
            "so most of what it kept is Tozzer's notes; not placed"
        )
        landa_raw["landa_tozzer_1941"] = None
    landa = {k: inv.counted(k, t, cfg) for k, t in landa_raw.items() if t}
    res["landa"] = {"model_list": landa_block(data, ka, landa, cfg, book)}
    res["landa"]["new_world_per_10k_model_list"] = {
        "landa": {k: inv.rates(c)["origin_per_10k"]["NW"] for k, c in landa.items()},
        "worlds": range_by_world(
            {
                k: {
                    "world": t["world"],
                    "register": t["register"],
                    "nw": inv.rates(t)["origin_per_10k"]["NW"],
                }
                for k, t in data["texts"].items()
                if t["world"] != "background"
            },
            "nw",
        ),
    }
    res["figurative"] = uses_block(cfg, data, ka)
    # Kirchhoff's list
    ki = kirchhoff_items(cfg)
    res["kirchhoff"] = {k: v for k, v in ki.items() if k != "items"}
    if ki.get("state") != "done":
        return res
    res["kirchhoff"]["items"] = ki["items"]
    for which in ("union", "intersection"):
        lx = kirchhoff_lexicon(ki["items"], which)
        block: dict = {"items_with_terms": len(lx["items"]), "collisions": lx["collisions"]}
        with using(lx):
            kd = inv.load_counts(cfg)
            kk = inv.known_answer(kd, cfg)
            ho = kk["result"]["as_is"]["held_out"]
            block["known_answer"] = {
                "whole": {k: ho["whole"][k] for k in ("rate", "pooled", "passed", "confusion")},
                "chunks": {k: ho["chunks"][k] for k in ("rate", "passed")},
                "register": {
                    k: v["in_mesoamerica"]
                    for k, v in kk["result"]["as_is"]["register"].items()
                    if isinstance(v, dict)
                },
            }
            kb = {
                "all_text": inv.counted("book_of_mormon", bom_text(False), cfg),
                "without_quoted_chapters": inv.counted(
                    "book_of_mormon_without_quoted", bom_text(True), cfg
                ),
            }
            kl = {k: inv.counted(k, t, cfg) for k, t in landa_raw.items() if t}
            allt = {
                **kd["texts"],
                **{
                    f"book_of_mormon/{k}": {**c, "world": None, "register": "book"}
                    for k, c in kb.items()
                },
                **{k: {**c, "world": None, "register": "relacion"} for k, c in kl.items()},
            }
            rows = group_rates(
                {k: v for k, v in allt.items() if v.get("world") != "background"}, lx
            )
            block["group_rates"] = rows
            block["group_I_by_world"] = range_by_world(
                {k: v for k, v in rows.items() if v["world"]}, "group_I_per_10k"
            )
            block["group_II_III_by_world"] = range_by_world(
                {k: v for k, v in rows.items() if v["world"]}, "group_II_III_per_10k"
            )
            block["book_items"] = {k: inv.item_table(c) for k, c in kb.items()}
            if ho["whole"]["passed"]:
                block["book_placed"] = {}
                for k, c in kb.items():
                    if not c["whole"]:
                        block["book_placed"][k] = "undefined: the book names no item on the list"
                        continue
                    block["book_placed"][k] = inv.place(
                        kk["spaces"]["as_is"], k, c, kd["texts"], cfg, ho["chunks"]["passed"]
                    )
                block["landa"] = landa_block(kd, kk, kl, cfg, kb)
            else:
                block["book_placed"] = "not scored: the held-out check missed its bar"
        res["kirchhoff"][which] = block
    inv.prepare(cfg)  # restore the main list's long-s vocabulary
    return res


def status(cfg: dict) -> dict:
    s = settings(cfg)
    uses = cfg["lab"]["anachronism_use"]["uses"]
    res = {}
    for m in s["kirchhoff_models"]:
        r = read_kirchhoff(m, s)
        res[f"kirchhoff_{m}"] = {
            "traits_read": len(r["readings"]),
            "open_or_unreadable": len(r["open_or_unreadable"]),
        }
    for tag in ("check", "main", "agree"):
        r = read_uses(f"jobs_use_{tag}.jsonl", f"answers_use_{tag}.jsonl", uses, f"use_{tag}")
        res[f"use_{tag}"] = {
            "jobs": len(r["jobs"]),
            "answered": len(r["answers"]),
            "open": len(r["open"]),
            "unreadable": len(r["unreadable"]),
        }
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["jobs", "status", "run"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "jobs":
        s = settings(cfg)
        kj = kirchhoff_jobs(s)
        _write_jobs("jobs_kirchhoff.jsonl", kj)
        inv.prepare(cfg)
        print(json.dumps({"kirchhoff": len(kj), "uses": use_jobs(cfg)}, indent=1))
        return 0
    if a.cmd == "status":
        print(json.dumps(status(cfg), indent=1))
        return 0
    res = run(cfg)
    res["config_sha256"] = config.sha256_of_config()
    res["commit"] = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    out(OUT).write_text(json.dumps(res, indent=1, default=sorted) + "\n")
    print("wrote", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
