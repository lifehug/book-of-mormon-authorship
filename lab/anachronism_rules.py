"""BOM-137 follow-ups: the translation-word rule, and the book against a second setting.

Two questions BOM-137 left open, each **simulated judging by an AI model** (``lab.judge``):

1. **Translation words** (card ``data/private/lab/owner/2026-12-04-translation-words/card.md``).
   One stated rule, applied to every text alike: a word in a translation may stand for a native
   thing it resembles (the owner's examples: "horse" for another animal, "sword" for a
   macuahuitl). For every item BOM-137 coded THING, in every text, one question per passage: is
   there a well-attested thing in the claimed setting and period that this word could plausibly
   name? Things answered NO are what is left. Rates before (BOM-137's things) and after, on the
   same passages and words. A known-answer check of 48 composed items (24 YES, 24 NO) and a second
   model's agreement on about 100 real items come first.
2. **A second setting** (card ``data/private/lab/owner/2026-12-04-heartland-setting/card.md``).
   The book's own-text items of BOM-134 re-coded with BOM-134's coding prompt, the setting changed
   to eastern North America (the "heartland" or Great Lakes setting some believers hold), same
   period; then BOM-137's use question on the new anachronisms. The book's rates under both
   settings. The check: 16 composed items coded under both settings, half of whose answers change
   with the setting.

3. **A second reading** (card ``data/private/lab/owner/2026-12-04-anachronism-reread/card.md``, A).
   The same 140 passages coded again with BOM-134's prompt and the Mesoamerican setting, word for
   word, then the use question: how much of the heartland change is the model reading twice.
4. **The translation-word rule under the heartland setting** (same card, B): ``words_prompt``
   unchanged, on the heartland reading's THING items, with a 16-item heartland check and a second
   model's agreement.

Jobs and answers quote text and stay in the card folders; public files hold names, counts and short
item names (``data/lab/setting/anachronism_rules/``).

Usage::

    python -m lab.anachronism_rules words-jobs     # translation words: check, agreement, main jobs
    python -m lab.anachronism_rules words-score    # check, then rates -> .../translation_words.json
    python -m lab.anachronism_rules setting-jobs   # second setting: check and coding jobs
    python -m lab.anachronism_rules setting-uses   # use jobs for the new anachronisms
    python -m lab.anachronism_rules setting-score  # check, then rates -> .../second_setting.json
    python -m lab.anachronism_rules reread-jobs    # second reading, Mesoamerica: coding jobs
    python -m lab.anachronism_rules reread-uses    # use jobs for the repeat's anachronisms
    python -m lab.anachronism_rules reread-score   # three readings side by side -> .../reread.json
    python -m lab.anachronism_rules hlwords-jobs   # heartland rule: check, agreement, main jobs
    python -m lab.anachronism_rules hlwords-score  # check, then rates -> .../heartland_words.json
"""

from __future__ import annotations

import argparse
import json
import random
from collections import Counter

from lab import anachronism_use as au
from lab import ancient_anachronisms as a1
from lab.paths import LOGS, NOTES, REGISTRY, out
from metadata import config

OUT = REGISTRY / "setting" / "anachronism_rules"
WORDS = NOTES / "owner" / "2026-12-04-translation-words"
SETTING = NOTES / "owner" / "2026-12-04-heartland-setting"
REREAD = NOTES / "owner" / "2026-12-04-anachronism-reread"
SIM_WORDS = "SIMULATED JUDGING BY AN AI MODEL (lab.judge; BOM-137 translation words). "
ANSWERS = ("YES", "NO")
BOOK = "book_of_mormon"


def settings(cfg: dict) -> dict:
    return cfg["lab"]["anachronism_rules"]


def _load(path) -> list[dict]:
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()] if path.exists() \
        else []  # fmt: skip


def _write(path, rows: list[dict]) -> dict:
    out(path).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in rows))
    return {"questions": len(rows), "items": sum(len(j["items"]) for j in rows)}


def read(folder, stage: str, parse, log: str) -> dict:
    """Answers of one stage by id; open and unreadable apart. An unreadable reply is logged with
    its raw text (``logs/lab/<log>_unparsed_<stage>.jsonl``) and never counted."""
    jobs = {j["id"]: j for j in _load(folder / f"jobs_{stage}.jsonl")}
    got, bad = {}, {}
    for r in _load(folder / f"answers_{stage}.jsonl"):
        if r["id"] not in jobs:
            continue
        p = parse(r.get("reply"), jobs[r["id"]])
        if p is None:
            bad[r["id"]] = r.get("reply")
        else:
            got[r["id"]] = p
    unread = sorted(set(bad) - set(got))
    if unread:
        out(LOGS / f"{log}_unparsed_{stage}.jsonl").write_text(
            "".join(
                json.dumps({"id": i, "reply": bad[i]}, ensure_ascii=False) + "\n" for i in unread
            )
        )
    left = [i for i in jobs if i not in got and i not in bad]
    return {"jobs": jobs, "answers": got, "open": left, "unreadable": unread}


