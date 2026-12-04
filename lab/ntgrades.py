"""BOM-124, what the exact count cannot say: which hits are close interactions, and paraphrase.

Two follow-ups to ``lab.ntwording`` (card addendum
``data/private/lab/owner/2026-12-04-nt-wording-grades/card.md``, written before any answer):

* **Grades.** A seeded sample of the book's pre-Christian New Testament-only hits (outside the
  quotation chapters in use) and, as a baseline, of the 300 sermons' hits, each graded by
  Nicholas Frederick's method (JBMS 24, 2015): a precise, probable or possible interaction with
  the New Testament, or none (shared vocabulary), from his five criteria (shared terminology,
  dissimilarity, proximity, sequence, context). The text is never named. Frederick's own worked
  cases are the known-answer check. Every grade is **simulated judging by an AI model**
  (``lab.judge``); a blind second reading by another model gives Cohen's kappa.
* **Paraphrase.** Windows of text scored by meaning (the study's index model, the model behind
  ``lab.passages``) against every King James verse: a window whose nearest New Testament verse is
  closer than its nearest Old Testament or Apocrypha verse by at least a threshold, and which holds
  no exact New Testament-only hit, is a New Testament paraphrase. The threshold comes from
  Thomson's 1808 translations (his New Testament, and his Septuagint Old Testament), which say the
  King James's things in other words.

Settings: ``lab.new_testament_wording.grades`` and ``.paraphrase``. Questions and answers quote
text and stay private; the results hold ids, counts and rates.

Usage::

    python -m lab.ntgrades jobs         # sample + known cases -> <card>/jobs_grades.jsonl
    python -m lab.ntgrades second       # the same questions for the second model (opus)
    python -m lab.ntgrades score        # -> data/lab/reruns/new_testament_wording/grades.json
    python -m lab.ntgrades paraphrase   # -> data/lab/reruns/new_testament_wording/paraphrase.json
    python -m lab.ntgrades criteria     # second design: the five criteria asked -> jobs_criteria
    python -m lab.ntgrades score-criteria   # -> .../new_testament_wording/grades_criteria.json
"""

from __future__ import annotations

import argparse
import json
import math
import random
import re
from pathlib import Path

from lab import ntwording as nw
from lab.paths import FAST, NOTES, out
from metadata import config

CARD = NOTES / "owner" / "2026-12-04-nt-wording-grades"
JOBS = CARD / "jobs_grades.jsonl"
ANSWERS = CARD / "answers_grades.jsonl"
JOBS2 = CARD / "jobs_grades_second.jsonl"
ANSWERS2 = CARD / "answers_grades_second.jsonl"
GRADES_OUT = nw.OUT / "grades.json"
PARA_OUT = nw.OUT / "paraphrase.json"
THOMSON = FAST / "sources" / "translation"
GRADES = ("PRECISE", "PROBABLE", "POSSIBLE", "NONE")

