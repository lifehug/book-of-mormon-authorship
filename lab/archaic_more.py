"""BOM-118, What's left: a blind second reading, wider searches, and new checks.

Three follow-ups to the full run (``lab.archaic_full``), on the card addendum
``data/private/lab/owner/2026-12-04-archaic-whats-left/card.md`` (written before any of this ran):

* **Blind reading.** The passages the first reader (sonnet) marked "claimed sense" for the thin
  items (found on ten passages or fewer, or once), and a sample from the larger items, read again
  by a different model (opus) with the OWN / QUOTE / NOT question and no word of any earlier
  verdict. Kappa against the full run's final verdicts.
* **Wider searches** for the eleven items not found: a wider frame each
  (``lab.archaic_more.wider``), the whole library scanned again, new hits read by sonnet (A/B)
  and every A blind by opus.
* **New checks** for the eight items whose check the first model missed: the same check asked of
  opus; items that pass are read by opus and every A blind by sonnet.

Every model answer is **simulated judging by an AI model** (``lab.judge``). Passages, prompts and
replies quote text and stay in the private card folder; the public result holds ids and counts.

Usage::

    python -m lab.archaic_more blind-jobs    # A: the blind reading's questions
    python -m lab.archaic_more cited         # B: each wider frame on its own cited 1830 verse
    python -m lab.archaic_more scan          # B: every library work + controls (resumable)
    python -m lab.archaic_more wider-jobs    # B: first reading of the new hits
    python -m lab.archaic_more check-jobs    # C: the eight items' check, for the second model
    python -m lab.archaic_more missed-jobs   # C: library questions for the items that passed
    python -m lab.archaic_more second-jobs   # B, C: every A answer, for the other model, blind
    python -m lab.archaic_more readlist      # passages behind new finds, for the assistant
    python -m lab.archaic_more score         # -> data/lab/reruns/archaic_vocabulary/whats_left.json
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import subprocess
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from lab import archaic, door
from lab import archaic_full as F
from lab.combinations_judge import dedup_key, group_passages
from lab.paths import FAST, out
from metadata import config

PRIVATE = Path("data/private/lab/owner/2026-12-04-archaic-whats-left")
SCAN = FAST / "archaic_more"
RESULT = F.PUBLIC / "whats_left.json"
CLASSES = ("own_words", "quotation_or_reprint", "not_claimed")

PROMPT_BLIND = """A passage from a book printed between 1740 and 1830 is below. It uses \
"{form}", marked [[like this]].

Sense A (the claimed sense): {a}.
Sense B: {b}.

Decide which one of these is true of the marked use:
OWN - sense A, in the writer's own words, written after 1740.
QUOTE - sense A, but the words are quoted, reprinted or closely paraphrased from an older text \
(the King James Bible, or any writer before 1740), or the passage is itself a reprint of an \
older work.
NOT - sense B or another sense, or too garbled to tell.

Passage:
{passage}