def state(r: dict) -> dict:
    return au.state(r)


def _stamp(res: dict) -> dict:
    return {**res, **config.stamp()}


def write(name: str, res: dict) -> None:
    out(OUT / name).write_text(json.dumps(_stamp(res), indent=1, ensure_ascii=False) + "\n")


# ============================================================================ 1. translation words


def words_prompt(setting: str, passage: str, items: list[str]) -> str:
    listed = "\n".join(f"{i + 1}. {x}" for i, x in enumerate(items))
    return (
        SIM_WORDS + "A book claims this setting (its own region and period): "
        f"{setting}.\n\nPassage: ...{passage}...\n\nItems from the passage:\n{listed}\n\n"
        "Each item has been judged not attested in that place at that time. Apply one rule, the "
        "same for every book: a word in a translation may stand for a native thing it resembles "
        "(for example, 'horse' for another animal, 'sword' for a macuahuitl, the obsidian-edged "
        "club of Mesoamerica).\n"
        "For each item, as the passage uses it, answer: is there a well-attested thing (by "
        "archaeology or contemporary record) in that place at that time that this word could "
        "plausibly name?\n"
        "YES = there is; name it in a few words;\n"
        "NO = there is not: nothing attested there and then resembles it closely enough in form "
        "or use for this word to name it.\n"
        'Reply with one line of JSON only: {"answers": [{"n": 1, "answer": "YES|NO", '
        '"native": "the native thing, or null"}, ...]} with one entry for every item, in order.'
    )


def words_parse(reply: str | None, n: int) -> list[dict] | None:
    """One {"answer", "native"} per item, in order; None unless all ``n`` are readable."""
    r = a1._json(reply)
    if r is None or not isinstance(r.get("answers"), list):
        return None
    got: dict[int, dict] = {}
    for e in r["answers"]:
        if not isinstance(e, dict):
            return None
        try:
            i = int(e.get("n"))
        except (TypeError, ValueError):
            return None
        a = str(e.get("answer", "")).strip().upper()
        if a not in ANSWERS:
            return None
        nat = e.get("native")
        nat = None if nat in (None, "", "null", "None") else " ".join(str(nat).split())
        got[i] = {"answer": a, "native": nat if a == "YES" else None}
    if sorted(got) != list(range(1, n + 1)):
        return None
    return [got[i] for i in range(1, n + 1)]


def _wp(reply, job):
    return words_parse(reply, len(job["items"]))


def words_read(stage: str) -> dict:
    return read(WORDS, stage, _wp, "translation_words")


def things(cfg: dict) -> list[dict]:
    """One row per BOM-137 main passage with at least one item it coded THING: the passage, the
    setting, those items, their place among the passage's anachronisms and their kind."""
    uses = au.settings(cfg)["uses"]
    main = au.read("main", uses)
    if main["open"] or main["unreadable"]:
        raise SystemExit("BOM-137 answers open or unreadable")
    rows = []
    for w in ("w1", "w2"):
        for r in au.anachronisms(w):
            got = main["answers"][r["id"]]
            at = [k for k, u in enumerate(got) if u == "THING"]
            if not at:
                continue
            rows.append({"id": "tw|" + r["id"], "use_id": r["id"], "wave": w, "text": r["text"],
                         "setting": r["setting"], "passage": r["passage"],
                         "items": [r["items"][k] for k in at], "at": at,
                         "kinds": [r["kinds"][k] for k in at]})  # fmt: skip
    return rows


def words_check_items() -> dict:
    return json.loads((WORDS / "check_items.json").read_text())


def words_jobs(cfg: dict) -> dict:
    s = settings(cfg)["translation_words"]
    ci = words_check_items()
    check = [{"id": p["id"], "items": [x[0] for x in p["items"]],
              "prompt": words_prompt(p["setting"], p["text"], [x[0] for x in p["items"]])}
             for p in ci["passages"]]  # fmt: skip
    main = [{"id": r["id"], "text": r["text"], "items": r["items"],
             "prompt": words_prompt(r["setting"], r["passage"], r["items"])}
            for r in things(cfg)]  # fmt: skip
    order = sorted(main, key=lambda j: j["id"])
    random.Random(s["agreement_seed"]).shuffle(order)
    agree, n = [], 0
    for j in order:
        if n >= s["agreement_items"]:
            break
        agree.append({**j, "id": j["id"] + "#2"})
        n += len(j["items"])
    sizes = {st: _write(WORDS / f"jobs_{st}.jsonl", rows)
             for st, rows in (("check", check), ("agree", agree), ("main", main))}  # fmt: skip
    return {"label": SIM_WORDS.strip(), "sizes": sizes,
            "main_passages_by_text": dict(Counter(j["text"] for j in main))}  # fmt: skip


