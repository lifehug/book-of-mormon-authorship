"""BOM-112 follow-up: the Dales' items, "also true of the Bible's world", coded again, blind.

The ``near_east`` field of ``lab.dalechecklist_coding`` was coded once, by the AI agent of
2026-11-21 from memory. Here two other models (``lab.dale_checklist.bible_world.models``) code it
again, separately, by the same written rule, on the same item lines (``FEATURE``), with eight
planted known items (``PLANTED``) mixed in unmarked. Every answer is **simulated judging by an AI
model**. Card: ``data/private/lab/owner/2026-12-04-dale-bible-world/card.md``.

Usage::

    python -m lab.dalechecklist_bibleworld jobs    # private jobs, one file per model (seconds)
    python -m lab.dalechecklist_bibleworld score   # -> .../dale_checklist/bible_world.json
"""

from __future__ import annotations

import argparse
import json
import random
import re

from lab import dalechecklist as dc
from lab import dalechecklist_coding as coding
from lab.paths import LOGS, NOTES, out
from metadata import config

FOLDER = NOTES / "owner" / "2026-12-04-dale-bible-world"
OUT = dc.PUBLIC / "bible_world.json"
SIMULATED = "simulated judging by an AI model"
VALUES = ("yes", "no", "unclear")

# Written 2026-12-04 by the AI agent, before any question (card): plainly yes / plainly no under
# the rule below.
PLANTED = {
    "P:1": ("Kings and warriors ride in horse-drawn war chariots.", "yes"),
    "P:2": ("Boys are circumcised as a religious rite.", "yes"),
    "P:3": ("Cities are walled and entered by gates.", "yes"),
    "P:4": ("A written law code is kept and taught by priests.", "yes"),
    "P:5": ("Cacao beans are used as money.", "no"),
    "P:6": ("Books are made of bark paper folded like a screen.", "no"),
    "P:7": ("A 260-day ritual calendar is kept.", "no"),
    "P:8": ("Llamas are kept as pack animals.", "no"),
}

RULE = (
    "yes if the feature is stated or plainly shown in the King James Bible (Old or New "
    "Testament) or is a commonplace of the ancient Near East in the Bible's period (Israel, "
    "Egypt, Mesopotamia, Persia), so that a reader of the Bible could have met it; no if "
    "neither; unclear if only partly, or only under a loose reading."
)

PROMPT = """This is part of a study; your answers are recorded as simulated judging by an AI \
model. Below is a list of features of an ancient society. For each, decide whether it is also \
true of the Bible's world, by this rule:

{rule}

Features:
{features}

Answer with exactly one line per feature, in the order given, and nothing else:
CODE | yes, no or unclear | a few words of basis"""


def settings(cfg: dict) -> dict:
    return cfg["lab"]["dale_checklist"]["bible_world"]


def items() -> dict[str, str]:
    """The 131 positive items' lines, then the planted ones."""
    real = {i: coding.FEATURE[i] for i in coding.ADDED}
    return {**real, **{k: v[0] for k, v in PLANTED.items()}}


def batches(cfg: dict) -> list[list[str]]:
    s = settings(cfg)
    ids = list(items())
    random.Random(s["seed"]).shuffle(ids)
    return [ids[k : k + s["batch"]] for k in range(0, len(ids), s["batch"])]


def jobs(cfg: dict) -> dict:
    feats = items()
    rows = []
    for b, group in enumerate(batches(cfg), 1):
        listed = "\n".join(f"F{n:02d}. {feats[i]}" for n, i in enumerate(group, 1))
        rows.append({"id": f"bw|b{b:02d}", "items": group,
                     "prompt": PROMPT.format(rule=RULE, features=listed)})  # fmt: skip
    sizes = {}
    for m in settings(cfg)["models"]:
        path = out(FOLDER / f"jobs_{m}.jsonl")
        path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
        out(FOLDER / f"answers_{m}.jsonl").touch()
        sizes[m] = {"questions": len(rows), "path": str(path)}
    return {"label": SIMULATED + " (prepared)", "files": sizes,
            "items": len(feats), "planted": len(PLANTED)}  # fmt: skip


_LINE = re.compile(r"^\W*F(\d{1,3})\W*\|\s*\**(yes|no|unclear)\**\s*(?:\|.*)?$", re.I)


def parse(reply: str | None, n: int) -> list[str] | None:
    got: dict[int, str] = {}
    for ln in (reply or "").splitlines():
        m = _LINE.match(ln.strip())
        if not m:
            continue
        k, v = int(m.group(1)), m.group(2).lower()
        if k in got and got[k] != v:
            return None
        got.setdefault(k, v)
    if sorted(got) != list(range(1, n + 1)):
        return None
    return [got[k] for k in range(1, n + 1)]