# Frederick's worked cases (JBMS 24, 2015, pp. 13-29), with the grades he gives or allows: a
# phrase that finds the 1830 paragraph, the words marked, and the New Testament verses he names.
KNOWN = [
    {"case": "Mosiah 16:7-8, 10 / 1 Cor 15 (case study 1)", "find": "this mortal shall put on",
     "mark": "this mortal shall put on immortality",
     "verses": ["1CO 15:53", "1CO 15:54", "1CO 15:55", "1CO 15:14"], "accept": ["PRECISE"]},
    {"case": "1 Nephi 6:5 / John 15:19, 17:14, 16 (case study 2)", "find": "are not of the world",
     "mark": "are not of the world", "verses": ["JOH 15:19", "JOH 17:14", "JOH 17:16"],
     "accept": ["PROBABLE"]},
    {"case": "Mosiah 13:34 / Philippians 2:7 (case study 3)", "find": "upon him the form of man",
     "mark": "upon him the form of", "verses": ["PHI 2:7"], "accept": ["POSSIBLE"]},
    {"case": "Jacob 4:5 / John 1:12 (case study 4)",
     "find": "they believed in Christ, and worshiped the Father",
     "mark": "only begotten son", "verses": ["JOH 1:12", "JOH 3:16", "JOH 1:18"],
     "accept": ["POSSIBLE", "NONE"]},
    {"case": "Mosiah 25:20 / Luke 5:1 (case study 5)", "find": "could not all be governed",
     "mark": "hear the word of god",
     "verses": ["LUK 5:1", "LUK 8:21", "LUK 11:28", "ACT 13:7"], "accept": ["NONE"]},
    {"case": "1 Nephi 1:14 / Revelation 15:3 (shared terminology)",
     "find": "great and marvellous are thy works",
     "mark": "great and marvellous are thy works o lord god almighty", "verses": ["REV 15:3"],
     "accept": ["PROBABLE", "PRECISE"]},
    {"case": "Alma 5:48 / John 1 (proximity)", "find": "steadfastly believeth on his name",
     "mark": "only begotten of the father full of grace",
     "verses": ["JOH 1:14", "JOH 1:12", "JOH 1:29"], "accept": ["PROBABLE", "PRECISE"]},
    {"case": "Alma 19:13 / John 1:12 (proximity, the weak case)",
     "find": "redeem all mankind who believe on his name", "mark": "believe on his name",
     "verses": ["JOH 1:12"], "accept": ["POSSIBLE", "NONE"]},
]  # fmt: skip