def words_check(cfg: dict) -> dict:
    s = settings(cfg)["translation_words"]
    chk, agr, main = words_read("check"), words_read("agree"), words_read("main")
    st = {"check": state(chk), "agree": state(agr)}
    if chk["open"] or chk["unreadable"]:
        return {"state": "open", "answers": st}
    right, of, misses = Counter(), Counter(), []
    for p in words_check_items()["passages"]:
        for (item, key), g in zip(p["items"], chk["answers"][p["id"]], strict=True):
            of[key] += 1
            right[key] += g["answer"] == key
            if g["answer"] != key:
                misses.append({"item": item, "key": key, "answer": g["answer"]})
    a, b = [], []
    for jid, second in agr["answers"].items():
        first = main["answers"].get(jid[: -len("#2")])
        if first is not None:
            a += [x["answer"] for x in first]
            b += [x["answer"] for x in second]
    k = a1.kappa(a, b)
    total = sum(right.values())
    per = {x: [right[x], of[x]] for x in ANSWERS}
    items_ok = total >= s["check_bar"] and all(r >= s["check_bar_per_answer"]
                                               for r, _ in per.values())  # fmt: skip
    agree_done = not agr["open"] and not agr["unreadable"] and len(a) >= s["agreement_items"]
    passed = bool(items_ok and agree_done and k is not None and k >= s["kappa_bar"])
    return {"label": SIM_WORDS.strip(), "answers": st, "right": total, "of": sum(of.values()),
            "per_answer": per, "misses": misses, "bar": s["check_bar"],
            "bar_per_answer": s["check_bar_per_answer"], "items_passed": items_ok,
            "agreement": {"items": len(a), "kappa": None if k is None else round(k, 4),
                          "observed": round(sum(x == y for x, y in zip(a, b, strict=True))
                                            / len(a), 4) if a else None,
                          "bar": s["kappa_bar"], "model": s["second_model"],
                          "complete": agree_done},
            "passed": passed}  # fmt: skip


def words_rates(cfg: dict) -> dict:
    """Per text: things before (BOM-137) and after the rule (answered NO), per 10,000 words on
    BOM-137's passages and words, by kind, with intervals and the top items."""
    s = settings(cfg)["translation_words"]
    main = words_read("main")
    if main["open"] or main["unreadable"]:
        return {"refused": "answers still open or unreadable; nothing scored",
                "answers": state(main)}  # fmt: skip
    rows = {r["use_id"]: r for r in things(cfg)}
    res = {}
    for w in ("w1", "w2"):
        ws = au.wave_settings(cfg, w)
        size, cap = ws["passage_words"], ws["max_items_public"]
        lst, _code = au.wave_answers(w)
        per: dict[str, dict] = {}
        for pid, job in lst["jobs"].items():
            if not pid.startswith("main|") or not lst["answers"][pid]["own_text"]:
                continue
            t = per.setdefault(job["text"], {"before": [], "after": [], "kind": Counter(),
                                             "items": Counter(), "native": Counter()})  # fmt: skip
            r = rows.get(f"use|{w}|{pid}")
            b = a = 0
            if r is not None:
                for it, kd, g in zip(r["items"], r["kinds"], main["answers"][r["id"]],
                                     strict=True):  # fmt: skip
                    b += 1
                    a += g["answer"] == "NO"
                    t["kind"][(kd, g["answer"])] += 1
                    short = " ".join(it.lower().split()[:cap])
                    t["items"][(short, g["answer"])] += 1
                    if g["native"]:
                        nat = " ".join(g["native"].lower().split()[: s["native_words_public"]])
                        t["native"][(short, nat)] += 1
            t["before"].append(b)
            t["after"].append(a)
        for name, t in per.items():
            n = len(t["before"])
            words = n * size
            res[name] = {
                "wave": w, "group": ws["texts"][name]["group"], "passages_scored": n,
                "words_scored": words,
                "things": {"before": sum(t["before"]), "after": sum(t["after"])},
                "per_10k": {"before": round(sum(t["before"]) * 1e4 / words, 2),
                            "after": round(sum(t["after"]) * 1e4 / words, 2)},
                "ci95_per_10k": {k: au.boot(t[k], size, s["bootstrap"], f"{name}-tw-{k}")
                                 for k in ("before", "after")},
                "by_kind": {f"{kd}:{ans}": c for (kd, ans), c in sorted(t["kind"].items())},
                "top_items": [{"item": it, "answer": ans, "n": c}
                              for (it, ans), c in t["items"].most_common(20)],
                "top_native": [{"item": it, "native": nat, "n": c}
                               for (it, nat), c in t["native"].most_common(15)],
            }  # fmt: skip
    return {"answers": state(main), "texts": res}


def place(texts: dict, key: str) -> dict:
    groups: dict[str, dict] = {}
    for n, t in texts.items():
        groups.setdefault(t["group"], {})[n] = t["per_10k"][key]
    book = texts.get(BOOK, {}).get("per_10k", {}).get(key)
    return {"groups": {g: {"texts": dict(sorted(v.items(), key=lambda kv: kv[1])),
                           "range": [min(v.values()), max(v.values())]}
                       for g, v in groups.items()},
            "book": book,
            "book_above": {g: sum(book > x for x in v.values()) for g, v in groups.items()
                           if g != "book"},
            "of": {g: len(v) for g, v in groups.items() if g != "book"}}  # fmt: skip


