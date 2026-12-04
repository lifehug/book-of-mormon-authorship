"""BOM-137: how each anachronism of BOM-134 and BOM-136 is used in its passage.

BOM-134 and BOM-136 counted every item coded NOT_ATTESTED_THERE_THEN however the passage used it:
the vineyard of an allegory counted as a vineyard, *Pistis Sophia*'s heavens as things, and the
notes printed among Elton's Hesiod and Hone's apocrypha as the ancient text. This asks one more
question of only those items, one question per passage (**simulated judging by an AI model**,
``lab.judge``): for each item, the first use that applies of NOTE, QUOTED, VISION, FIGURE, NAME,
THING. The rates are recomputed on the same passages and words as the two waves: things the
story's people have (main), with names, and the text's own words (notes out).

A known-answer check comes first: 48 composed items in 12 made-up passages, 8 per use
(``check_items.json`` in the card folder), and a second model's agreement on real passages. Card:
``data/private/lab/owner/2026-12-01-anachronism-use/card.md``. Jobs and answers quote text and stay
in the card folder; public files hold names, counts and short item names.

Usage::

    python -m lab.anachronism_use jobs     # check, agreement and main jobs (private); sizes
    python -m lab.anachronism_use check    # the check and the agreement -> .../check.json
    python -m lab.anachronism_use score    # check, then the rates -> .../result.json
    python -m lab.anachronism_use parts    # the book's rates by part -> .../parts.json
"""

from __future__ import annotations

import argparse
import json
import random
import re
from collections import Counter
from collections.abc import Iterator
from contextlib import contextmanager

from lab import ancient_anachronisms as a1
from lab import ancient_anachronisms2 as a2
from lab.paths import LOGS, NOTES, REGISTRY, out
from metadata import config

CARD = NOTES / "owner" / "2026-12-01-anachronism-use"
OUT = REGISTRY / "setting" / "anachronism_use"
SIMULATED = "SIMULATED JUDGING BY AN AI MODEL (lab.judge; BOM-137). "
FILES = {  # stage -> (jobs, answers) in the card folder
    "check": ("jobs_check.jsonl", "answers_check.jsonl"),
    "agree": ("jobs_agree.jsonl", "answers_agree.jsonl"),
    "main": ("jobs_main.jsonl", "answers_main.jsonl"),
}
MEANING = {
    "NOTE": "the item is in an editor's or translator's note, introduction or heading printed "
    "with the text, not in the text itself",
    "QUOTED": "the item is in words the text quotes or cites from another book",
    "VISION": "the item is in a prophecy, vision or dream, in heaven or the unseen world, or in "
    "teaching about them",
    "FIGURE": "the item is in a metaphor, simile, parable, allegory or proverb; the thing itself "
    "is not there",
    "NAME": "the item is a proper name of a person, people or place, used only as a name",
    "THING": "the story's own people have, use, make or meet the thing in the story's own present",
}
_PASSAGE = re.compile(r"Passage: \.\.\.(.*?)\.\.\.\n\nItems listed", re.S)
_SETTING = re.compile(r"claims this setting \(its own region and period\): (.*?)\.\n", re.S)


def settings(cfg: dict) -> dict:
    return cfg["lab"]["anachronism_use"]


# ------------------------------------------------------------------------------ the two waves


@contextmanager
def wave(name: str) -> Iterator[None]:
    """Point BOM-134's readers at one wave's card folder (wave 1 is BOM-134's own)."""
    if name == "w2":
        with a2.here():
            yield
    else:
        yield


def wave_settings(cfg: dict, name: str) -> dict:
    return a1.settings(a2.merged(cfg) if name == "w2" else cfg)


def wave_answers(name: str) -> tuple[dict, dict]:
    """(list stage, code stage) of one wave's main run, as BOM-134 reads them."""
    with wave(name):
        lst = a1.read_stage("list", lambda reply, job: a1.parse_list(reply))
        code = a1.read_stage("code", a1.code_parser)
    if any(r["open"] or r["unreadable"] for r in (lst, code)):
        raise SystemExit(f"wave {name}: answers open or unreadable; score that wave first")
    return lst, code


