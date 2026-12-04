"""BOM-132, What's left: the habit list, a blind reading of the top-50 table, paraphrase set aside.

Follows design 3 of ``lab.hebrewvocab`` (words outside the King James Old Testament, 5,000-word
blocks), on the card addendum
``data/private/lab/owner/2026-12-04-hebrew-vocabulary-whats-left/card.md`` (written before any of
this ran):

* **A. Habits.** Candidate English words the King James Old Testament never has; two models
  (sonnet, then opus blind) say whether the Hebrew Bible puts each meaning in one word, a fixed
  phrase (with the King James phrase), or not at all. A habit is listed when both say phrase and
  the phrase is in the King James Old Testament at least three times. Each text's single word
  against the phrase.
* **B. Top-50.** The table's 50 words classed blind by the same two models (genuine, spelling,
  form, noise); design 3's medians again with the agreed non-genuine words read as inside.
* **C. Paraphrase.** Windows nearer an Old Testament verse than any New Testament verse by a
  threshold fixed on Thomson's translations are set aside; design 3's medians again.

Every model answer is **simulated judging by an AI model** (``lab.judge``). The output holds words,
counts, rates and kappa; no passages.

Usage::

    python -m lab.hebrewvocab2 jobs         # A and B questions -> the private card folder
    python -m lab.hebrewvocab2 paraphrase   # C (index model; about 20 minutes)
    python -m lab.hebrewvocab2 score        # -> .../hebrew_vocabulary/whats_left.json
"""

from __future__ import annotations

import argparse
import json
import random
import statistics
from collections import Counter, defaultdict
from pathlib import Path

from lab import hebrewvocab as HV
from lab import ntwording as NT
from lab.paths import out
from metadata import config

CARD = Path("data/private/lab/owner/2026-12-04-hebrew-vocabulary-whats-left")
RESULT = HV.OUT / "whats_left.json"
HABIT = ("SINGLE", "PHRASE", "NONE")
TOP = ("GENUINE", "SPELLING", "FORM", "NOISE")

PROMPT_HABIT = """For each English word below, take its ordinary meaning in English around 1800. \
How does the Hebrew Bible (the Old Testament in Hebrew) express that meaning?

SINGLE - Hebrew has one word for it.
PHRASE - Hebrew says it with a fixed phrase of two or more words, which the King James Old \
Testament renders word for word. Give the King James Old Testament's English for that phrase, as \
it is printed there (for example, for "stepmother": father's wife).
NONE - the meaning does not occur in the Hebrew Bible.

Words:
{words}

Reply with one line per word, in the same order, and nothing else, each in one of these forms:
word | SINGLE
word | PHRASE | the King James phrase
word | NONE"""

PROMPT_TOP = """Each English word below was counted as a word the King James Old Testament never \
uses, in a book printed in 1830 (the count leaves out names). Class each word:

GENUINE - an ordinary English word whose form the King James Old Testament does not have.
SPELLING - a spelling or word-division variant of a form the King James Old Testament has \
(for example "forever" for "for ever").
FORM - an inflection or derived form of a word the King James Old Testament has, which a word \
count could miss.
NOISE - a scanning error, a fragment, an abbreviation, or a name.

Words:
{words}

Reply with one line per word, in the same order, and nothing else, in this form: word | CLASS"""


def settings(cfg: dict) -> dict:
    return cfg["lab"]["hebrew_vocabulary2"]


def kappa(a: list[str], b: list[str]) -> float | None:
    n = len(a)
    if not n:
        return None
    cats = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return round((po - pe) / (1 - pe), 4) if pe < 1 else None


def parse_lines(reply: str, words: list[str], classes: tuple[str, ...]) -> dict | None:
    """word -> (class, phrase or None); None when any word is missing or unreadable."""
    got = {}
    for line in (reply or "").splitlines():
        parts = [p.strip() for p in line.strip().strip("-*").split("|")]
        if len(parts) < 2:
            continue
        w, c = parts[0].lower().strip("\"'` "), parts[1].upper().strip(" .")
        if c in classes:
            got[w] = (c, parts[2].strip().strip("\"'`").lower() if len(parts) > 2 else None)
    return got if all(w in got for w in words) else None


# ----------------------------------------------------------------------------- texts


def bom_parts(cfg: dict) -> dict[str, str]:
    bom = HV.bom_texts(cfg["lab"]["new_testament_wording"])
    every = bom.pop("_all")
    pre = "\n".join(v for k, v in bom.items() if k.startswith("book:"))
    return {"pre": pre, "three_nephi": bom["3_nephi_outside_quotation"], "_all": every}