def words_score(cfg: dict) -> dict:
    chk = words_check(cfg)
    if chk.get("state") == "open":
        return {"refused": "the check has open answers", "check": chk}
    res = words_rates(cfg)
    if "refused" in res:
        return {**res, "check": chk}
    label = SIM_WORDS.strip() + ("" if chk["passed"] else "; the check missed: reported, "
                                 "not scored")  # fmt: skip
    return {
        "label": label,
        "check": chk,
        "answers": res["answers"],
        "texts": res["texts"],
        "comparison": {k: place(res["texts"], k) for k in ("before", "after")},
    }


# ============================================================================ 2. second setting


def setting_check_items() -> dict:
    return json.loads((SETTING / "check_items.json").read_text())


def _cp(reply, job):
    return a1.parse_code(reply, len(job["items"]))


def _up(reply, job):
    return au.parse(reply, len(job["items"]), job["uses"])


def setting_read(stage: str) -> dict:
    return read(SETTING, stage, _up if stage == "use" else _cp, "second_setting")


def book_passages() -> list[dict]:
    """The book's own-text main passages of BOM-134 with their listed items (wave 1)."""
    lst, _code = au.wave_answers("w1")
    rows = []
    for pid, job in lst["jobs"].items():
        got = lst["answers"][pid]
        if job["text"] != BOOK or not pid.startswith("main|") or not got["own_text"]:
            continue
        rows.append({"pid": pid, "passage": job["passage"], "items": got["items"]})
    return rows


def setting_jobs(cfg: dict) -> dict:
    s = settings(cfg)["second_setting"]
    first = a1.setting_of(cfg, BOOK)
    ci = setting_check_items()
    check = [{"id": f"{p['id']}|{w}", "items": [x[0] for x in p["items"]],
              "prompt": a1.code_prompt(first if w == "first" else s["setting"], p["text"],
                                       [x[0] for x in p["items"]])}
             for p in ci["passages"] for w in ("first", "second")]  # fmt: skip
    main = [{"id": "hl|" + r["pid"], "pid": r["pid"], "items": r["items"],
             "prompt": a1.code_prompt(s["setting"], r["passage"], r["items"])}
            for r in book_passages() if r["items"]]  # fmt: skip
    return {"label": a1.SIMULATED.strip() + " second setting",
            "sizes": {"check": _write(SETTING / "jobs_check.jsonl", check),
                      "code": _write(SETTING / "jobs_code.jsonl", main)}}  # fmt: skip


def setting_uses(cfg: dict) -> dict:
    """BOM-137's use question on every item coded an anachronism under the second setting."""
    s = settings(cfg)["second_setting"]
    code = setting_read("code")
    if code["open"] or code["unreadable"]:
        raise SystemExit("coding answers open or unreadable; run the coding first")
    uses = au.settings(cfg)["uses"]
    passages = {r["pid"]: r["passage"] for r in book_passages()}
    jobs = []
    for jid, cs in code["answers"].items():
        job = code["jobs"][jid]
        at = [k for k, c in enumerate(cs) if c["code"] == a1.ANACH]
        if not at:
            continue
        items = [job["items"][k] for k in at]
        jobs.append(
            {
                "id": "hluse|" + job["pid"],
                "pid": job["pid"],
                "items": items,
                "at": at,
                "uses": uses,
                "prompt": au.prompt(s["setting"], passages[job["pid"]], items, uses),
            }
        )
    return {"use": _write(SETTING / "jobs_use.jsonl", jobs)}


def setting_check(cfg: dict) -> dict:
    s = settings(cfg)["second_setting"]
    chk = setting_read("check")
    if chk["open"] or chk["unreadable"]:
        return {"state": "open", "answers": state(chk)}
    right = of = switched = switching = 0
    misses = []
    for p in setting_check_items()["passages"]:
        got = {w: chk["answers"][f"{p['id']}|{w}"] for w in ("first", "second")}
        for k, (item, key1, key2) in enumerate(p["items"]):
            g1, g2 = got["first"][k]["code"], got["second"][k]["code"]
            for key, g, w in ((key1, g1, "first"), (key2, g2, "second")):
                of += 1
                right += key == g
                if key != g:
                    misses.append({"item": item, "setting": w, "key": key, "answer": g})
            if key1 != key2:
                switching += 1
                switched += g1 == key1 and g2 == key2
    passed = right >= s["check_bar"] and switched >= s["switch_bar"]
    return {"label": a1.SIMULATED.strip() + " second setting", "answers": state(chk),
            "right": right, "of": of, "bar": s["check_bar"], "switched": switched,
            "switching": switching, "switch_bar": s["switch_bar"], "misses": misses,
            "passed": bool(passed)}  # fmt: skip