def anachronisms(name: str) -> list[dict]:
    """One row per own-text main passage with at least one item coded NOT_ATTESTED_THERE_THEN:
    the passage, its setting, and those items (with their place in the coding and their kind)."""
    _lst, code = wave_answers(name)
    rows = []
    for pid, cs in code["answers"].items():
        if not pid.startswith("main|"):
            continue
        job = code["jobs"][pid]
        hits = [(k, it, c["kind"]) for k, (it, c) in enumerate(zip(job["items"], cs, strict=True))
                if c["code"] == a1.ANACH]  # fmt: skip
        if not hits:
            continue
        p, s = _PASSAGE.search(job["prompt"]), _SETTING.search(job["prompt"])
        if not p or not s:
            raise SystemExit(f"{pid}: passage or setting not found in the coding prompt")
        rows.append({"id": f"use|{name}|{pid}", "wave": name, "pid": pid, "text": job["text"],
                     "setting": s.group(1), "passage": p.group(1),
                     "items": [h[1] for h in hits], "at": [h[0] for h in hits],
                     "kinds": [h[2] for h in hits]})  # fmt: skip
    return rows


# ------------------------------------------------------------------------------ the question


def prompt(setting: str, passage: str, items: list[str], uses: list[str]) -> str:
    listed = "\n".join(f"{i + 1}. {x}" for i, x in enumerate(items))
    defs = "\n".join(f"{u} = {MEANING[u]};" for u in uses)
    return (
        SIMULATED + "A book claims this setting (its own region and period): "
        f"{setting}.\n\nPassage: ...{passage}...\n\nItems from the passage:\n{listed}\n\n"
        "For each item, say how the passage uses it. Give the FIRST of these that applies, in "
        f"this order:\n{defs}\n"
        'Reply with one line of JSON only: {"uses": [{"n": 1, "use": "..."}, ...]} with one '
        "entry for every item, in order."
    )


def parse(reply: str | None, n: int, uses: list[str]) -> list[str] | None:
    """One use per item, in order; None unless all ``n`` are readable."""
    r = a1._json(reply)
    if r is None or not isinstance(r.get("uses"), list):
        return None
    got: dict[int, str] = {}
    for e in r["uses"]:
        if not isinstance(e, dict):
            return None
        try:
            i = int(e.get("n"))
        except (TypeError, ValueError):
            return None
        u = str(e.get("use", "")).strip().upper()
        if u not in uses:
            return None
        got[i] = u
    if sorted(got) != list(range(1, n + 1)):
        return None
    return [got[i] for i in range(1, n + 1)]


def _load(path) -> list[dict]:
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()] if path.exists() \
        else []  # fmt: skip


def read(stage: str, uses: list[str]) -> dict:
    """Answers of one stage by id; open and unreadable apart (unreadable logged with raw text)."""
    jp, ap = (CARD / f for f in FILES[stage])
    jobs = {j["id"]: j for j in _load(jp)}
    got, bad = {}, {}
    for r in _load(ap):
        if r["id"] not in jobs:
            continue
        p = parse(r.get("reply"), len(jobs[r["id"]]["items"]), uses)
        (bad if p is None else got)[r["id"]] = r.get("reply") if p is None else p
    unread = sorted(set(bad) - set(got))
    if unread:
        out(LOGS / f"anachronism_use_unparsed_{stage}.jsonl").write_text(
            "".join(
                json.dumps({"id": i, "reply": bad[i]}, ensure_ascii=False) + "\n" for i in unread
            )
        )
    left = [i for i in jobs if i not in got and i not in bad]
    return {"jobs": jobs, "answers": got, "open": left, "unreadable": unread}


def state(r: dict) -> dict:
    return {"jobs": len(r["jobs"]), "answered": len(r["answers"]), "open": len(r["open"]),
            "unreadable": len(r["unreadable"])}  # fmt: skip


# ------------------------------------------------------------------------------ jobs


def check_items() -> dict:
    return json.loads((CARD / "check_items.json").read_text())