def names_for(cfg: dict, ctx: dict) -> set[str]:
    return ctx["kjv_names"] | HV.bom_names(cfg)


# ----------------------------------------------------------------------------- A: candidates


class Folder:
    """Groups word forms that share a concordance lookup key (parent, parents)."""

    def __init__(self, min_stem: int):
        self.min_stem = min_stem
        self.head: dict[str, str] = {}

    def group(self, words: list[str]) -> dict[str, list[str]]:
        parent = {w: w for w in words}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        by_key: dict[str, str] = {}
        for w in sorted(words, key=lambda x: (len(x), x)):
            for k in HV.keys(w, self.min_stem):
                if k in by_key:
                    a, b = find(w), find(by_key[k])
                    if a != b:
                        parent[max(a, b, key=lambda x: (len(x), x))] = min(
                            a, b, key=lambda x: (len(x), x)
                        )
                else:
                    by_key[k] = w
        res: dict[str, list[str]] = defaultdict(list)
        for w in words:
            res[find(w)].append(w)
        return {h: sorted(v) for h, v in res.items()}


def candidates(cfg: dict, ctx: dict) -> dict[str, list[str]]:
    s = settings(cfg)
    conc, lex = ctx["conc"], ctx["lexicon"]
    parts = bom_parts(cfg)
    names = names_for(cfg, ctx) | HV.text_names(parts["_all"], ctx["webster"])
    bom = Counter(w for w in HV.tokens(parts["pre"]) if w not in names)
    nt = Counter()
    for c in conc.codes:
        if conc.section[c] != "OT":
            nt.update(w for w in conc.words[c] if w not in ctx["kjv_names"])

    def outside(w: str) -> bool:
        return w in lex and not conc.in_ot(w)

    pool = {w for w, n in bom.items() if n >= s["min_bom"] and outside(w)}
    pool |= {w for w, n in nt.items() if n >= s["min_nt"] and outside(w)}
    pool |= set(s["known"])
    return Folder(ctx["w"]["min_stem"]).group(sorted(pool))


def batches(words: list[str], size: int) -> list[list[str]]:
    return [words[i : i + size] for i in range(0, len(words), size)]


def jobs(cfg: dict) -> dict:
    s = settings(cfg)
    ctx = HV.prepare(cfg)
    groups = candidates(cfg, ctx)
    heads = sorted(groups)
    random.Random(s["seed"]).shuffle(heads)
    habit = [
        {"id": f"habit:{k}", "words": b, "prompt": PROMPT_HABIT.format(words="\n".join(b))}
        for k, b in enumerate(batches(heads, s["batch"]))
    ]
    top = [
        x["word"] for x in json.loads((HV.OUT / "result3.json").read_text())["top_outside_words"]
    ]
    tops = [
        {"id": f"top:{k}", "words": b, "prompt": PROMPT_TOP.format(words="\n".join(b))}
        for k, b in enumerate(batches(top, 25))
    ]
    out(CARD / "groups.json").write_text(json.dumps(groups, indent=1) + "\n")
    for name, js in (("habit", habit), ("top", tops)):
        out(CARD / f"jobs_{name}.jsonl").write_text(
            "".join(json.dumps({"id": j["id"], "prompt": j["prompt"]}) + "\n" for j in js)
        )
        out(CARD / f"words_{name}.json").write_text(
            json.dumps({j["id"]: j["words"] for j in js}, indent=1) + "\n"
        )
    return {
        "candidate_headwords": len(heads),
        "habit_questions": len(habit),
        "top_questions": len(tops),
    }


def answers(stage: str, model: str) -> dict[str, tuple[str, str | None]]:
    words = json.loads((CARD / f"words_{stage}.json").read_text())
    classes = HABIT if stage == "habit" else TOP
    path = CARD / f"answers_{stage}_{model}.jsonl"
    res = {}
    for line in path.read_text().splitlines() if path.exists() else []:
        if line.strip():
            r = json.loads(line)
            got = parse_lines(r["reply"], words[r["id"]], classes)
            if got:
                res.update({w: got[w] for w in words[r["id"]]})
    return res