def _load(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def answers_in(first: Path, parser=None) -> dict[str, str | None]:
    """Readable answers in ``first`` and its parallel parts (``<stem>_part<n>.jsonl``)."""
    res: dict[str, str | None] = {}
    for f in sorted(first.parent.glob(first.stem + "*.jsonl")):
        if f.stem != first.stem and not re.fullmatch(re.escape(first.stem) + r"_part\d+", f.stem):
            continue
        read = parser or parse
        res |= {r["id"]: read(r["reply"]) for r in _load(f) if read(r["reply"])}
    return res


def parse(reply: str) -> str | None:
    m = re.match(r"\W*(PRECISE|PROBABLE|POSSIBLE|NONE)\b", reply.strip(), re.I)
    return m.group(1).upper() if m else None


# ------------------------------------------------------------------------------ the King James
def nt_verses() -> tuple[list[tuple[str, str]], list[str]]:
    """(reference, text) of every New Testament verse, and each verse's words joined."""
    rows = [json.loads(x) for x in nw.KJV.read_text().splitlines()]
    nt = [r for r in rows if r["section"] == "NT"]
    refs = [(f"{r['book']} {r['chapter']}:{r['verse']}", r["text"]) for r in nt]
    return refs, [" " + " ".join(nw.tokens(r["text"])) + " " for r in nt]


def verses_holding(phrase: list[str], joined: list[str]) -> list[int]:
    p = " " + " ".join(phrase) + " "
    return [i for i, v in enumerate(joined) if p in v]


# ------------------------------------------------------------------------------ the questions
PROMPT = (
    "Simulated judging by an AI model (lab test BOM-124). Below is a passage from an English "
    "religious text. The words between « and » also occur, word for word, in the King James New "
    "Testament, and nowhere in its Old Testament or Apocrypha.\n\nPassage:\n{passage}\n\n"
    "New Testament verses holding these words ({n} verse{s} in all hold them):\n{verses}\n\n"
    "Other New Testament-only phrases in the same paragraph of the text: {others}\n\n"
    "Judge the marked words by Nicholas Frederick's method (2015) for interactions between a "
    "text and the New Testament. His five criteria: shared terminology (how much wording is "
    "shared); dissimilarity (how rare the shared phrase is in the New Testament); proximity "
    "(other phrases from the same New Testament passage close by); sequence (those phrases in "
    "the same order as in the New Testament); context (a similar subject or setting). Grades:\n"
    "PRECISE - almost certainly interacting with the New Testament passage; the connection is "
    "too strong to overlook.\nPROBABLE - likely interacting; the connection is recognizable but "
    "not as definite.\nPOSSIBLE - possibly interacting, but there is not enough evidence to say "
    "one way or the other.\nNONE - shared vocabulary only: the language is too general and the "
    "context too vague to count as an interaction.\n\nAnswer on the first line with one word, "
    "PRECISE, PROBABLE, POSSIBLE or NONE, then one sentence."
)


def item_prompt(words: list[str], a: int, b: int, vix: list[int], n_hold: int,
                others: list[str], refs: list[tuple[str, str]], g: dict) -> str:  # fmt: skip
    c = g["context_words"]
    left = " ".join(words[max(0, a - c) : a])
    right = " ".join(words[b : b + c])
    passage = f"... {left} «{' '.join(words[a:b])}» {right} ..."
    vv = "\n".join(f"  {refs[i][0]}: {refs[i][1]}" for i in vix[: g["max_verses"]]) or "  (none)"
    return PROMPT.format(passage=passage, n=n_hold, s="" if n_hold == 1 else "s", verses=vv,
                         others="; ".join(others) or "none")  # fmt: skip


def hits_of(words: list[str], uni, sizes: list[int], allowed: list[bool]) -> list[tuple]:
    nts = []
    for pos, n, gid in nw.scan(words, uni, sizes):
        m = uni.masks[gid]
        if allowed[gid] and m & uni.NT and not m & uni.OT:
            nts.append((pos, pos + n, gid))
    return nw.merge_runs(nts)


def verses_for(span: list[str], joined: list[str]) -> list[int]:
    """Verses holding the whole phrase; for a run joined from pieces of several verses, the
    verses holding any of its four-word pieces, in order (fixed 2026-12-04, card addendum 2b)."""
    whole = verses_holding(span, joined)
    if whole or len(span) < 4:
        return whole
    seen: list[int] = []
    for i in range(len(span) - 3):
        for v in verses_holding(span[i : i + 4], joined):
            if v not in seen:
                seen.append(v)
    return seen


def describe_hit(words, a, b, others_runs, joined, refs) -> tuple[list[int], int, list[str]]:
    vix = verses_for(words[a:b], joined)
    others = []
    for s, e, _g in others_runs:
        if (s, e) == (a, b):
            continue
        ov = verses_for(words[s:e], joined)
        where = ", ".join(refs[i][0] for i in ov[:2]) if ov else "several verses"
        others.append(f"«{' '.join(words[s:e])}» ({where})")
    return vix, len(vix), others


def bom_hits(p: dict, cfg: dict) -> list[dict]:
    """Every pre-Christian New Testament-only hit outside quotation: paragraph words and span."""
    w = cfg["lab"]["new_testament_wording"]
    allowed = p["allowed"][w["bg_max_share"]]
    books = set(w["before_books"]) | set(w["ether_books"])
    labels = {r["seq"]: r for r in map(json.loads, nw.LABELS.read_text().splitlines())
              if r["kind"] == "body"}  # fmt: skip
    res = []
    for r in map(json.loads, nw.EDITION.read_text().splitlines()):
        lab = labels.get(r["seq"])
        if lab is None or r["book"] not in books:
            continue
        for k, (quoted, words) in enumerate(nw.pieces(r["book"], lab["chapter_1830"],
                                                      nw.tokens(r["text"]))):  # fmt: skip
            if quoted:
                continue
            runs = hits_of(words, p["uni"], p["sizes"], allowed)
            for s, e, _g in runs:
                res.append({"id": f"bom|{r['seq']}|{k}|{s}", "words": words, "a": s, "b": e,
                            "runs": runs})  # fmt: skip
    return res


def rows_for(cfg: dict, ids: set[str]) -> dict[str, dict]:
    """Registry rows with their catalog fields (text path), as ``lab.ntwording.draw`` makes."""
    from lab import door

    cat = door.catalog(ids)
    return {r["work_id"]: {**cat[r["work_id"]], **r} for r in nw.eligible(cfg, lambda r: True)
            if r["work_id"] in ids and r["work_id"] in cat}  # fmt: skip


def sermon_hits(p: dict, cfg: dict, n: int, seed: int) -> list[dict]:
    """``n`` hits drawn by seed from the 300 sermons' New Testament-only hits."""
    w = cfg["lab"]["new_testament_wording"]
    allowed = p["allowed"][w["bg_max_share"]]
    pool = []
    for wid, (_n, matches, _y) in sorted(p["sermons"]["done"].items()):
        nts = [(pos, pos + k, g) for pos, k, g in matches
               if allowed[g] and p["uni"].masks[g] & p["uni"].NT
               and not p["uni"].masks[g] & p["uni"].OT]  # fmt: skip
        pool += [(wid, s, e) for s, e, _g in nw.merge_runs(nts)]
    pick = random.Random(f"{seed}:sermons").sample(pool, min(n, len(pool)))
    rows = rows_for(cfg, {x[0] for x in pick})
    res = []
    for wid, s, e in pick:
        words = nw.read_words(rows[wid], p["cap"])
        lo, hi = max(0, s - 400), min(len(words), e + 400)
        win = words[lo:hi]
        runs = hits_of(win, p["uni"], p["sizes"], allowed)
        res.append({"id": f"sermon|{wid}|{s}", "words": win, "a": s - lo, "b": e - lo,
                    "runs": runs})  # fmt: skip
    return res


def known_items(p: dict, cfg: dict, refs, joined) -> list[dict]:
    """Frederick's cases as questions of the same form (the paragraph found by phrase)."""
    w = cfg["lab"]["new_testament_wording"]
    g = w["grades"]
    allowed = p["allowed"][w["bg_max_share"]]
    paras = [nw.tokens(r["text"]) for r in map(json.loads, nw.EDITION.read_text().splitlines())]
    ref_ix = {r[0]: i for i, r in enumerate(refs)}
    res = []
    for k, case in enumerate(KNOWN):
        find, mark = nw.tokens(case["find"]), nw.tokens(case["mark"])
        hit = [ws for ws in paras if " ".join(find) in " ".join(ws)]
        if not hit:
            raise SystemExit(f"known case not found in the 1830 text: {case['case']}")
        words = hit[0]
        a = next((i for i in range(len(words)) if words[i : i + len(mark)] == mark), None)
        if a is None:
            raise SystemExit(f"marked words not in the paragraph: {case['case']}")
        b = a + len(mark)
        runs = hits_of(words, p["uni"], p["sizes"], allowed)
        _vix, _n, others = describe_hit(words, a, b, runs, joined, refs)
        vix = [ref_ix[v] for v in case["verses"]]
        n_hold = max(len(verses_holding(mark, joined)), 1)
        res.append({"id": f"known|{k}", "case": case["case"], "accept": case["accept"],
                    "prompt": item_prompt(words, a, b, vix, n_hold, others, refs, g)})  # fmt: skip
    return res


def jobs(cfg: dict) -> dict:
    w = cfg["lab"]["new_testament_wording"]
    g = w["grades"]
    nw.IN_USE.clear()
    nw.IN_USE.update(nw.quoted_set(cfg))
    p = nw.prepare(cfg)
    refs, joined = nt_verses()
    pool = bom_hits(p, cfg)
    rng = random.Random(f"{g['seed']}:book")
    book = rng.sample(pool, min(g["sample_book"], len(pool)))
    ser = sermon_hits(p, cfg, g["sample_sermons"], g["seed"])
    items = []
    for x in book + ser:
        vix, n_hold, others = describe_hit(x["words"], x["a"], x["b"], x["runs"], joined, refs)
        items.append({"id": x["id"], "prompt": item_prompt(x["words"], x["a"], x["b"], vix,
                                                           n_hold, others, refs, g)})  # fmt: skip
    known = known_items(p, cfg, refs, joined)
    allq = [{"id": x["id"], "prompt": x["prompt"]} for x in known] + items
    random.Random(f"{g['seed']}:order").shuffle(allq)
    out(JOBS).write_text("".join(json.dumps(j) + "\n" for j in allq))
    out(CARD / "known_cases.json").write_text(
        json.dumps([{k: x[k] for k in ("id", "case", "accept")} for x in known], indent=1) + "\n"
    )
    return {"quotation_list": w.get("quotation_list"), "book_hits_pool": len(pool),
            "book_sample": len(book), "sermon_sample": len(ser), "known": len(known),
            "jobs": len(allq)}  # fmt: skip


def second_jobs() -> dict:
    js = _load(JOBS)
    out(JOBS2).write_text("".join(json.dumps(j) + "\n" for j in js))
    return {"jobs": len(js)}


# ------------------------------------------------------------------------------ scoring
def wilson(k: int, n: int, z: float = 1.96) -> list[float] | None:
    if not n:
        return None
    ph = k / n
    den = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / den
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return [round(c - h, 4), round(c + h, 4)]


def kappa(a: list[str], b: list[str], weighted: bool = False) -> float | None:
    """Cohen's kappa over the four grades; linear weights by distance if ``weighted``."""
    n = len(a)
    if not n:
        return None
    ix = {g: i for i, g in enumerate(GRADES)}
    k = len(GRADES)

    def wgt(i, j):
        return 1 - abs(i - j) / (k - 1) if weighted else float(i == j)

    po = sum(wgt(ix[x], ix[y]) for x, y in zip(a, b, strict=True)) / n
    pa = [sum(1 for x in a if x == g) / n for g in GRADES]
    pb = [sum(1 for y in b if y == g) / n for g in GRADES]
    pe = sum(wgt(i, j) * pa[i] * pb[j] for i in range(k) for j in range(k))
    return round((po - pe) / (1 - pe), 4) if pe < 1 else None


def shares(xs: list[str]) -> dict:
    n = len(xs)
    res: dict = {"n": n}
    for g in GRADES:
        k = xs.count(g)
        res[g.lower()] = {"k": k, "share": round(k / n, 4) if n else None, "ci95": wilson(k, n)}
    return res


def score(cfg: dict, first: Path = ANSWERS, second: Path = ANSWERS2, parser=None,
          jobs_file: Path = JOBS) -> dict:  # fmt: skip
    g = cfg["lab"]["new_testament_wording"]["grades"]
    ans = answers_in(first, parser)
    ids = [j["id"] for j in _load(jobs_file)]
    known = json.loads((CARD / "known_cases.json").read_text())
    kres = [{"case": x["case"], "accept": x["accept"], "answer": ans.get(x["id"]),
             "inside": ans.get(x["id"]) in x["accept"]} for x in known]  # fmt: skip
    open_ = [i for i in ids if not ans.get(i)]
    chk = {"cases": kres, "inside": sum(x["inside"] for x in kres), "bar": g["known_bar"],
           "open": len(open_)}  # fmt: skip
    chk["passed"] = not open_ and chk["inside"] >= g["known_bar"]
    res: dict = {"judging": f"simulated judging by an AI model (lab.judge, model {g['model']}); "
                 "the text is never named", "known_answer": chk}  # fmt: skip
    if open_:
        res["stopped"] = "not complete"
        return res
    if not chk["passed"]:
        # card addendum 2a (post hoc): reported, but not as Frederick's grades
        res["label"] = ("a model's grading by Frederick's criteria, NOT calibrated to his grades: "
                        "the known-answer check missed (card addendum 2a)")  # fmt: skip
    book = [ans[i] for i in ids if i.startswith("bom|")]
    ser = [ans[i] for i in ids if i.startswith("sermon|")]
    res["book_sample"] = shares(book)
    res["sermon_sample"] = shares(ser)
    pool = json.loads((CARD / "pool.json").read_text())["book_hits_pool"] if (
        CARD / "pool.json").exists() else None  # fmt: skip
    if pool:
        res["book_hits_pool"] = pool
        res["book_pool_split"] = {x: round(res["book_sample"][x]["share"] * pool)
                                  for x in ("precise", "probable", "possible", "none")}  # fmt: skip
    two = answers_in(second, parser)
    if two:
        both = [i for i in ids if ans.get(i) and two.get(i) and not i.startswith("known|")]
        a, b = [ans[i] for i in both], [two[i] for i in both]
        res["second_reading"] = {
            "model": g["second_model"], "read_by_both": len(both),
            "open": len([i for i in ids if not two.get(i)]),
            "kappa": kappa(a, b), "kappa_linear_weighted": kappa(a, b, weighted=True),
            "exact_agreement": round(sum(x == y for x, y in zip(a, b, strict=True)) / len(a), 4)
            if a else None,
            "known_inside_second_model": sum(two.get(x["id"]) in x["accept"] for x in known),
            "known_second_model": [two.get(x["id"]) for x in known],
            "book_sample_second_model": shares([two[i] for i in both if i.startswith("bom|")]),
            "sermon_sample_second_model": shares([two[i] for i in both
                                                   if i.startswith("sermon|")]),
        }  # fmt: skip
    return res


# ------------------------------------------------------------- second design: criteria counted
# Card addendum 2c (post hoc): the model marks each of Frederick's five criteria; the grade is set
# by rule from the count, as in his worked cases.
JOBS_C = CARD / "jobs_criteria.jsonl"
ANSWERS_C = CARD / "answers_criteria.jsonl"
ANSWERS_C2 = CARD / "answers_criteria_second.jsonl"
CRITERIA_OUT = nw.OUT / "grades_criteria.json"
CRITERIA_ASK = (
    "Judge the marked words by Nicholas Frederick's method (2015) for interactions between a text "
    "and the New Testament. For each of his five criteria, say whether this case meets it:\n"
    "1. shared terminology: the text shares distinctive wording with the New Testament passage;\n"
    "2. dissimilarity: the shared phrase is rare in the New Testament, not common biblical "
    "language;\n3. proximity: other phrases from the same New Testament passage or chapter "
    "appear close by in the text;\n4. sequence: those phrases come in the same order as in the "
    "New Testament;\n5. context: the text and the New Testament passage share a subject or "
    "setting.\n\nAnswer on the first line with exactly five letters, Y or N, separated by "
    "spaces, in that order (for example: Y N N N Y), then one sentence."
)


def grade_of_count(n: int) -> str:
    return "PRECISE" if n >= 4 else "PROBABLE" if n == 3 else "POSSIBLE" if n == 2 else "NONE"


def parse_criteria(reply: str) -> str | None:
    m = re.match(r"\W*([YN])\W+([YN])\W+([YN])\W+([YN])\W+([YN])\b", reply.strip(), re.I)
    if not m:
        return None
    return grade_of_count(sum(x.upper() == "Y" for x in m.groups()))


def criteria_jobs() -> dict:
    """The same 308 questions, asking for the five criteria instead of a grade."""
    res = []
    for j in _load(JOBS):
        head = j["prompt"].split("Judge the marked words by Nicholas Frederick")[0]
        res.append({"id": j["id"], "prompt": head + CRITERIA_ASK})
    out(JOBS_C).write_text("".join(json.dumps(j) + "\n" for j in res))
    return {"jobs": len(res)}


# ------------------------------------------------------------------------------ paraphrase
def thomson_text(name: str) -> str:
    return (THOMSON / name / "text.txt").read_text("utf-8", "replace")


def windows(words: list[str], size: int) -> list[str]:
    return [" ".join(words[i : i + size]) for i in range(0, len(words) - size + 1, size)]


_MODEL: list = []


def embed(texts: list[str], cfg: dict, question: bool = False):
    """``lab.passages.embed`` with the model loaded once per run."""
    from semantic.index import _model

    if not _MODEL:
        _MODEL.append(_model(cfg))
    vec = _MODEL[0].encode([" ".join(t.split()) for t in texts], normalize_embeddings=True,
                           convert_to_numpy=True, show_progress_bar=False)  # fmt: skip
    return vec.astype("float32")


def lean_of(texts: list[str], nt_vec, ot_vec, cfg: dict):
    import numpy as np

    if not texts:
        return np.zeros(0)
    v = embed(texts, cfg, question=False)
    return (v @ nt_vec.T).max(axis=1) - (v @ ot_vec.T).max(axis=1)


def auc(pos: list[float], neg: list[float]) -> float:
    return nw.auc(pos, neg)


def paraphrase(cfg: dict) -> dict:
    """Paraphrase windows per 10,000 words, threshold fixed on Thomson before the book."""
    import numpy as np

    w = cfg["lab"]["new_testament_wording"]
    q = w["paraphrase"]
    size = q["window_words"]
    rows = [json.loads(x) for x in nw.KJV.read_text().splitlines()]
    nt_vec = embed([r["text"] for r in rows if r["section"] == "NT"], cfg, question=False)
    ot_vec = embed([r["text"] for r in rows if r["section"] != "NT"], cfg, question=False)
    # the known answer: Thomson's New Testament against his Septuagint Old Testament
    nt_raw = thomson_text(q["thomson_nt"])
    nt_raw = nt_raw[nt_raw.index(q["nt_start"]) :]
    t_nt = windows(nw.tokens(nt_raw), size)
    t_ot = [x for name in q["thomson_ot"] for x in windows(nw.tokens(thomson_text(name)), size)]
    rng = random.Random(f"{w['grades']['seed']}:thomson")
    t_nt = rng.sample(t_nt, min(len(t_nt), q["max_words"] // size))
    t_ot = rng.sample(t_ot, min(len(t_ot), q["max_words"] // size))
    l_nt, l_ot = lean_of(t_nt, nt_vec, ot_vec, cfg), lean_of(t_ot, nt_vec, ot_vec, cfg)
    thr = float(np.percentile(l_ot, q["known_percentile"]))
    flagged_nt = float((l_nt >= thr).mean())
    a = auc(l_nt.tolist(), l_ot.tolist())
    chk = {"thomson_nt_windows": len(t_nt), "thomson_ot_windows": len(t_ot),
           "threshold": round(thr, 4), "auc": round(a, 4), "auc_bar": q["known_auc_bar"],
           "thomson_nt_flagged": round(flagged_nt, 4), "flag_bar": q["known_flag_bar"],
           "thomson_ot_flagged": round(float((l_ot >= thr).mean()), 4)}  # fmt: skip
    chk["passed"] = a >= q["known_auc_bar"] and flagged_nt >= q["known_flag_bar"]
    res: dict = {"card": str(CARD / "card.md") + " (part 3)", "known_answer": chk,
                 "model": cfg["semantic"]["index_model"]}  # fmt: skip
    if not chk["passed"]:
        res["stopped"] = "the known-answer check missed its bar; nothing else is scored"
        return res
    p = nw.prepare(cfg)
    allowed = p["allowed"][w["bg_max_share"]]

    def score_words(words: list[str]) -> dict:
        wins = [words[i : i + size] for i in range(0, len(words) - size + 1, size)]
        if not wins:
            return {"words": 0, "windows": 0}
        lean = lean_of([" ".join(x) for x in wins], nt_vec, ot_vec, cfg)
        exact = [bool(hits_of(x, p["uni"], p["sizes"], allowed)) for x in wins]
        para = [bool(lv >= thr) and not e for lv, e in zip(lean, exact, strict=True)]
        n = len(wins) * size
        return {"words": n, "windows": len(wins), "paraphrase_windows": sum(para),
                "paraphrase_per_10k": round(sum(para) / n * 1e4, 3),
                "flagged_with_exact": sum(bool(lv >= thr) and e
                                          for lv, e in zip(lean, exact, strict=True)),
                "share_flagged": round(float((lean >= thr).mean()), 4)}  # fmt: skip

    # the book, by section, outside quotation (the list in use)
    nw.IN_USE.clear()
    nw.IN_USE.update(nw.quoted_set(cfg))
    labels = {r["seq"]: r for r in map(json.loads, nw.LABELS.read_text().splitlines())
              if r["kind"] == "body"}  # fmt: skip
    groups: dict[str, list[str]] = {}
    for r in map(json.loads, nw.EDITION.read_text().splitlines()):
        lab = labels.get(r["seq"])
        if lab is None:
            continue
        tg = nw.time_group(r["book"], w)
        for quoted, words in nw.pieces(r["book"], lab["chapter_1830"], nw.tokens(r["text"])):
            if not quoted and tg:
                groups.setdefault(tg, []).extend(words)
    res["book"] = {k: score_words(v) for k, v in sorted(groups.items())}
    pre = groups.get("before", []) + groups.get("ether", [])
    res["book"]["pre_christian"] = score_words(pre)
    post = groups.get("visit", []) + groups.get("after", [])
    res["book"]["visit_and_after"] = score_words(post)
    a_, b_ = res["book"]["pre_christian"], res["book"]["visit_and_after"]
    res["step_3_nephi_onward"] = round(b_["paraphrase_per_10k"] / a_["paraphrase_per_10k"], 3) \
        if a_.get("paraphrase_per_10k") else None  # fmt: skip
    # baselines, each read to max_words
    cap = q["max_words"]
    named = nw.named_texts(cfg)
    named.pop("_missing", None)
    res["named"] = {}
    for group, texts in sorted(named.items()):
        for k, text in sorted(texts.items()):
            words = nw.tokens(text)[:cap]
            if len(words) >= w["bible_style_min_words"]:
                res["named"].setdefault(group, {})[k] = score_words(words)
    style = [v["paraphrase_per_10k"] for v in res["named"].get("bible_style", {}).values()]
    res["bible_style_median"] = nw.quantiles(style)["p50"] if style else None
    ser = []
    rows_by = rows_for(cfg, set(p["sermons"]["done"]))
    for wid in sorted(p["sermons"]["done"]):
        words = nw.read_words(rows_by[wid], cap) if wid in rows_by else None
        if words:
            ser.append(score_words(words)["paraphrase_per_10k"])
    non = []
    rows_by = rows_for(cfg, set(p["non"]["done"]))
    for wid in sorted(p["non"]["done"]):
        words = nw.read_words(rows_by[wid], cap) if wid in rows_by else None
        if words:
            non.append(score_words(words)["paraphrase_per_10k"])
    res["sermons"] = nw.quantiles(ser)
    res["non_religious"] = nw.quantiles(non)
    res["pre_christian_percentile_among_sermons"] = nw.percentile_of(a_["paraphrase_per_10k"], ser)
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument(
        "cmd", choices=["jobs", "second", "score", "paraphrase", "criteria", "score-criteria"]
    )
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "jobs":
        res = jobs(cfg)
        out(CARD / "pool.json").write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps(res, indent=1))
    elif a.cmd == "second":
        print(json.dumps(second_jobs(), indent=1))
    elif a.cmd == "criteria":
        print(json.dumps(criteria_jobs(), indent=1))
    elif a.cmd == "score-criteria":
        res = score(cfg, ANSWERS_C, ANSWERS_C2, parse_criteria, JOBS_C) | config.stamp()
        res["design"] = "card addendum 2c: five criteria marked, grade by count (post hoc)"
        out(CRITERIA_OUT).write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps(res, indent=1)[:5000])
    elif a.cmd == "score":
        res = score(cfg) | config.stamp()
        out(GRADES_OUT).write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps(res, indent=1)[:5000])
    else:
        res = paraphrase(cfg) | config.stamp()
        out(PARA_OUT).write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps(res, indent=1)[:5000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
