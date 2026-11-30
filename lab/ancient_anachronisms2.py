"""BOM-136: BOM-134's anachronism reading on 18 more ancient texts in translation (wave 2).

BOM-134 read twelve texts the Book of Mormon's way: a model lists the concrete things in each
sampled passage, then codes each against the text's own claimed setting (**simulated judging by
an AI model**, ``lab.judge``). Wave 2 adds Mesopotamian, Egyptian, Indian, Chinese, early
Christian and Jewish texts, in translations from 1785 to 1928, and a third group: ancient texts
that claim an earlier author or setting than their writing (*Enoch*, *Jubilees*, the *Twelve
Patriarchs*, Hone's apocryphal gospels, *Pistis Sophia*), read against the CLAIMED setting as the
Book of Mormon and the decoys were. Two texts come in two translations (the Koran: Sale and
Rodwell; *Enoch*: Laurence and Charles), to show how far the translator moves the rate.

Everything that decides a rate is BOM-134's (``lab.ancient_anachronisms``): the two prompts, the
models, the seed, the 300-word passages and the 140-passage sample. Only the texts and their
settings are new (``lab.ancient_anachronisms_wave2``). The check is BOM-134's planted-anachronism
check on the new genuine texts (20 plants, bar 0.9); the other three BOM-134 checks tested the
prompts and the model, which are unchanged. Card:
``data/private/lab/owner/2026-11-29-ancient-anachronisms-wave2/card.md``. Jobs and answers quote
text and stay in the card folder; public files hold names, sizes, ids, short item names, codes
and counts.

Usage::

    python -m lab.ancient_anachronisms2 texts          # sizes and settings -> .../texts.json
    python -m lab.ancient_anachronisms2 jobs           # check-list (plants) and main-list jobs
    python -m lab.ancient_anachronisms2 jobs2 --stage check   # coding jobs for the plants
    python -m lab.ancient_anachronisms2 check          # the planted check -> .../check.json
    python -m lab.ancient_anachronisms2 jobs2 --stage main    # coding jobs from the main lists
    python -m lab.ancient_anachronisms2 score          # check, then rates -> .../result.json
"""

from __future__ import annotations

import argparse
import copy
import json
import random
from contextlib import contextmanager

from lab import ancient_anachronisms as a1
from lab.paths import LOGS, NOTES, REGISTRY, out
from metadata import config

CARD = NOTES / "owner" / "2026-11-29-ancient-anachronisms-wave2"
OUT = REGISTRY / "setting" / "ancient_anachronisms_wave2"
WAVE1 = a1.OUT / "result.json"


def wave2(cfg: dict) -> dict:
    return cfg["lab"]["ancient_anachronisms_wave2"]


def merged(cfg: dict) -> dict:
    """A config whose BOM-134 block carries the wave-2 texts (each with its group): every other
    setting stays BOM-134's, so the shared functions run unchanged."""
    w = wave2(cfg)
    group = {n: g for g, ns in w["groups"].items() for n in ns}
    missing = set(w["texts"]) ^ set(group)
    if missing:
        raise SystemExit(f"texts and groups disagree: {sorted(missing)}")
    m = copy.deepcopy(cfg)
    m["lab"]["ancient_anachronisms"]["texts"] = {
        n: {**t, "group": group[n]} for n, t in w["texts"].items()
    }
    return m


@contextmanager
def here():
    """Point the shared readers and writers at the wave-2 card folder and logs."""
    saved = (a1.CARD, a1.OUT, a1.LOGS)
    a1.CARD, a1.OUT, a1.LOGS = CARD, OUT, LOGS / "ancient_anachronisms_wave2"
    try:
        yield
    finally:
        a1.CARD, a1.OUT, a1.LOGS = saved