def make_jobs(cfg: dict) -> dict:
    s = settings(cfg)
    uses = s["uses"]
    ci = check_items()
    check = [{"id": p["id"], "items": [x[0] for x in p["items"]],
              "prompt": prompt(ci["setting"], p["text"], [x[0] for x in p["items"]], uses)}
             for p in ci["passages"]]  # fmt: skip
    main = []
    for w in ("w1", "w2"):
        for r in anachronisms(w):
            main.append(
                {
                    "id": r["id"],
                    "text": r["text"],
                    "items": r["items"],
                    "prompt": prompt(r["setting"], r["passage"], r["items"], uses),
                }
            )
    order = sorted(main, key=lambda j: j["id"])
    random.Random(s["agreement_seed"]).shuffle(order)
    agree, n = [], 0
    for j in order:
        if n >= s["agreement_items"]:
            break
        agree.append({**j, "id": j["id"] + "#2"})
        n += len(j["items"])
    sizes = {}
    for stage, rows in (("check", check), ("agree", agree), ("main", main)):
        path = out(CARD / FILES[stage][0])
        path.write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in rows))
        sizes[stage] = {"questions": len(rows), "items": sum(len(j["items"]) for j in rows)}
    by_text = Counter(j["text"] for j in main)
    return {"label": SIMULATED.strip(), "sizes": sizes, "main_passages_by_text": dict(by_text)}


# ------------------------------------------------------------------------------ check


def run_check(cfg: dict) -> dict:
    s = settings(cfg)
    uses = s["uses"]
    chk, agr, main = read("check", uses), read("agree", uses), read("main", uses)
    st = {"check": state(chk), "agree": state(agr)}
    if chk["open"] or chk["unreadable"]:
        return {"state": "open", "answers": st}
    key = {p["id"]: [x[1] for x in p["items"]] for p in check_items()["passages"]}
    right, of = Counter(), Counter()
    misses = []
    for pid, truth in key.items():
        for k, (t, g) in enumerate(zip(truth, chk["answers"][pid], strict=True)):
            of[t] += 1
            right[t] += t == g
            if t != g:
                misses.append({"item": f"{pid}#{k + 1}", "key": t, "answer": g})
    total = sum(right.values())
    per_use = {u: [right[u], of[u]] for u in uses}
    a, b = [], []
    for jid, second in agr["answers"].items():
        first = main["answers"].get(jid[: -len("#2")])
        if first is not None:
            a += first
            b += second
    k = a1.kappa(a, b)
    items_ok = total >= s["check_bar"] and all(r >= s["check_bar_per_use"] for r, _ in
                                               per_use.values())  # fmt: skip
    agree_done = not agr["open"] and not agr["unreadable"] and len(a) >= s["agreement_items"]
    passed = bool(items_ok and agree_done and k is not None and k >= s["kappa_bar"])
    return {"label": SIMULATED.strip(), "answers": st, "right": total, "of": sum(of.values()),
            "per_use": per_use, "misses": misses, "bar": s["check_bar"],
            "bar_per_use": s["check_bar_per_use"], "items_passed": items_ok,
            "agreement": {"items": len(a), "kappa": None if k is None else round(k, 4),
                          "bar": s["kappa_bar"], "complete": agree_done},
            "passed": passed}  # fmt: skip


# ------------------------------------------------------------------------------ rates


def boot(per: list[int], size: int, n: int, seed: str) -> list[float] | None:
    return a1.boot([(k, size) for k in per], size * len(per), n, seed)