def readable_only(stage: str, model: str) -> dict:
    """Drop answers missing a word (asked again by lab.judge); kept beside as *_unreadable."""
    words = json.loads((CARD / f"words_{stage}.json").read_text())
    classes = HABIT if stage == "habit" else TOP
    path = CARD / f"answers_{stage}_{model}.jsonl"
    if not path.exists():
        return {"kept": 0, "set_aside": 0}
    keep, bad = [], []
    for line in path.read_text().splitlines():
        if line.strip():
            r = json.loads(line)
            ok = parse_lines(r["reply"], words[r["id"]], classes) is not None
            (keep if ok else bad).append(line)
    if bad:
        with out(path.with_name(path.stem + "_unreadable.jsonl")).open("a") as fh:
            fh.write("".join(x + "\n" for x in bad))
        tmp = path.with_suffix(".tmp")
        out(tmp).write_text("".join(x + "\n" for x in keep))
        tmp.replace(path)
    return {"kept": len(keep), "set_aside": len(bad)}


# ----------------------------------------------------------------------------- A: counting


def ngram_count(toks: list[str], phrase: list[str]) -> int:
    k = len(phrase)
    if not k:
        return 0
    first = phrase[0]
    return sum(1 for i, t in enumerate(toks) if t == first and toks[i : i + k] == phrase)


class Counts:
    """Per text: single-word and phrase counts for every listed habit."""

    def __init__(self, habits: dict[str, dict], min_stem: int):
        self.habits = habits
        self.min_stem = min_stem
        self.key_to: dict[str, set[str]] = defaultdict(set)
        for h, v in habits.items():
            for w in v["forms"]:
                self.key_to[w].add(h)
        self._cache: dict[str, set[str]] = {}

    def of(self, w: str) -> set[str]:
        if w not in self._cache:
            hs: set[str] = set()
            for k in HV.keys(w, self.min_stem):
                hs |= self.key_to.get(k, set())
            self._cache[w] = hs
        return self._cache[w]

    def count(self, text: str) -> dict:
        toks = HV.tokens(text)
        single: Counter = Counter()
        for t in toks:
            for h in self.of(t):
                single[h] += 1
        res = {}
        for h, v in self.habits.items():
            ph = sum(ngram_count(toks, p) for p in v["phrases"])
            res[h] = {"single": single[h], "phrase": ph}
        tot_s = sum(r["single"] for r in res.values())
        tot_p = sum(r["phrase"] for r in res.values())
        return {
            "words": len(toks),
            "single_total": tot_s,
            "phrase_total": tot_p,
            "single_share": round(tot_s / (tot_s + tot_p), 4) if tot_s + tot_p else None,
            "habits_single_ahead": sum(1 for r in res.values() if r["single"] > r["phrase"]),
            "habits_phrase_ahead": sum(1 for r in res.values() if r["phrase"] > r["single"]),
            "habits_used": sum(1 for r in res.values() if r["single"] + r["phrase"]),
            "by_habit": res,
        }


def habit_list(cfg: dict, ctx: dict) -> dict:
    s = settings(cfg)
    groups = json.loads((CARD / "groups.json").read_text())
    a, b = answers("habit", s["first_model"]), answers("habit", s["second_model"])
    both = sorted(w for w in groups if w in a and w in b)
    ot_toks = [t for c in ctx["conc"].codes if ctx["conc"].section[c] == "OT"
               for t in HV.tokens("\n".join(ctx["conc"].text[c]))]  # fmt: skip
    habits, rows = {}, []
    for w in both:
        (ca, pa), (cb, pb) = a[w], b[w]
        row = {"word": w, "first": ca, "second": cb}
        if ca == cb == "PHRASE":
            ok = []
            for p in {pa, pb} - {None}:
                n = ngram_count(ot_toks, HV.tokens(p))
                row.setdefault("phrases", {})[p] = n
                if n >= s["min_ot_phrase"]:
                    ok.append(HV.tokens(p))
            if ok:
                habits[w] = {"forms": groups[w], "phrases": [list(x) for x in ok]}
                row["listed"] = True
        rows.append(row)
    head = {w: h for h, ws in groups.items() for w in ws}
    known = {
        k: {
            "asked_as": head.get(k),
            "first": a.get(head.get(k, k)),
            "second": b.get(head.get(k, k)),
            "passes": all(
                x is not None and x[0] == "PHRASE" and x[1] and _close(x[1], want)
                for x in (a.get(head.get(k, k)), b.get(head.get(k, k)))
            ),
        }
        for k, want in s["known"].items()
    }
    # Post hoc (after the first model missed the known answers): the second model alone.
    opus_only = {}
    for w in both:
        cb, pb = b[w]
        if cb == "PHRASE" and pb and ngram_count(ot_toks, HV.tokens(pb)) >= s["min_ot_phrase"]:
            opus_only[w] = {"forms": groups[w], "phrases": [HV.tokens(pb)]}
    return {
        "candidates": len(groups),
        "answered_by_both": len(both),
        "kappa": kappa([a[w][0] for w in both], [b[w][0] for w in both]),
        "first_counts": dict(Counter(a[w][0] for w in both)),
        "second_counts": dict(Counter(b[w][0] for w in both)),
        "known_answers": known,
        "known_passed": all(v["passes"] for v in known.values()),
        "listed": habits,
        "listed_second_model_only_post_hoc": opus_only,
        "rows": rows,
    }