def planted_jobs(cfg: dict, samples: dict) -> list[dict]:
    """``per_kind`` plants of each of BOM-134's four kinds in seeded wave-2 genuine passages."""
    s, pl = a1.settings(cfg), wave2(cfg)["planted"]
    kinds = s["planted"]["kinds"]
    pool = [(n, i, p) for n, t in s["texts"].items() if t["group"] == "genuine"
            for i, p in samples.get(n, [])]  # fmt: skip
    k = pl["per_kind"]
    pick = random.Random(f"{s['seed']}-{pl['seed_salt']}").sample(pool, k * len(kinds))
    names = list(kinds)
    return [{"id": f"plant|{names[j // k]}|{n}|{i}", "text": n,
             "passage": a1.plant(p, kinds[names[j // k]]["sentence"])}
            for j, (n, i, p) in enumerate(pick)]  # fmt: skip


def make_jobs(cfg: dict) -> dict:
    texts = a1.all_texts(cfg)
    missing = [n for n, t in texts.items() if t is None]
    if missing:
        raise SystemExit(f"texts not held: {missing}; nothing written")
    samples = {n: a1.sample(n, t, cfg) for n, t in texts.items()}
    check = [{**{k: v for k, v in j.items() if k != "passage"},
              "prompt": a1.list_prompt(j["passage"]), "passage": j["passage"]}
             for j in planted_jobs(cfg, samples)]  # fmt: skip
    main = [{"id": f"main|{n}|{i}", "text": n, "passage": p, "prompt": a1.list_prompt(p)}
            for n, ps in samples.items() for i, p in ps]  # fmt: skip
    return {"check_list": a1._write("check_list", check), "list": a1._write("list", main),
            "label": "simulated judging by an AI model; prepared, not run"}  # fmt: skip


def run_check(cfg: dict) -> dict:
    """The planted check: a plant counts where the lister read its passage as the text's own
    words; found = listed and coded NOT_ATTESTED_THERE_THEN."""
    s, pl = a1.settings(cfg), wave2(cfg)["planted"]
    kinds = s["planted"]["kinds"]
    lists = a1.read_stage("check_list", lambda reply, job: a1.parse_list(reply))
    codes = a1.read_stage("check_code", a1.code_parser)
    st = {"check_list": a1.state(lists), "check_code": a1.state(codes)}
    if not codes["jobs"]:
        return {"refused": "run jobs2 --stage check first", "answers": st}
    if any(r["open"] or r["unreadable"] for r in (lists, codes)):
        return {"refused": "check answers still open or unreadable; nothing scored", "answers": st}
    plants, not_own = {}, 0
    for i in lists["jobs"]:
        kind = i.split("|")[1]
        if not lists["answers"][i]["own_text"]:
            not_own += 1
            continue
        items = codes["jobs"][i]["items"] if i in codes["jobs"] else []
        cs = codes["answers"].get(i, [])
        plants[i] = {"kind": kind, "found": a1.found(items, cs, kinds[kind]["match"])}
    n = len(plants)
    hit = sum(p["found"] for p in plants.values())
    share = hit / n if n else 0.0
    return {"label": "simulated judging by an AI model", "answers": st,
            "plants": n, "not_own_text": not_own, "found": hit, "share": round(share, 3),
            "bar": pl["bar"], "passed": n > 0 and share >= pl["bar"],
            "by_kind": {k: [sum(p["found"] for p in plants.values() if p["kind"] == k),
                            sum(p["kind"] == k for p in plants.values())] for k in kinds},
            "missed": sorted(i for i, p in plants.items() if not p["found"])}  # fmt: skip


def summary(res: dict, cfg: dict) -> dict:
    """Wave 2 beside BOM-134: each group's range, the translator pairs, the book's place."""
    w = wave2(cfg)
    one = json.loads(WAVE1.read_text())["texts"] if WAVE1.exists() else {}
    allr = {**{n: {**r, "wave": 1} for n, r in one.items()},
            **{n: {**r, "wave": 2} for n, r in res.items()}}  # fmt: skip
    out_ = {}
    for key in ("all", "in_the_story"):

        def rate(n: str, key: str = key) -> float:
            return allr[n]["per_10k"][key] or 0.0

        groups = {}
        for g in ("genuine", "pseudepigraphon", "decoy"):
            names = sorted((n for n in allr if allr[n]["group"] == g), key=rate)
            groups[g] = {"texts": {n: rate(n) for n in names},
                         "range": [rate(names[0]), rate(names[-1])] if names else None,
                         "with_zero": sum(rate(n) == 0 for n in names)}  # fmt: skip
        book = rate("book_of_mormon") if "book_of_mormon" in allr else None
        out_[key] = {
            "groups": groups, "book": book,
            "book_above": {g: None if book is None else sum(book > x for x in v["texts"].values())
                           for g, v in groups.items()},
            "of": {g: len(v["texts"]) for g, v in groups.items()},
        }  # fmt: skip
    pairs = {k: {n: allr[n]["per_10k"] if n in allr else None for n in v}
             for k, v in w["pairs"].items()}  # fmt: skip
    return {"by_kind": out_, "translator_pairs": pairs,
            "note": "wave 1 rows from " + str(WAVE1) + "; the Book of Mormon was read once, in "
                    "wave 1"}  # fmt: skip


def score(cfg: dict) -> dict:
    s = a1.settings(cfg)
    chk = run_check(cfg)
    if "refused" in chk or not chk["passed"]:
        return {"refused": chk.get("refused", "the check missed: the texts are not scored"),
                "check": chk}  # fmt: skip
    res = a1.rates(s)
    if "refused" in res:
        return res
    return {"label": "simulated judging by an AI model (" + s["list_model"] + " lists, "
            + s["code_model"] + " codes)", "answers": res["answers"], "check": chk,
            "texts": res["texts"], "comparison": summary(res["texts"], cfg)}  # fmt: skip


def texts_report(cfg: dict) -> dict:
    s = a1.settings(cfg)
    rep = a1.texts_report(cfg)
    main = sum(r["sampled"] or 0 for r in rep.values())
    plants = len(s["planted"]["kinds"]) * wave2(cfg)["planted"]["per_kind"]
    calls = {"check_list": plants, "check_code_at_most": plants, "list": main,
             "code_at_most": main, "total_at_most": 2 * (plants + main)}  # fmt: skip
    return {"texts": rep, "held_out": wave2(cfg).get("held_out", []), "calls": calls}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["texts", "jobs", "jobs2", "check", "score"])
    ap.add_argument("--stage", choices=["check", "main"], default="main")
    a = ap.parse_args(argv)
    cfg = merged(config.load())
    with here():
        if a.cmd == "texts":
            body = texts_report(cfg)
            out(OUT / "texts.json").write_text(json.dumps(a1._stamp(body), indent=1) + "\n")
            print(json.dumps(body, indent=1))
            return 0
        if a.cmd == "jobs":
            print(json.dumps(make_jobs(cfg), indent=1))
            return 0
        if a.cmd == "jobs2":
            print(json.dumps(a1.code_jobs(cfg, a.stage, agree=False), indent=1))
            return 0
        if a.cmd == "check":
            res = run_check(cfg)
            if "refused" in res:
                print("refused:", res["refused"], json.dumps(res["answers"]))
                return 1
            out(OUT / "check.json").write_text(json.dumps(a1._stamp(res), indent=1) + "\n")
            print(res["found"], "of", res["plants"], "passed" if res["passed"] else "MISSED")
            return 0 if res["passed"] else 1
        res = score(cfg)
        if "refused" in res:
            print("refused:", res["refused"])
            return 1
        out(OUT / "result.json").write_text(json.dumps(a1._stamp(res), indent=1) + "\n")
        print("wrote", OUT / "result.json")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