def setting_rates(cfg: dict) -> dict:
    """The book's rates per 10,000 words under both settings, on BOM-134's own passages and
    words: every anachronism (BOM-134's measure) and BOM-137's three use rates."""
    s = settings(cfg)
    code, use = setting_read("code"), setting_read("use")
    for name, r in (("code", code), ("use", use)):
        if not r["jobs"] or r["open"] or r["unreadable"]:
            return {"refused": f"{name} answers missing, open or unreadable",
                    "answers": {"code": state(code), "use": state(use)}}  # fmt: skip
    ur = au.settings(cfg)["rates"]
    _lst, code1 = au.wave_answers("w1")
    use1 = au.read("main", au.settings(cfg)["uses"])
    size = au.wave_settings(cfg, "w1")["passage_words"]
    cap = au.wave_settings(cfg, "w1")["max_items_public"]
    per = {w: {"all": [], **{r: [] for r in ur}} for w in ("first", "second")}
    codes = {"first": Counter(), "second": Counter()}
    moved = Counter()
    for row in book_passages():
        pid = row["pid"]
        c1 = code1["answers"].get(pid, []) if row["items"] else []
        c2 = code["answers"].get("hl|" + pid, []) if row["items"] else []
        u1 = use1["answers"].get(f"use|w1|{pid}", [])
        u2 = use["answers"].get(f"hluse|{pid}", [])
        for w, cs, us in (("first", c1, u1), ("second", c2, u2)):
            codes[w].update(c["code"] for c in cs)
            per[w]["all"].append(sum(c["code"] == a1.ANACH for c in cs))
            uc = Counter(us)
            for r, keep in ur.items():
                per[w][r].append(sum(uc[u] for u in keep))
        for it, x, y in zip(row["items"], c1, c2, strict=True):
            if x["code"] != y["code"]:
                moved[(" ".join(it.lower().split()[:cap]), x["code"], y["code"])] += 1
    n = len(per["first"]["all"])
    words = n * size
    out_ = {}
    for w in ("first", "second"):
        out_[w] = {
            "setting": a1.setting_of(cfg, BOOK) if w == "first" else s["second_setting"]["setting"],
            "codes": dict(codes[w]),
            "per_10k": {r: round(sum(v) * 1e4 / words, 2) for r, v in per[w].items()},
            "ci95_per_10k": {r: au.boot(v, size, s["second_setting"]["bootstrap"],
                                        f"book-{w}-{r}") for r, v in per[w].items()},
        }  # fmt: skip
    return {"answers": {"code": state(code), "use": state(use)}, "passages_scored": n,
            "words_scored": words, "settings": out_,
            "changed": [{"item": it, "first": a, "second": b, "n": c}
                        for (it, a, b), c in moved.most_common(40)],
            "changed_counts": {f"{a}->{b}": sum(c for (_, x, y), c in moved.items()
                                                 if (x, y) == (a, b))
                               for a, b in sorted({(x, y) for _, x, y in moved})}}  # fmt: skip


def setting_score(cfg: dict) -> dict:
    chk = setting_check(cfg)
    if chk.get("state") == "open":
        return {"refused": "the check has open answers", "check": chk}
    res = setting_rates(cfg)
    if "refused" in res:
        return {**res, "check": chk}
    label = (
        a1.SIMULATED.strip()
        + " second setting"
        + ("" if chk["passed"] else "; the check missed: reported, not scored")
    )
    return {"label": label, "check": chk, **res}


# ============================================================================ 3. second reading


def reread_read(stage: str) -> dict:
    return read(REREAD, stage, _up if stage == "rr_use" else _cp, "anachronism_reread")


def reread_jobs(cfg: dict) -> dict:
    """The book's 140 passages coded again: BOM-134's prompt and setting, word for word."""
    first = a1.setting_of(cfg, BOOK)
    rows = [{"id": "rr|" + r["pid"], "pid": r["pid"], "items": r["items"],
             "prompt": a1.code_prompt(first, r["passage"], r["items"])}
            for r in book_passages() if r["items"]]  # fmt: skip
    return {"label": a1.SIMULATED.strip() + " second reading", "setting": first,
            "code": _write(REREAD / "jobs_rr_code.jsonl", rows)}  # fmt: skip


def reread_uses(cfg: dict) -> dict:
    code = reread_read("rr_code")
    if code["open"] or code["unreadable"]:
        raise SystemExit("repeat coding answers open or unreadable; run the coding first")
    uses = au.settings(cfg)["uses"]
    first = a1.setting_of(cfg, BOOK)
    passages = {r["pid"]: r["passage"] for r in book_passages()}
    jobs = []
    for jid, cs in code["answers"].items():
        job = code["jobs"][jid]
        at = [k for k, c in enumerate(cs) if c["code"] == a1.ANACH]
        if at:
            items = [job["items"][k] for k in at]
            jobs.append({"id": "rruse|" + job["pid"], "pid": job["pid"], "items": items, "at": at,
                         "uses": uses, "prompt": au.prompt(first, passages[job["pid"]], items,
                                                           uses)})  # fmt: skip
    return {"use": _write(REREAD / "jobs_rr_use.jsonl", jobs)}