def _close(got: str, want: str) -> bool:
    g, w = HV.tokens(got), HV.tokens(want)
    return g == w or set(w) <= set(g)


def texts_for_counts(cfg: dict, ctx: dict) -> dict[str, str]:
    conc = ctx["conc"]
    res = {
        "kjv_ot": "\n".join("\n".join(conc.text[c]) for c in conc.codes if conc.section[c] == "OT"),
        "kjv_nt": "\n".join("\n".join(conc.text[c]) for c in conc.codes if conc.section[c] == "NT"),
    }
    yb = HV.ylt_books(cfg["lab"]["hebrew_vocabulary"]["design3"]["ylt"]) or {}
    res["young_ot"] = "\n".join(t for sec, t in yb.values() if sec == "OT")
    parts = bom_parts(cfg)
    res["book_of_mormon_before_christ"] = parts["pre"]
    res["book_of_mormon_3_nephi"] = parts["three_nephi"]
    groups, _missing = HV.control_texts(cfg)
    for g, items in groups.items():
        for n, t in items.items():
            res[f"{g}:{n}"] = t
    return res


def sermons_pooled(cfg: dict) -> str:
    w = cfg["lab"]["hebrew_vocabulary"]
    parts = []
    for row in HV.sermon_rows(cfg):
        try:
            parts.append(" ".join(HV.tokens(NT.door.text_of(row))[: w["max_words_per_work"]]))
        except OSError:
            continue  # not attempted
    return "\n".join(parts)


# ----------------------------------------------------------------------------- B and C: medians