def rates(cfg: dict) -> dict:
    """Per text: the anachronisms by use and kind, and the three rates, on the waves' own
    passages and words (every own-text passage counts its words, as in BOM-134)."""
    s = settings(cfg)
    main = read("main", s["uses"])
    if main["open"] or main["unreadable"]:
        return {"refused": "answers still open or unreadable; nothing scored",
                "answers": state(main)}  # fmt: skip
    res = {}
    for w in ("w1", "w2"):
        ws = wave_settings(cfg, w)
        size, cap = ws["passage_words"], ws["max_items_public"]
        lst, _code = wave_answers(w)
        kinds = {r["id"]: r["kinds"] for r in anachronisms(w)}
        rows: dict[str, dict] = {}
        for pid, job in lst["jobs"].items():
            if not pid.startswith("main|") or not lst["answers"][pid]["own_text"]:
                continue
            name = job["text"]
            row = rows.setdefault(name, {"per": {r: [] for r in s["rates"]}, "uses": Counter(),
                                         "items": Counter(), "kind": Counter()})  # fmt: skip
            jid = f"use|{w}|{pid}"
            j, got = main["jobs"].get(jid), main["answers"].get(jid)
            counts = Counter()
            if j is not None:
                for it, u, kd in zip(j["items"], got, kinds[jid], strict=True):
                    counts[u] += 1
                    row["kind"][(kd, u)] += 1
                    row["uses"][u] += 1
                    row["items"][(" ".join(it.lower().split()[:cap]), u)] += 1
            for r, us in s["rates"].items():
                row["per"][r].append(sum(counts[u] for u in us))
        for name, row in rows.items():
            n = len(next(iter(row["per"].values())))
            words = n * size
            res[name] = {
                "wave": w, "group": ws["texts"][name]["group"], "passages_scored": n,
                "words_scored": words, "uses": dict(row["uses"]),
                "uses_by_kind": {kd: {u: c for (k2, u), c in row["kind"].items() if k2 == kd}
                                 for kd in sorted({k2 for k2, _ in row["kind"]})},
                "things_by_kind_per_10k": {
                    kd: round(sum(c for (k2, u), c in row["kind"].items()
                                  if k2 == kd and u in s["rates"]["things"]) * 1e4 / words, 2)
                    for kd in sorted({k2 for k2, _ in row["kind"]})},
                "per_10k": {r: round(sum(v) * 1e4 / words, 2) for r, v in row["per"].items()},
                "ci95_per_10k": {r: boot(v, size, s["bootstrap"], f"{name}-{r}")
                                 for r, v in row["per"].items()},
                "top_items": [{"item": it, "use": u, "n": c}
                              for (it, u), c in row["items"].most_common(15)],
            }  # fmt: skip
    return {"answers": state(main), "texts": res}


def word_books() -> list[str]:
    """The book (1 Nephi, ...) of every whitespace word of ``bom_text(False)``, the text BOM-134
    cut into its passages, in the same order."""
    from lab.numbers import EDITION, LABELS

    labels = {r["seq"] for r in map(json.loads, LABELS.read_text().splitlines())}
    books: list[str] = []
    for r in map(json.loads, EDITION.read_text().splitlines()):
        if r["kind"] == "body" and r["seq"] in labels:
            books += [r["book"]] * len(r["text"].split())
    return books


def part_of(i: int, size: int, books: list[str], parts: dict[str, list[str]]) -> str:
    """The part holding most of window ``i``'s words (a tie goes to the earlier part)."""
    where = {b: p for p, bs in parts.items() for b in bs}
    got = Counter(where[b] for b in books[i * size : (i + 1) * size])
    return max(parts, key=lambda p: got[p])