def paired_boot(a: list[int], b: list[int], size: int, n: int, seed: str) -> list[float]:
    """95% range of (sum b - sum a) per 10,000 words, resampling passages in pairs."""
    rng = random.Random(seed)
    m = len(a)
    vals = []
    for _ in range(n):
        idx = [rng.randrange(m) for _ in range(m)]
        vals.append(sum(b[i] - a[i] for i in idx) * 1e4 / (m * size))
    vals.sort()
    return [round(vals[int(0.025 * n)], 2), round(vals[min(n - 1, int(0.975 * n))], 2)]


def changes(x: list[str], y: list[str]) -> dict:
    moved = Counter((a, b) for a, b in zip(x, y, strict=True) if a != b)
    k = a1.kappa(x, y)
    return {"items": len(x), "changed": sum(moved.values()),
            "changed_share": round(sum(moved.values()) / len(x), 4) if x else None,
            "kappa": None if k is None else round(k, 4),
            "by_pair": {f"{a}->{b}": c for (a, b), c in sorted(moved.items())}}  # fmt: skip


def reread_score(cfg: dict) -> dict:
    """The book's three readings side by side: first (BOM-134/137), repeat (same setting),
    heartland (BOM-137 second setting); item changes, kappas and the setting's own part."""
    s = settings(cfg)["reread"]
    rr, rru = reread_read("rr_code"), reread_read("rr_use")
    hl, hlu = setting_read("code"), setting_read("use")
    for name, r in (("repeat coding", rr), ("repeat use", rru), ("heartland coding", hl),
                    ("heartland use", hlu)):  # fmt: skip
        if not r["jobs"] or r["open"] or r["unreadable"]:
            return {
                "refused": f"{name} answers missing, open or unreadable",
                "answers": {k: state(v) for k, v in (("rr_code", rr), ("rr_use", rru))},
            }
    ur = au.settings(cfg)["rates"]
    _lst, code1 = au.wave_answers("w1")
    use1 = au.read("main", au.settings(cfg)["uses"])
    ws = au.wave_settings(cfg, "w1")
    size = ws["passage_words"]
    names = ("first", "repeat", "heartland")
    per = {w: {"all": [], **{r: [] for r in ur}} for w in names}
    codes = {w: [] for w in names}
    named: dict[str, Counter] = {}
    for row in book_passages():
        pid = row["pid"]
        cs = {"first": code1["answers"][pid], "repeat": rr["answers"]["rr|" + pid],
              "heartland": hl["answers"]["hl|" + pid]}  # fmt: skip
        us = {"first": use1["answers"].get(f"use|w1|{pid}", []),
              "repeat": rru["answers"].get(f"rruse|{pid}", []),
              "heartland": hlu["answers"].get(f"hluse|{pid}", [])}  # fmt: skip
        for w in names:
            codes[w] += [c["code"] for c in cs[w]]
            per[w]["all"].append(sum(c["code"] == a1.ANACH for c in cs[w]))
            uc = Counter(us[w])
            for r, keep in ur.items():
                per[w][r].append(sum(uc[u] for u in keep))
        for k, it in enumerate(row["items"]):
            first_word = (it.lower().split() or [""])[0]
            if first_word in s["named_words"]:
                trio = "/".join(cs[w][k]["code"] for w in names)
                named.setdefault(first_word, Counter())[trio] += 1
    n = len(per["first"]["all"])
    words = n * size
    readings = {}
    for w in names:
        readings[w] = {
            "setting": a1.setting_of(cfg, BOOK) if w != "heartland"
            else settings(cfg)["second_setting"]["setting"],
            "codes": dict(Counter(codes[w])),
            "per_10k": {r: round(sum(v) * 1e4 / words, 2) for r, v in per[w].items()},
            "ci95_per_10k": {r: au.boot(v, size, s["bootstrap"], f"reread-{w}-{r}")
                             for r, v in per[w].items()},
        }  # fmt: skip
    pair = {
        "first_to_repeat": changes(codes["first"], codes["repeat"]),
        "first_to_heartland": changes(codes["first"], codes["heartland"]),
        "repeat_to_heartland": changes(codes["repeat"], codes["heartland"]),
    }
    fr, fh = pair["first_to_repeat"]["by_pair"], pair["first_to_heartland"]["by_pair"]
    setting_part = {k: fh.get(k, 0) - fr.get(k, 0) for k in sorted(set(fr) | set(fh))}
    diff = {}
    for r in per["first"]:
        diff[r] = {
            "repeat_minus_first": round((sum(per["repeat"][r]) - sum(per["first"][r])) * 1e4
                                        / words, 2),
            "repeat_minus_first_ci95": paired_boot(per["first"][r], per["repeat"][r], size,
                                                   s["bootstrap"], f"rf-{r}"),
            "heartland_minus_repeat": round((sum(per["heartland"][r]) - sum(per["repeat"][r]))
                                            * 1e4 / words, 2),
            "heartland_minus_repeat_ci95": paired_boot(per["repeat"][r], per["heartland"][r],
                                                       size, s["bootstrap"], f"hr-{r}"),
            "heartland_minus_first": round((sum(per["heartland"][r]) - sum(per["first"][r]))
                                           * 1e4 / words, 2),
        }  # fmt: skip
    return {
        "label": a1.SIMULATED.strip() + " second reading (same model, same prompt, same setting)",
        "answers": {"rr_code": state(rr), "rr_use": state(rru)},
        "passages_scored": n, "words_scored": words, "readings": readings, "pairs": pair,
        "setting_part_by_pair": setting_part, "rate_differences": diff,
        "named_words": {w: {"first/repeat/heartland": dict(c.most_common())}
                        for w, c in sorted(named.items())},
    }  # fmt: skip