def medians(cfg: dict, ctx: dict, drop: dict[str, list[bool]] | None = None) -> dict:
    """Design 3's block medians for the book and the named controls (sermons not recomputed).
    ``drop``: per text, a flag per window of ``window_words`` tokens to set aside."""
    s = settings(cfg)
    size = ctx["w"]["design2"]["block_words"]
    base = names_for(cfg, ctx)
    parts = bom_parts(cfg)
    every = parts["_all"]

    def rates(name: str, pieces: list[str], names_from: str | None = None) -> tuple[list, int]:
        names = base | HV.text_names(names_from or "\n".join(pieces), ctx["webster"])
        rs, words = [], 0
        for i, t in enumerate(pieces):
            toks = HV.tokens(t)
            if drop is not None and f"{name}#{i}" in drop:
                flags = drop[f"{name}#{i}"]
                ww = s["window_words"]
                toks = [
                    x for j, x in enumerate(toks) if not (j // ww < len(flags) and flags[j // ww])
                ]
            kept, flag = HV.marks(toks, ctx["conc"], names, ctx["lexicon"])
            rs += HV.block_rates(flag, size)
            words += len(kept)
        return rs, words

    bom = HV.bom_texts(cfg["lab"]["new_testament_wording"])
    bom.pop("_all")
    pre_keys = sorted(k for k in bom if k.startswith("book:"))
    book_rates, book_words = [], 0
    for k in pre_keys:
        r, n = rates(k, [bom[k]], names_from=every)
        book_rates += r
        book_words += n
    res = {"book": HV.summary(book_rates, book_words), "controls": {}}
    pieces, _missing = HV.control_pieces(cfg)
    ctrl = {}
    for g, items in pieces.items():
        for n, ps in items.items():
            r, nw = rates(n, ps)
            ctrl[n] = r
            res["controls"][f"{g}:{n}"] = HV.summary(r, nw)
    from scipy.stats import mannwhitneyu

    w = ctx["w"]
    bars = {"jasher": "jasher_1840", "thomson_ot": "thomson_1808_ot", "josephus": w["josephus"]}
    tests = {}
    for label, name in bars.items():
        xs = ctrl.get(name, [])
        tests[label] = {
            "median": round(statistics.median(xs), 2) if xs else None,
            "p_book_greater": float(mannwhitneyu(book_rates, xs, alternative="greater").pvalue)
            if xs and book_rates
            else None,
        }
    bm = statistics.median(book_rates) if book_rates else None
    meds = [t["median"] for t in tests.values()]
    if bm is None or None in meds:
        answer = "not attempted"
    elif bm <= max(meds):
        answer = "within their range"
    elif all(t["p_book_greater"] < w["design2"]["alpha"] for t in tests.values()):
        answer = "more"
    else:
        answer = "cannot tell"
    res["verdict"] = {"answer": answer, "book_median": bm, "bars": tests}
    return res


def with_inside(ctx: dict, words: list[str]) -> None:
    """Read these word forms as inside the Old Testament from now on (in this ctx only)."""
    for w in words:
        ctx["conc"].keyed[w].add("ADDED")
        ctx["conc"].forms[w].add("ADDED")
    ctx["conc"]._cache.clear()


def top_reading(cfg: dict) -> dict:
    s = settings(cfg)
    words = [w for ws in json.loads((CARD / "words_top.json").read_text()).values() for w in ws]
    a, b = answers("top", s["first_model"]), answers("top", s["second_model"])
    both = [w for w in words if w in a and w in b]
    agreed = {w: a[w][0] for w in both if a[w][0] == b[w][0]}
    inside = sorted(w for w, c in agreed.items() if c != "GENUINE")
    return {
        "words": len(words),
        "answered_by_both": len(both),
        "kappa": kappa([a[w][0] for w in both], [b[w][0] for w in both]),
        "agreed": len(agreed),
        "agreed_counts": dict(Counter(agreed.values())),
        "by_word": {
            w: {"first": a.get(w, (None,))[0], "second": b.get(w, (None,))[0]} for w in words
        },
        "read_as_inside": inside,
    }


# ----------------------------------------------------------------------------- C: paraphrase


def paraphrase(cfg: dict) -> dict:
    """Flag windows nearer the Old Testament than the New by the Thomson threshold."""
    import numpy as np

    from lab import ntgrades as G

    s = settings(cfg)
    ww = s["window_words"]
    rows = [json.loads(x) for x in NT.KJV.read_text().splitlines()]
    ot_vec = G.embed([r["text"] for r in rows if r["section"] == "OT"], cfg)
    nt_vec = G.embed([r["text"] for r in rows if r["section"] == "NT"], cfg)
    q = cfg["lab"]["new_testament_wording"]["paraphrase"]

    def lean(texts: list[str]):
        if not texts:
            return np.zeros(0)
        v = G.embed(texts, cfg)
        return (v @ ot_vec.T).max(axis=1) - (v @ nt_vec.T).max(axis=1)

    def wins(toks: list[str]) -> list[str]:
        return [" ".join(toks[i : i + ww]) for i in range(0, len(toks), ww)]

    nt_raw = G.thomson_text(q["thomson_nt"])
    nt_raw = nt_raw[nt_raw.index(q["nt_start"]) :]
    t_nt = [x for x in wins(HV.tokens(nt_raw)) if len(x.split()) == ww]
    t_ot = [
        x
        for n in q["thomson_ot"]
        for x in wins(HV.tokens(G.thomson_text(n)))
        if len(x.split()) == ww
    ]
    rng = random.Random(f"{s['seed']}:thomson")
    t_nt = rng.sample(t_nt, min(len(t_nt), s["max_words"] // ww))
    t_ot = rng.sample(t_ot, min(len(t_ot), s["max_words"] // ww))
    l_nt, l_ot = lean(t_nt), lean(t_ot)
    thr = float(np.percentile(l_nt, s["known_percentile"]))
    a = NT.auc(l_ot.tolist(), l_nt.tolist())
    flagged_ot = float((l_ot >= thr).mean())
    chk = {
        "thomson_ot_windows": len(t_ot),
        "thomson_nt_windows": len(t_nt),
        "threshold": round(thr, 4),
        "auc": round(a, 4),
        "auc_bar": s["known_auc_bar"],
        "thomson_ot_flagged": round(flagged_ot, 4),
        "flag_bar": s["known_flag_bar"],
        "thomson_nt_flagged": round(float((l_nt >= thr).mean()), 4),
    }
    chk["passed"] = a >= s["known_auc_bar"] and flagged_ot >= s["known_flag_bar"]
    res: dict = {"known_answer": chk, "model": cfg["semantic"]["index_model"]}
    if not chk["passed"]:
        res["stopped"] = "the known-answer check missed its bar; nothing else is scored"
        return res
    drop: dict[str, list[bool]] = {}
    bom = HV.bom_texts(cfg["lab"]["new_testament_wording"])
    bom.pop("_all")
    todo = {k: [v] for k, v in bom.items() if k.startswith("book:")}
    pieces, _missing = HV.control_pieces(cfg)
    whole = {"thomson_1808_ot", "thomson_1808_nt"}
    for _g, items in pieces.items():
        for n, ps in items.items():
            if n not in whole:
                todo[n] = ps
    flagged: dict[str, dict] = {}
    for name, ps in todo.items():
        tot = fl = 0
        for i, t in enumerate(ps):
            ws = wins(HV.tokens(t))
            f = (lean(ws) >= thr).tolist() if ws else []
            drop[f"{name}#{i}"] = f
            tot += len(f)
            fl += sum(f)
        flagged[name] = {
            "windows": tot,
            "set_aside": fl,
            "share": round(fl / tot, 4) if tot else None,
        }
    out(CARD / "paraphrase_flags.json").write_text(json.dumps(drop) + "\n")
    res["set_aside"] = flagged
    pre = [v for k, v in flagged.items() if k.startswith("book:")]
    res["book_set_aside"] = {
        "windows": sum(v["windows"] for v in pre),
        "set_aside": sum(v["set_aside"] for v in pre),
    }
    return res


# ----------------------------------------------------------------------------- score


def score(cfg: dict) -> dict:
    ctx = HV.prepare(cfg)
    res: dict = {
        "card": str(CARD / "card.md"),
        "judging": "simulated judging by an AI model (sonnet, then opus blind); no person read "
        "anything",
    }
    hl = habit_list(cfg, ctx)
    res["A_habits"] = {k: v for k, v in hl.items() if not k.startswith("listed")}
    for key in ("listed", "listed_second_model_only_post_hoc"):
        res["A_habits"][key] = {
            h: {"forms": v["forms"], "phrases": [" ".join(p) for p in v["phrases"]]}
            for h, v in hl[key].items()
        }
    texts = texts_for_counts(cfg, ctx)
    texts["sermons_pooled"] = sermons_pooled(cfg)
    res["A_counts_status"] = (
        "a result: both known answers held for both models"
        if hl["known_passed"]
        else "a description, not a result: a known answer missed for at least one model"
    )
    pairs = [
        ("listed", "A_counts"),
        ("listed_second_model_only_post_hoc", "A_counts_second_model_only_post_hoc"),
    ]
    for key, name in pairs:
        cnt = Counts(hl[key], ctx["w"]["min_stem"]) if hl[key] else None
        res[name] = {n: cnt.count(t) for n, t in texts.items() if t} if cnt else None
    res["design3_again"] = medians(cfg, ctx)
    tr = top_reading(cfg)
    res["B_top50"] = tr
    ctx_b = HV.prepare(cfg)
    with_inside(ctx_b, tr["read_as_inside"])
    res["B_top50"]["medians_with_agreed_words_inside"] = medians(cfg, ctx_b)
    pp = CARD / "paraphrase.json"
    if pp.exists():
        para = json.loads(pp.read_text())
        res["C_paraphrase"] = para
        if "stopped" not in para:
            drop = json.loads((CARD / "paraphrase_flags.json").read_text())
            res["C_paraphrase"]["medians_with_paraphrase_set_aside"] = medians(cfg, ctx, drop)
    res["stamp"] = config.stamp()
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["jobs", "readable", "paraphrase", "score"])
    ap.add_argument("--stage", help="readable: habit or top")
    ap.add_argument("--model", help="readable: sonnet or opus")
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "jobs":
        print(json.dumps(jobs(cfg)))
    elif a.cmd == "readable":
        print(readable_only(a.stage, a.model))
    elif a.cmd == "paraphrase":
        res = paraphrase(cfg)
        out(CARD / "paraphrase.json").write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps({k: res[k] for k in res if k != "set_aside"}, indent=1))
    else:
        res = score(cfg)
        out(RESULT).write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps({k: res[k] for k in ("design3_again",)}, indent=1)[:3000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