def part_rates(cfg: dict) -> dict:
    """The book's three rates by part, on BOM-134's own passages and words (counting only)."""
    from lab.numbers import bom_text

    s = settings(cfg)
    main = read("main", s["uses"])
    if main["open"] or main["unreadable"]:
        return {"refused": "answers still open or unreadable; nothing scored",
                "answers": state(main)}  # fmt: skip
    ws = wave_settings(cfg, "w1")
    size = ws["passage_words"]
    lst, _code = wave_answers("w1")
    text = bom_text(False)
    grid = a1.windows(text, size)
    books = word_books()
    if len(books) != len(text.split()):
        raise SystemExit("the book's words and their books are out of step")
    parts = s["parts"]
    per: dict[str, dict[str, list[int]]] = {p: {r: [] for r in s["rates"]} for p in parts}
    mixed = Counter()
    for pid, job in lst["jobs"].items():
        if not pid.startswith("main|book_of_mormon|") or not lst["answers"][pid]["own_text"]:
            continue
        i = int(pid.rsplit("|", 1)[1])
        if grid[i] != job["passage"]:
            raise SystemExit(f"{pid}: the passage is not window {i} of the book's text")
        part = part_of(i, size, books, parts)
        held = set(books[i * size : (i + 1) * size])
        mixed[part] += sum(bool(held & set(bs)) for bs in parts.values()) > 1
        jid = f"use|w1|{pid}"
        counts = Counter(main["answers"].get(jid, []))
        for r, us in s["rates"].items():
            per[part][r].append(sum(counts[u] for u in us))
    res = {}
    for part, rows in per.items():
        n = len(rows["things"])
        words = n * size
        res[part] = {
            "books": parts[part], "passages_scored": n, "words_scored": words,
            "passages_across_two_parts": mixed[part],
            "count": {r: sum(v) for r, v in rows.items()},
            "per_10k": {r: round(sum(v) * 1e4 / words, 2) if n else None
                        for r, v in rows.items()},
            "ci95_per_10k": {r: boot(v, size, s["bootstrap"], f"book_of_mormon-{part}-{r}")
                             for r, v in rows.items()},
        }  # fmt: skip
    return {"label": SIMULATED.strip() + "; counting from the scored answers, no new judging",
            "answers": state(main), "passage_words": size, "parts": res,
            "whole_book": {r: sum(x["count"][r] for x in res.values())
                           for r in s["rates"]}}  # fmt: skip


def compare(texts: dict, cfg: dict) -> dict:
    out_ = {}
    for r in settings(cfg)["rates"]:
        groups: dict[str, dict] = {}
        for n, t in texts.items():
            groups.setdefault(t["group"], {})[n] = t["per_10k"][r]
        book = texts.get("book_of_mormon", {}).get("per_10k", {}).get(r)
        out_[r] = {
            "groups": {g: {"texts": dict(sorted(v.items(), key=lambda kv: kv[1])),
                           "range": [min(v.values()), max(v.values())]}
                       for g, v in groups.items()},
            "book": book,
            "book_above": {g: sum(book > x for x in v.values()) for g, v in groups.items()
                           if g != "book"},
            "of": {g: len(v) for g, v in groups.items() if g != "book"},
        }  # fmt: skip
    return out_


def score(cfg: dict) -> dict:
    chk = run_check(cfg)
    if chk.get("state") == "open":
        return {"refused": "the check has open answers", "check": chk}
    res = rates(cfg)
    if "refused" in res:
        return {**res, "check": chk}
    label = SIMULATED.strip() + ("" if chk["passed"] else
                                 "; the check missed: reported, not scored")  # fmt: skip
    return {
        "label": label,
        "check": chk,
        "answers": res["answers"],
        "texts": res["texts"],
        "comparison": compare(res["texts"], cfg),
    }


def write(path, res: dict) -> None:
    out(path).write_text(json.dumps(a1._stamp(res), indent=1, ensure_ascii=False) + "\n")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["jobs", "check", "score", "parts"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "jobs":
        res = make_jobs(cfg)
        write(OUT / "jobs.json", res)
        print(json.dumps(res["sizes"], indent=1))
    elif a.cmd == "parts":
        res = part_rates(cfg)
        if "refused" in res:
            print("refused:", res["refused"])
            return 1
        write(OUT / "parts.json", res)
        for p, r in res["parts"].items():
            print(p, r["passages_scored"], r["count"], r["per_10k"], r["ci95_per_10k"])
    elif a.cmd == "check":
        res = run_check(cfg)
        write(OUT / "check.json", res)
        print(json.dumps({k: v for k, v in res.items() if k != "misses"}, indent=1))
        return 0 if res.get("passed") else 1
    else:
        res = score(cfg)
        if "refused" in res:
            print("refused:", res["refused"])
            return 1
        write(OUT / "result.json", res)
        for r, c in res["comparison"].items():
            print(r, "book", c["book"], "above", c["book_above"], "of", c["of"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