# ============================================================================ 4. heartland words


def hw_read(stage: str) -> dict:
    return read(REREAD, stage, _wp, "heartland_words")


def hw_check_items() -> dict:
    return json.loads((REREAD / "check_items.json").read_text())


def hw_things(cfg: dict) -> list[dict]:
    """One row per book passage with items the heartland reading's use question coded THING."""
    hlu = setting_read("use")
    if not hlu["jobs"] or hlu["open"] or hlu["unreadable"]:
        raise SystemExit("heartland use answers missing, open or unreadable")
    setting = settings(cfg)["second_setting"]["setting"]
    passages = {r["pid"]: r["passage"] for r in book_passages()}
    rows = []
    for jid, got in sorted(hlu["answers"].items()):
        job = hlu["jobs"][jid]
        at = [k for k, u in enumerate(got) if u == "THING"]
        if at:
            rows.append({"id": "hw|" + job["pid"], "pid": job["pid"], "setting": setting,
                         "passage": passages[job["pid"]],
                         "items": [job["items"][k] for k in at]})  # fmt: skip
    return rows


def hw_jobs(cfg: dict) -> dict:
    s = settings(cfg)["heartland_words"]
    check = [{"id": p["id"], "items": [x[0] for x in p["items"]],
              "prompt": words_prompt(p["setting"], p["text"], [x[0] for x in p["items"]])}
             for p in hw_check_items()["passages"]]  # fmt: skip
    main = [{"id": r["id"], "items": r["items"],
             "prompt": words_prompt(r["setting"], r["passage"], r["items"])}
            for r in hw_things(cfg)]  # fmt: skip
    order = sorted(main, key=lambda j: j["id"])
    random.Random(s["agreement_seed"]).shuffle(order)
    agree, n = [], 0
    for j in order:
        if n >= s["agreement_items"]:
            break
        agree.append({**j, "id": j["id"] + "#2"})
        n += len(j["items"])
    sizes = {
        st: _write(REREAD / f"jobs_{st}.jsonl", rows)
        for st, rows in (("hw_check", check), ("hw_agree", agree), ("hw_main", main))
    }
    return {"label": SIM_WORDS.strip() + " heartland", "sizes": sizes}


def hw_check(cfg: dict) -> dict:
    s = settings(cfg)["heartland_words"]
    chk, agr, main = hw_read("hw_check"), hw_read("hw_agree"), hw_read("hw_main")
    st = {"check": state(chk), "agree": state(agr)}
    if chk["open"] or chk["unreadable"]:
        return {"state": "open", "answers": st}
    right, of, misses = Counter(), Counter(), []
    for p in hw_check_items()["passages"]:
        for (item, key), g in zip(p["items"], chk["answers"][p["id"]], strict=True):
            of[key] += 1
            right[key] += g["answer"] == key
            if g["answer"] != key:
                misses.append({"item": item, "key": key, "answer": g["answer"]})
    a, b = [], []
    for jid, second in agr["answers"].items():
        first = main["answers"].get(jid[: -len("#2")])
        if first is not None:
            a += [x["answer"] for x in first]
            b += [x["answer"] for x in second]
    k = a1.kappa(a, b)
    per = {x: [right[x], of[x]] for x in ANSWERS}
    items_ok = sum(right.values()) >= s["check_bar"] and all(
        r >= s["check_bar_per_answer"] for r, _ in per.values()
    )
    agree_done = not agr["open"] and not agr["unreadable"] and len(a) >= s["agreement_items"]
    passed = bool(items_ok and agree_done and k is not None and k >= s["kappa_bar"])
    return {"answers": st, "right": sum(right.values()), "of": sum(of.values()),
            "per_answer": per, "misses": misses, "bar": s["check_bar"],
            "bar_per_answer": s["check_bar_per_answer"], "items_passed": items_ok,
            "agreement": {"items": len(a), "kappa": None if k is None else round(k, 4),
                          "observed": round(sum(x == y for x, y in zip(a, b, strict=True))
                                            / len(a), 4) if a else None,
                          "bar": s["kappa_bar"], "model": s["second_model"],
                          "complete": agree_done},
            "passed": passed}  # fmt: skip