def read(model: str) -> dict:
    """Codes by item id from the model's answers file; unreadable replies logged with their raw
    text (``logs/lab/bibleworld_unparsed_<model>.jsonl``) and never counted. The run script moves
    them aside (``logs/lab/aside_unreadable.py``) and asks again."""
    js = {}
    for ln in (FOLDER / f"jobs_{model}.jsonl").read_text().splitlines():
        if ln.strip():
            j = json.loads(ln)
            js[j["id"]] = j
    codes, bad, done = {}, {}, set()
    f = FOLDER / f"answers_{model}.jsonl"
    for ln in f.read_text().splitlines() if f.exists() else []:
        if not ln.strip():
            continue
        r = json.loads(ln)
        j = js.get(r["id"])
        if j is None:
            continue
        p = parse(r.get("reply"), len(j["items"]))
        if p is None:
            bad[r["id"]] = r.get("reply")
            continue
        done.add(r["id"])
        codes.update(dict(zip(j["items"], p, strict=True)))
    unread = sorted(set(bad) - done)
    if unread:
        out(LOGS / f"bibleworld_unparsed_{model}.jsonl").write_text(
            "".join(json.dumps({"id": i, "reply": bad[i]}) + "\n" for i in unread))  # fmt: skip
    return {"codes": codes, "open": sorted(set(js) - done - set(bad)), "unreadable": unread}


def kappa(a: list[str], b: list[str]) -> float | None:
    """Cohen's kappa for two codings of the same units, any number of classes."""
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    cats = set(a) | set(b)
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return round((po - pe) / (1 - pe), 3)


def pair(a: dict[str, str], b: dict[str, str], ids: list[str]) -> dict:
    x, y = [a[i] for i in ids], [b[i] for i in ids]
    xb, yb = [v == "yes" for v in x], [v == "yes" for v in y]
    return {"units": len(ids), "agree_three_way": sum(p == q for p, q in zip(x, y, strict=True)),
            "kappa_three_way": kappa(x, y),
            "agree_yes_vs_not": sum(p == q for p, q in zip(xb, yb, strict=True)),
            "kappa_yes_vs_not": kappa([str(v) for v in xb], [str(v) for v in yb]),
            "cross_table": {f"{p}|{q}": sum(u == p and v == q for u, v in zip(x, y, strict=True))
                            for p in VALUES for q in VALUES}}  # fmt: skip


def rows_under(coded: dict[str, str], cfg: dict) -> dict:
    """BOM-112's two near_east rows, with the near_east field replaced by ``coded``."""
    k = dc.keyed(cfg)
    its = []
    for i in k["items"]:
        if i["appendix"] == "A" and i["id"] in coded:
            its.append({**i, "near_east": coded[i["id"]]})
        else:
            its.append(i)
    alt = dc.alternatives(its, cfg)
    keep = ("drop_near_east", "drop_either_or_unclear")
    return {r: {f: alt[r][f] for f in ("n_positive", "log10_probability_fiction",
                                       "probability_fiction", "verdict")}
            for r in keep}  # fmt: skip


def score(cfg: dict) -> dict:
    s = settings(cfg)
    first = {i: v["near_east"] for i, v in coding.ADDED.items()}
    real = list(coding.ADDED)
    got, state = {}, {}
    for m in s["models"]:
        r = read(m)
        state[m] = {"answered_items": len(r["codes"]), "open": r["open"],
                    "unreadable": r["unreadable"]}  # fmt: skip
        if r["open"] or r["unreadable"] or any(i not in r["codes"] for i in items()):
            return {"refused": "answers open or unreadable; nothing scored", "state": state}
        got[m] = r["codes"]
    planted = {m: {"right": sum(got[m][p] == v[1] for p, v in PLANTED.items()),
                   "of": len(PLANTED), "bar": s["planted_bar"],
                   "passed": sum(got[m][p] == v[1] for p, v in PLANTED.items())
                   >= s["planted_bar"]} for m in s["models"]}  # fmt: skip
    codings = {
        "first (agent, 2026-11-21, Claude Fable 5.2, from memory)": first,
        **{f"{m} (2026-12-04)": {i: got[m][i] for i in real} for m in s["models"]},
    }
    counts = {name: {v: sum(c[i] == v for i in real) for v in VALUES}
              for name, c in codings.items()}  # fmt: skip
    names = list(codings)
    pairs = {f"{a} vs {b}": pair(codings[a], codings[b], real)
             for n, a in enumerate(names) for b in names[n + 1 :]}  # fmt: skip
    all3 = {i: "yes" if all(c[i] == "yes" for c in codings.values()) else "no" for i in real}
    any3 = {i: "yes" if any(c[i] == "yes" for c in codings.values()) else "no" for i in real}
    rows = {name: rows_under(c, cfg) for name, c in codings.items()}
    rows["only items all three call yes dropped"] = rows_under(all3, cfg)
    rows["items any of the three calls yes dropped"] = rows_under(any3, cfg)
    return {"label": SIMULATED + "; the first coding is the agent's own, from memory",
            "rule": RULE, "planted": planted, "counts": counts, "agreement": pairs,
            "kappa_read": {"good": s["kappa_good"], "soft": s["kappa_soft"]},
            "rows": rows, "codes": {i: {n: c[i] for n, c in codings.items()} for i in real},
            "state": state}  # fmt: skip


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["jobs", "score"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "jobs":
        print(json.dumps(jobs(cfg), indent=1))
        return 0
    res = score(cfg)
    if "refused" in res:
        print(json.dumps(res, indent=1))
        return 1
    out(OUT).write_text(json.dumps({**res, **config.stamp()}, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("planted", "counts")}, indent=1), "->", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