Reply with one word on the first line: OWN, QUOTE or NOT. Then one short line of reason."""


def settings(cfg: dict) -> dict:
    return cfg["lab"]["archaic_more"]


def passage_of(prompt: str) -> str:
    return prompt.split("Passage:\n", 1)[1].split("\n\nReply", 1)[0]


def blind_job(jid: str, it: dict, passage: str) -> dict:
    return {
        "id": jid,
        "prompt": PROMPT_BLIND.format(
            form=it["item"].lower(), a=it["a"], b=it["b"], passage=passage
        ),
    }


def kappa(a: list[str], b: list[str]) -> float | None:
    """Cohen's kappa for two raters' labels on the same items."""
    n = len(a)
    if not n:
        return None
    cats = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return round((po - pe) / (1 - pe), 4) if pe < 1 else None


def _read_jobs(path: Path) -> list[dict]:
    return (
        [json.loads(x) for x in path.read_text().splitlines() if x.strip()] if path.exists() else []
    )


def _write_jobs(path: Path, jobs: list[dict]) -> int:
    out(path).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in jobs))
    return len(jobs)


def three_way(path: Path) -> dict[str, str | None]:
    """OWN / QUOTE / NOT replies by id; an unreadable reply is None (asked again, never counted)."""
    res: dict[str, str | None] = {}
    for r in _read_jobs(path):
        v = F.parse_hand(r["reply"])
        if v is not None or r["id"] not in res:
            res[r["id"]] = v
    return res


def senses(path: Path) -> dict[str, str | None]:
    """SENSE=A/B/U replies by id (the full run's first-reading question)."""
    return {k: (v[0] if v else None) for k, v in archaic._answers(path, 2).items()}


def readable_only(jobs: Path, answers: Path, kind: str) -> dict:
    """Rewrite the answers file without unreadable replies, so lab.judge asks those again.
    The set-aside replies are kept beside it (``*_unreadable.jsonl``)."""
    if not answers.exists():
        return {"kept": 0, "set_aside": 0}
    parse = F.parse_hand if kind == "three" else (lambda r: archaic.parse(r, 2))
    keep, bad = [], []
    for line in answers.read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        (keep if parse(r["reply"]) is not None else bad).append(line)
    if bad:
        side = answers.with_name(answers.stem + "_unreadable.jsonl")
        with out(side).open("a") as fh:
            fh.write("".join(x + "\n" for x in bad))
        tmp = answers.with_suffix(".tmp")
        out(tmp).write_text("".join(x + "\n" for x in keep))
        os.replace(tmp, answers)
    return {"kept": len(keep), "set_aside": len(bad)}


# ---- A. the blind reading ------------------------------------------------------------------


def _full_ids() -> dict[str, str]:
    """Every library job id of the full run with its prompt."""
    return {j["id"]: j["prompt"] for j in _read_jobs(F.PRIVATE / "jobs_library.jsonl")}


def blind_jobs(cfg: dict) -> dict:
    s = settings(cfg)
    full = json.loads(RESULT.with_name("full.json").read_text())["items"]
    its = F.items(cfg)
    ans = F.answers("library")
    hand = F._hand()
    prompts = _full_ids()
    thin = sorted(
        n
        for n, r in full.items()
        if r["verdict"] in ("persists", "attested once")
        and r["own_words_passages"] <= s["thin_max_passages"]
    )
    large = sorted(n for n, r in full.items() if r["verdict"] == "persists" and n not in thin)
    jobs, which = [], {}
    for name in thin + large:
        a_ids = sorted(j for j, v in ans.items() if v == "A" and j.split("|")[1] == name)
        rng = random.Random(f"{s['seed']}:blind:{name}")
        if name in thin:
            must = [j for j in a_ids if hand.get(j) == "own_words"]
            rest = [j for j in a_ids if j not in set(must)]
            pick = must + rng.sample(rest, max(0, min(len(rest), s["thin_cap"] - len(must))))
        else:
            pick = rng.sample(a_ids, min(len(a_ids), s["large_sample"]))
        which[name] = {"group": "thin" if name in thin else "large", "asked": len(pick)}
        for j in sorted(pick):
            jobs.append(blind_job(j, its[name], passage_of(prompts[j])))
    n = _write_jobs(PRIVATE / "jobs_blind.jsonl", jobs)
    out(PRIVATE / "blind_items.json").write_text(json.dumps(which, indent=1) + "\n")
    return {"questions": n, "thin": thin, "large": large}


def own_passages(ids: list[str], keys: dict[str, list[str]], cfg: dict) -> int:
    a = F.settings(cfg)
    return len(group_passages([(j, keys.get(j, [j])) for j in ids], a["dedup_overlap"]))


def keys_from(jobs: list[dict], n: int) -> dict[str, list[str]]:
    res = {}
    for j in jobs:
        left, _, rest = passage_of(j["prompt"]).partition("[[")
        res[j["id"]] = dedup_key(left, rest.partition("]]")[2], n)
    return res


def score_blind(cfg: dict) -> dict:
    jobs = _read_jobs(PRIVATE / "jobs_blind.jsonl")
    if not jobs:
        return {"not_attempted": True}
    which = json.loads((PRIVATE / "blind_items.json").read_text())
    blind = three_way(PRIVATE / "answers_blind.jsonl")
    hand = F._hand()
    meta = F._meta(cfg)
    keys = keys_from(jobs, F.settings(cfg)["dedup_words"])
    pairs = [
        (hand[j["id"]], blind[j["id"]]) for j in jobs if blind.get(j["id"]) and j["id"] in hand
    ]
    res: dict = {
        "judging": "simulated judging by an AI model: the full run's verdicts (sonnet, then opus "
        "told the first verdict, then the AI assistant's reading) against a blind reading by opus",
        "questions": len(jobs),
        "answered": sum(1 for j in jobs if blind.get(j["id"])),
        "kappa_three_classes": kappa([a for a, _ in pairs], [b for _, b in pairs]),
        "kappa_own_words_or_not": kappa(
            [str(a == "own_words") for a, _ in pairs], [str(b == "own_words") for _, b in pairs]
        ),
        "agreement": round(sum(a == b for a, b in pairs) / len(pairs), 4) if pairs else None,
        "table": {f"{a}|{b}": n for (a, b), n in sorted(Counter(pairs).items())},
        "items": {},
    }
    for name, w in sorted(which.items()):
        ids = [j["id"] for j in jobs if j["id"].split("|")[1] == name]
        lib = [j for j in ids if not meta.get(j.split("|")[2], {}).get("older")]
        before = [j for j in lib if hand.get(j) == "own_words"]
        both = [j for j in before if blind.get(j) == "own_words"]
        blind_own = [j for j in lib if blind.get(j) == "own_words"]
        nb = own_passages(both, keys, cfg)
        row = {
            **w,
            "answered": sum(1 for j in ids if blind.get(j)),
            "own_words_full_run_in_set": len(before),
            "own_words_confirmed_blind": len(both),
            "own_words_blind_any": len(blind_own),
            "passages_full_run_in_set": own_passages(before, keys, cfg),
            "passages_both_readings": nb,
        }
        if w["group"] == "thin":
            mn = F.settings(cfg)["persists_min"]
            row["verdict_both_readings"] = (
                "persists" if nb >= mn else "attested once" if nb else "not found"
            )
        res["items"][name] = row
    return res


# ---- B. wider searches ---------------------------------------------------------------------


# A cheap test every hit of the item's wider frame passes: a text failing it is skipped (speed
# only; the hits found are the same).
GATES = {
    "molten": r"molten", "consigned": r"consigned", "give": r"\bg(?:ive|ave)",
    "rebellion": r"rebellion",
    "rent": r"\brent\b", "views": r"\bviews?\b", "welfare": r"welfare", "whereby": r"whereby",
    "somewhat_contentions": r"somewhat", "to_that": r"\bto\s+that\b", "where_unto": r"where\s?unto",
}  # fmt: skip


def wider(cfg: dict) -> dict[str, re.Pattern]:
    return {n: re.compile(p, re.I) for n, p in settings(cfg)["wider"].items()}


def cited(cfg: dict) -> dict[str, dict]:
    """Each wider frame on its item's cited 1830 paragraph (it must match there)."""
    paras = [json.loads(x) for x in archaic.EDITION.read_text().splitlines() if x.strip()]
    its = F.items(cfg)
    res = {}
    for name, pat in wider(cfg).items():
        book, anchor = its[name]["anchor"]
        p = next((p for p in paras if p["book"] == book and anchor in p["text"]), None)
        if p is None:
            res[name] = {"found": False, "matches": False}
            continue
        at = p["text"].find(anchor)
        ms = list(pat.finditer(p["text"]))
        res[name] = {
            "found": True,
            "matches": any(m.start() - 120 <= at <= m.end() + 120 for m in ms),
            "seq": p["seq"],
        }
    return res


def _scan_one(job: tuple[dict, dict]) -> dict:
    row, pats = job
    try:
        text = row["text"] if "text" in row else door.text_of(row)
    except OSError:
        return {"work_id": row["work_id"], "unreadable": True}
    hits = {}
    for name, pat in pats.items():
        gate = GATES.get(name)
        if gate and not re.search(gate, text, flags=re.I):
            continue
        found = [m.start() for m in re.finditer(pat, text, flags=re.I)]
        if found:
            hits[name] = found
    return {"work_id": row["work_id"], "hits": hits}


def scan(cfg: dict) -> dict:
    """Resumable like the full run's scan: each part written once, whole, and skipped after."""
    a = F.settings(cfg)
    pats = settings(cfg)["wider"]
    rows = F.library_rows(cfg)
    parts = [rows[i : i + a["part_size"]] for i in range(0, len(rows), a["part_size"])]
    with ProcessPoolExecutor(a["workers"]) as pool:
        for k, part in enumerate(parts):
            path = SCAN / "parts" / f"part-{k:05d}.jsonl"
            if path.exists():
                continue
            got = list(pool.map(_scan_one, [(r, pats) for r in part], chunksize=8))
            meta = {r["work_id"]: r for r in part}
            lines = []
            for g in got:
                r = meta[g["work_id"]]
                g.update(year=r["year"], source=r["source"], author=r.get("author"))
                if g.get("unreadable") or g["hits"]:
                    lines.append(json.dumps(g) + "\n")
            tmp = out(path.with_suffix(".tmp"))
            tmp.write_text("".join(lines) + json.dumps({"part_done": len(part)}) + "\n")
            os.replace(tmp, path)
            print(f"part {k + 1}/{len(parts)} done", flush=True)
    ctl = F.control_rows(cfg)
    with ProcessPoolExecutor(a["workers"]) as pool:
        got = list(pool.map(_scan_one, [(r, pats) for r in ctl], chunksize=1))
    meta = {r["work_id"]: r for r in ctl}
    out(SCAN / "controls.jsonl").write_text(
        "".join(
            json.dumps(
                {
                    **g,
                    "group": meta[g["work_id"]]["group"],
                    "year": meta[g["work_id"]].get("year"),
                    "author": meta[g["work_id"]].get("author"),
                }
            )
            + "\n"
            for g in got
        )  # fmt: skip
    )
    return {"works": len(rows), "parts": len(parts), "controls": len(ctl)}


def _wider_scan() -> tuple[list[dict], int]:
    found, total = [], 0
    for f in sorted((SCAN / "parts").glob("part-*.jsonl")):
        for line in f.read_text().splitlines():
            r = json.loads(line)
            if "part_done" in r:
                total += r["part_done"]
            else:
                found.append(r)
    return found, total


def _old_offsets() -> dict[tuple[str, str], list[int]]:
    """(item, work) -> offsets already judged in the full run (library and controls)."""
    res: dict[tuple[str, str], list[int]] = defaultdict(list)
    for stage in ("library", "control"):
        for j in _read_jobs(F.PRIVATE / f"jobs_{stage}.jsonl"):
            _g, name, wid, at = j["id"].split("|")
            res[(name, wid)].append(int(at))
    return res


def _windows(picks: list[tuple[str, str, str, int]], rows: dict, pats: dict, its: dict,
             words: int, prefix: str) -> list[dict]:  # fmt: skip
    by: dict[str, list] = defaultdict(list)
    for g, name, wid, at in picks:
        by[wid].append((g, name, at))
    jobs = []
    for wid in sorted(by):
        try:
            row = rows[wid]
            text = row["text"] if "text" in row else door.text_of(row)
        except (OSError, KeyError):
            continue  # unreadable: not attempted
        for g, name, at in by[wid]:
            m = pats[name].match(text, at)
            if not m:
                continue
            passage = archaic.window(text, m.start(), m.end(), words)
            jobs.append(F._job(f"{prefix}{g}|{name}|{wid}|{at}", its[name], passage))
    return jobs


def wider_jobs(cfg: dict) -> dict:
    s, a = settings(cfg), F.settings(cfg)
    pats = wider(cfg)
    its = F.items(cfg)
    ok = {n for n, r in cited(cfg).items() if r["matches"]}
    old = _old_offsets()

    def new(w: dict, name: str) -> dict:
        prev = old.get((name, w["work_id"]), [])
        hs = [h for h in w["hits"][name] if not any(abs(h - p) <= 40 for p in prev)]
        return {**w, "hits": {name: hs}}

    lib, _ = _wider_scan()
    picks = []
    for name in sorted(ok):
        by_dec: dict[int, list] = defaultdict(list)
        for w in lib:
            if name in w.get("hits", {}):
                nw = new(w, name)
                if nw["hits"][name]:
                    by_dec[F.decade(w["year"], cfg)].append(nw)
        for d, works in sorted(by_dec.items()):
            key = f"{s['seed']}:{name}:{d}"
            for wid, at in F._round_robin(works, name, s["frame_cap"], key):
                picks.append((f"lib:{d}", name, wid, at))
    need = {p[2] for p in picks}
    rows = {r["work_id"]: r for r in F.library_rows(cfg) if r["work_id"] in need}
    jobs = _windows(picks, rows, pats, its, a["window_words"], "w|")
    ctl = [json.loads(x) for x in (SCAN / "controls.jsonl").read_text().splitlines() if x]
    cpicks = []
    for name in sorted(ok):
        for g in ("ctl", "js"):
            works = [new(w, name) for w in ctl if w["group"] == g and name in w.get("hits", {})]
            works = [w for w in works if w["hits"][name]]
            key = f"{s['seed']}:{name}:{g}"
            for wid, at in F._round_robin(works, name, s["frame_cap"], key):
                cpicks.append((g, name, wid, at))
    crow = {r["work_id"]: r for r in F.control_rows(cfg)}
    jobs += _windows(cpicks, crow, pats, its, a["window_words"], "w|")
    n = _write_jobs(PRIVATE / "jobs_wider.jsonl", jobs)
    return {"questions": n, "items_searched": sorted(ok), "not_searched": sorted(set(pats) - ok)}


# ---- C. new checks for the eight -----------------------------------------------------------


def check_jobs(cfg: dict) -> dict:
    missed = set(settings(cfg)["missed"])
    js = [j for j in _read_jobs(F.PRIVATE / "jobs_check.jsonl") if j["id"].split("|")[1] in missed]
    return {"questions": _write_jobs(PRIVATE / "jobs_check2.jsonl", js)}


def item_check2(cfg: dict) -> dict[str, dict]:
    ans = senses(PRIVATE / "answers_check2.jsonl")
    ids = [j["id"] for j in _read_jobs(PRIVATE / "jobs_check2.jsonl")]
    res = {}
    for name in settings(cfg)["missed"]:
        mine = [j for j in ids if j.split("|")[1] == name]
        cited_ = ans.get(f"cited|{name}")
        ords = [ans.get(j) for j in mine if j.startswith("ordinary|")]
        done = all(j in ans and ans[j] is not None for j in mine) and bool(mine)
        res[name] = {
            "cited": cited_,
            "ordinary": ords,
            "complete": done,
            "passed": done and cited_ == "A" and "A" not in ords,
        }
    return res


def missed_jobs(cfg: dict) -> dict:
    s, a = settings(cfg), F.settings(cfg)
    chk = item_check2(cfg)
    passed = sorted(n for n, r in chk.items() if r["passed"])
    its = F.items(cfg)
    pats = {n: its[n]["frame"] for n in passed}
    lib, _ = F._library_scan(cfg)
    picks = []
    for name in passed:
        by_dec: dict[int, list] = defaultdict(list)
        for w in lib:
            if name in w.get("hits", {}):
                by_dec[F.decade(w["year"], cfg)].append(w)
        for d, works in sorted(by_dec.items()):
            key = f"{s['seed']}:missed:{name}:{d}"
            for wid, at in F._round_robin(works, name, s["second_cap"], key):
                picks.append((f"lib:{d}", name, wid, at))
    need = {p[2] for p in picks}
    rows = {r["work_id"]: r for r in F.library_rows(cfg) if r["work_id"] in need}
    jobs = _windows(picks, rows, pats, its, a["window_words"], "m|")
    ctl = F._control_scan()
    cpicks = []
    for name in passed:
        for g in ("ctl", "js"):
            works = [w for w in ctl if w["group"] == g and name in w.get("hits", {})]
            key = f"{s['seed']}:missed:{name}:{g}"
            for wid, at in F._round_robin(works, name, s["second_cap"], key):
                cpicks.append((g, name, wid, at))
    crow = {r["work_id"]: r for r in F.control_rows(cfg)}
    jobs += _windows(cpicks, crow, pats, its, a["window_words"], "m|")
    return {"passed": passed, "questions": _write_jobs(PRIVATE / "jobs_missed.jsonl", jobs)}


# ---- B and C: the second reading, the assistant's list, the score ----------------------------


def second_jobs(cfg: dict) -> dict:
    """Every A answer of the wider search (asked of opus) and of the missed items (of sonnet)."""
    its = F.items(cfg)
    res = {}
    for stage in ("wider", "missed"):
        ans = senses(PRIVATE / f"answers_{stage}.jsonl")
        js = [
            blind_job(j["id"], its[j["id"].split("|")[2]], passage_of(j["prompt"]))
            for j in _read_jobs(PRIVATE / f"jobs_{stage}.jsonl")
            if ans.get(j["id"]) == "A"
        ]
        res[stage] = _write_jobs(PRIVATE / f"jobs_{stage}_second.jsonl", js)
    return res


def _meta_all(cfg: dict) -> dict[str, dict]:
    a = F.settings(cfg)
    meta = F._meta(cfg)
    lib, _ = _wider_scan() if (SCAN / "parts").exists() else ([], 0)
    for w in lib:
        d = F.died(w.get("author"))
        meta.setdefault(
            w["work_id"],
            {"year": w.get("year"), "older": d is not None and d < a["old_author_died_before"]},
        )
    return meta


def _counted(stage: str, cfg: dict) -> dict[str, list[str]]:
    """Library ids per item that both readings place in the writer's own words, after the
    assistant's reading (``assistant.json``: id -> verdict, laid over)."""
    first = senses(PRIVATE / f"answers_{stage}.jsonl")
    second = three_way(PRIVATE / f"answers_{stage}_second.jsonl")
    mine = _assistant()
    meta = _meta_all(cfg)
    res: dict[str, list[str]] = defaultdict(list)
    for jid, v in first.items():
        _p, g, name, wid, _at = jid.split("|")
        if v != "A" or not g.startswith("lib:") or meta.get(wid, {}).get("older"):
            continue
        verdict = mine.get(jid, second.get(jid))
        if verdict == "own_words":
            res[name].append(jid)
    return res


def _assistant() -> dict[str, str]:
    p = PRIVATE / "assistant.json"
    return json.loads(p.read_text()) if p.exists() else {}


def readlist(cfg: dict) -> int:
    """Every passage behind a new find (both readings: own words), for the assistant to read."""
    lines = ["id\tverdict (own_words / quotation_or_reprint / not_claimed)\tpassage"]
    for stage in ("wider", "missed"):
        prompts = {j["id"]: j["prompt"] for j in _read_jobs(PRIVATE / f"jobs_{stage}.jsonl")}
        first = senses(PRIVATE / f"answers_{stage}.jsonl")
        second = three_way(PRIVATE / f"answers_{stage}_second.jsonl")
        for jid in sorted(prompts):
            if first.get(jid) == "A" and second.get(jid) == "own_words":
                lines.append(f"{jid}\t\t{' '.join(passage_of(prompts[jid]).split())}")
    out(PRIVATE / "assistant_todo.tsv").write_text("\n".join(lines) + "\n")
    return len(lines) - 1


def _stage_items(stage: str, cfg: dict, names: list[str]) -> dict:
    jobs = _read_jobs(PRIVATE / f"jobs_{stage}.jsonl")
    first = senses(PRIVATE / f"answers_{stage}.jsonl")
    second = three_way(PRIVATE / f"answers_{stage}_second.jsonl")
    second_jobs_ = {j["id"] for j in _read_jobs(PRIVATE / f"jobs_{stage}_second.jsonl")}
    keys = keys_from(jobs, F.settings(cfg)["dedup_words"])
    counted = _counted(stage, cfg)
    mine = _assistant()
    res = {}
    for name in names:
        ids = [j["id"] for j in jobs if j["id"].split("|")[2] == name]
        lib = [j for j in ids if j.split("|")[1].startswith("lib:")]
        a_ids = [j for j in ids if first.get(j) == "A"]
        gone = unanswerable(stage)
        open_ = sum(1 for j in ids if first.get(j) is None and j not in gone) + sum(
            1 for j in a_ids if j in second_jobs_ and second.get(j) is None
        )
        n = own_passages(counted.get(name, []), keys, cfg)
        mn = F.settings(cfg)["persists_min"]
        if not ids:
            verdict = "no new hits"
        elif open_ or any(j not in second_jobs_ for j in a_ids):
            verdict = "pending (questions open)"
        else:
            verdict = "persists" if n >= mn else "attested once" if n else "not found"
        decs = [int(j.split("|")[1][4:]) for j in counted.get(name, [])]
        res[name] = {
            "questions": len(ids),
            "library_questions": len(lib),
            "first_reading": dict(Counter(first.get(j) or "open" for j in ids)),
            "second_reading_of_A": dict(Counter(second.get(j) or "open" for j in a_ids)),
            "controls_claimed_sense_both": sum(
                1
                for j in a_ids
                if not j.split("|")[1].startswith("lib:") and second.get(j) == "own_words"
            ),  # fmt: skip
            "own_words_uses": len(counted.get(name, [])),
            "own_words_passages": n,
            "changed_by_assistant": sum(1 for j in a_ids if j in mine and mine[j] != second.get(j)),
            "latest_decade": max(decs, default=None),
            "works": sorted({j.split("|")[3] for j in counted.get(name, [])}),
            "unanswerable": sorted(j for j in ids if j in gone),
            "verdict": verdict,
        }
    return res


def unanswerable(stage: str, times: int = 6) -> set[str]:
    """Questions whose every reply, asked at least ``times`` times, was unreadable: genuinely
    unanswerable in the required form, reported and never counted (not a transient failure)."""
    side = PRIVATE / f"answers_{stage}_unreadable.jsonl"
    n = Counter(r["id"] for r in _read_jobs(side))
    done = set(senses(PRIVATE / f"answers_{stage}.jsonl"))
    return {j for j, k in n.items() if k >= times and j not in done}


def score(cfg: dict) -> dict:
    s = settings(cfg)
    res: dict = {
        "card": str(PRIVATE / "card.md"),
        "judging": "simulated judging by an AI model throughout (lab.judge); no person read "
        "anything; the AI assistant read the passages behind every new find",
        "settings": {k: v for k, v in s.items() if k != "wider"},
        "wider_frames": s["wider"],
    }
    res["A_blind_reading"] = score_blind(cfg)
    lib, scanned = _wider_scan() if (SCAN / "parts").exists() else ([], 0)
    res["B_wider"] = {
        "library_works_scanned": scanned,
        "cited_verse": cited(cfg),
        "frame_hits": {n: sum(len(w["hits"].get(n, [])) for w in lib) for n in s["wider"]},
        "items": _stage_items("wider", cfg, sorted(s["wider"])),
    }
    chk = item_check2(cfg)
    res["C_missed"] = {
        "check_by_second_model": chk,
        "passed": sorted(n for n, r in chk.items() if r["passed"]),
        "items": _stage_items("missed", cfg, sorted(n for n, r in chk.items() if r["passed"])),
    }
    res["config_sha256"] = config.sha256_of_config()
    res["commit"] = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    return res


def main(argv: list[str] | None = None) -> int:
    cmds = ["blind-jobs", "cited", "scan", "wider-jobs", "check-jobs", "missed-jobs",
            "second-jobs", "readlist", "readable", "score"]  # fmt: skip
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=cmds)
    ap.add_argument("--stage", help="readable: the answers file stem (e.g. blind, wider_second)")
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "blind-jobs":
        print(json.dumps(blind_jobs(cfg)))
    elif a.cmd == "cited":
        print(json.dumps(cited(cfg), indent=1))
    elif a.cmd == "scan":
        print(scan(cfg))
    elif a.cmd == "wider-jobs":
        print(json.dumps(wider_jobs(cfg)))
    elif a.cmd == "check-jobs":
        print(json.dumps(check_jobs(cfg)))
    elif a.cmd == "missed-jobs":
        print(json.dumps(missed_jobs(cfg)))
    elif a.cmd == "second-jobs":
        print(json.dumps(second_jobs(cfg)))
    elif a.cmd == "readlist":
        print(readlist(cfg), "passages ->", PRIVATE / "assistant_todo.tsv")
    elif a.cmd == "readable":
        kind = "three" if a.stage in ("blind",) or a.stage.endswith("_second") else "sense"
        print(readable_only(Path(), PRIVATE / f"answers_{a.stage}.jsonl", kind))
    else:
        res = score(cfg)
        out(RESULT).write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps({k: res[k] for k in ("B_wider", "C_missed")}, indent=1)[:3000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