def hw_score(cfg: dict) -> dict:
    s = settings(cfg)["heartland_words"]
    chk = hw_check(cfg)
    if chk.get("state") == "open":
        return {"refused": "the check has open answers", "check": chk}
    main = hw_read("hw_main")
    if main["open"] or main["unreadable"]:
        return {"refused": "answers still open or unreadable", "answers": state(main),
                "check": chk}  # fmt: skip
    ws = au.wave_settings(cfg, "w1")
    size, cap = ws["passage_words"], ws["max_items_public"]
    nat_cap = settings(cfg)["translation_words"]["native_words_public"]
    rows = {r["pid"]: r for r in hw_things(cfg)}
    before, after = [], []
    items, native = Counter(), Counter()
    for row in book_passages():
        r = rows.get(row["pid"])
        b = a = 0
        if r is not None:
            for it, g in zip(r["items"], main["answers"][r["id"]], strict=True):
                b += 1
                a += g["answer"] == "NO"
                short = " ".join(it.lower().split()[:cap])
                items[(short, g["answer"])] += 1
                if g["native"]:
                    native[(short, " ".join(g["native"].lower().split()[:nat_cap]))] += 1
        before.append(b)
        after.append(a)
    words = len(before) * size
    tw = json.loads((OUT / "translation_words.json").read_text())
    meso = tw["texts"][BOOK]
    others = {n: {"group": t["group"], "after": t["per_10k"]["after"]}
              for n, t in tw["texts"].items() if n != BOOK}  # fmt: skip
    hl = {"things": {"before": sum(before), "after": sum(after)},
          "per_10k": {"before": round(sum(before) * 1e4 / words, 2),
                      "after": round(sum(after) * 1e4 / words, 2)},
          "ci95_per_10k": {"before": au.boot(before, size, s["bootstrap"], "hw-before"),
                           "after": au.boot(after, size, s["bootstrap"], "hw-after")}}  # fmt: skip
    label = (
        SIM_WORDS.strip()
        + " heartland"
        + ("" if chk["passed"] else "; the check missed: reported, not interpreted")
    )
    return {"label": label, "check": chk, "answers": state(main), "passages_scored": len(before),
            "words_scored": words, "heartland": hl,
            "mesoamerica": {"things": meso["things"], "per_10k": meso["per_10k"],
                            "ci95_per_10k": meso["ci95_per_10k"]},
            "other_texts_after": others,
            "book_heartland_after_above": {
                g: sum(hl["per_10k"]["after"] > v["after"] for v in others.values()
                       if v["group"] == g)
                for g in sorted({v["group"] for v in others.values()})},
            "of": dict(Counter(v["group"] for v in others.values())),
            "top_items": [{"item": it, "answer": ans, "n": c}
                          for (it, ans), c in items.most_common(40)],
            "top_native": [{"item": it, "native": nat, "n": c}
                           for (it, nat), c in native.most_common(20)]}  # fmt: skip


# ============================================================================ command line


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["words-jobs", "words-score", "setting-jobs", "setting-uses",
                                    "setting-score", "reread-jobs", "reread-uses", "reread-score",
                                    "hlwords-jobs", "hlwords-score"])  # fmt: skip
    a = ap.parse_args(argv)
    cfg = config.load()
    simple = {"reread-jobs": reread_jobs, "reread-uses": reread_uses, "hlwords-jobs": hw_jobs}
    if a.cmd in simple:
        print(json.dumps(simple[a.cmd](cfg), indent=1))
        return 0
    if a.cmd in ("reread-score", "hlwords-score"):
        res = reread_score(cfg) if a.cmd == "reread-score" else hw_score(cfg)
        if "refused" in res:
            print("refused:", res["refused"], json.dumps(res.get("answers", {})))
            return 1
        write("reread.json" if a.cmd == "reread-score" else "heartland_words.json", res)
        keys = ("readings", "pairs") if a.cmd == "reread-score" else ("check", "heartland")
        print(json.dumps({k: res[k] for k in keys}, indent=1)[:4000])
        return 0 if a.cmd == "reread-score" or res["check"]["passed"] else 1
    if a.cmd == "words-jobs":
        print(json.dumps(words_jobs(cfg), indent=1))
        return 0
    if a.cmd == "setting-jobs":
        print(json.dumps(setting_jobs(cfg), indent=1))
        return 0
    if a.cmd == "setting-uses":
        print(json.dumps(setting_uses(cfg), indent=1))
        return 0
    res = words_score(cfg) if a.cmd == "words-score" else setting_score(cfg)
    if "refused" in res:
        print("refused:", res["refused"], json.dumps(res.get("answers", {})))
        if res.get("check", {}).get("misses"):
            print("check:", json.dumps({k: v for k, v in res["check"].items()
                                        if k != "misses"}))  # fmt: skip
        return 1
    name = "translation_words.json" if a.cmd == "words-score" else "second_setting.json"
    write(name, res)
    chk = res["check"]
    print(json.dumps({k: v for k, v in chk.items() if k != "misses"}))
    if a.cmd == "words-score":
        for k, c in res["comparison"].items():
            print(k, "book", c["book"], "above", c["book_above"], "of", c["of"])
    else:
        for w, r in res["settings"].items():
            print(w, r["per_10k"])
    return 0 if chk["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
