"""BOM-103, third design: the book's agenda of controversy, as a bundle, against eras of print.

Campbell (1831) said the Book of Mormon "decides all the great controversies" of New York in the
1820s and listed twenty. Each topic is old, so only the mix and the silences could date an
agenda. Step 1 replicates Campbell his way (is each of his twenty in the 1830 text, by a written
rule?) and adds the comparison he left out (are the same twenty present in religious print of
1640-1659, 1740-1769, Evans's American imprints of 1770-1799 and OCR print of 1815-1829?). Part A
then fixes a topic list from Campbell, the period surveys of sects (Pagitt 1645, Edwards 1646,
Hannah Adams 1801 and 1817, Evans 1807) and the issue, and gives every text a profile: the share
of its topic passages on each topic, silences included. Each text is compared with six eras of
religious print (reprints left out) by Jensen-Shannon distance, on equal seeded subsamples. The
known-answer check (era groups, old works reprinted late, the 1640s heresy catalogues, Joseph
Smith's revelations as a register control) comes first; the Book of Mormon is scored only if
every bar is met. The test card is ``data/private/lab/owner/2026-11-22-debates-redesign/card.md``;
settings are ``lab.debates3``. Outputs hold ids, topic names and numbers; no text (precision
samples and Part B questions, which quote passages, go to the private folder).

Usage::

    python -m lab.debates3 topics       # topic list, Campbell's twenty, survey support -> data/lab/debates/topics_v3.json
    python -m lab.debates3 scan         # every religious work 1640-1829: topic passages (resumes) -> data/corpus/lab/debates3/
    python -m lab.debates3 replicate    # step 1, Campbell his way -> data/lab/debates/replication_v3.json
    python -m lab.debates3 check        # Part A known-answer check -> data/lab/debates/check_v3.json
    python -m lab.debates3 run          # check, then (if passed) the book and controls -> data/lab/debates/result_v3.json
    python -m lab.debates3 precision    # rule-precision samples and judge jobs (not run) -> private folder
    python -m lab.debates3 precision-score  # read the judged precision answers -> data/lab/debates/precision_v3.json
    python -m lab.debates3 precision-agree  # a seeded sample of those questions for a second model (post hoc)
    python -m lab.debates3 secret-jobs  # the book's own secret-society catches, check and second model (private)
    python -m lab.debates3 secret-score # read them -> data/lab/debates/book_secret_v3.json
    python -m lab.debates3 scan-v4 [--passing]  # rescan with the rewritten rules (all, or those that pass) -> data/corpus/lab/debates3/
    python -m lab.debates3 precision-v4         # fresh precision questions for the rewritten rules (private) -> data/lab/debates/precision_v4.json
    python -m lab.debates3 precision-v4-score   # read them: which rules pass -> data/lab/debates/precision_v4.json
    python -m lab.debates3 check-v4 [--all]     # Part A rerun with the passing rules (or all 39) -> data/lab/debates/check_v4.json, result_v4.json
    python -m lab.debates3 partb        # Part B questions: reference writers, the book, the eras (private folder)
    python -m lab.debates3 partb-score  # read Part B answers -> data/lab/debates/partb_v4.json
    python -m lab.debates3 vogel        # Vogel 1993's anti-Universalist markers in the book and five bodies -> data/lab/debates/vogel_v4.json
"""  # noqa: E501

from __future__ import annotations

import argparse
import hashlib
import json
import re
import statistics
import subprocess
import time
import zlib
from collections import Counter
from pathlib import Path

import numpy as np

from lab import door, registry
from lab.debates import death_year
from lab.paths import FAST, LOGS, NOTES, REGISTRY, out
from metadata import config

OUT = REGISTRY / "debates"
SCAN = FAST / "debates3"
CARD = NOTES / "owner" / "2026-11-22-debates-redesign"
DELUSIONS = Path("data/corpus/lab/sources/debates/delusionsanalysi00camp/text.txt")
DELUSIONS_URL = "https://archive.org/details/delusionsanalysi00camp"
REVELATION_BOOK_1 = Path("data/private/candidates/js-1828-1829-revelations.jsonl")
TCP = Path("data/catalog/tcp.jsonl")
PRECISION_JOBS = CARD / "precision_jobs_v3.jsonl"
PRECISION_ANSWERS = CARD / "precision_answers_v3.jsonl"
AGREE_JOBS = CARD / "precision_agree_jobs_v3.jsonl"  # second model, seeded sample (post hoc)
AGREE_ANSWERS = CARD / "precision_agree_answers_v3.jsonl"
PRECISION_UNPARSED = LOGS / "debates3_precision_unparsed.jsonl"  # local, untracked: raw replies
JUDGING = "simulated judging by an AI model (lab.judge; one judge, no human reading)"
VOGEL = "replicated in vogel_v4.json (python -m lab.debates3 vogel; Metcalfe, ed., 1993, held)"


def settings(cfg: dict) -> dict:
    return cfg["lab"]["debates3"]


def settings_hash(cfg: dict) -> str:
    keys = {"debates3": settings(cfg), "semantic": cfg["semantic"],
            "bible_title": cfg["lab"]["debates"]["bible_title"],
            "genre": cfg["lab"]["debates"]["gallery_genre"]}  # fmt: skip
    return hashlib.sha256(json.dumps(keys, sort_keys=True).encode()).hexdigest()


def rules_hash(cfg: dict) -> str:
    """What the scan depends on: topic rules, min_hits and passage cutting."""
    d, s = settings(cfg), cfg["semantic"]
    keys = {"topics": d["topics"], "min_hits": d["min_hits"], "n": s["passage_words"],
            "min": s["min_passage_words"]}  # fmt: skip
    return hashlib.sha256(json.dumps(keys, sort_keys=True).encode()).hexdigest()[:12]


# ------------------------------------------------------------------------------------ topics
def compile_topics(topics: dict) -> list[tuple[str, list[tuple[re.Pattern, int]]]]:
    """Each group is a pattern (must match once) or ``[pattern, n]`` (at least n times; the
    rewritten rules of ``lab.debates3_v4``)."""
    return [(t, [(re.compile(g), 1) if isinstance(g, str) else (re.compile(g[0]), int(g[1]))
                 for g in groups]) for t, groups in topics.items()]  # fmt: skip


def norm(text: str) -> str:
    return " ".join(text.lower().split())


def topics_of(low: str, compiled: list, min_hits: int) -> list[int]:
    """Indices of the topics a normalised passage is on: every term group matches (at least its
    own minimum), and the terms match ``min_hits`` times in all."""
    found = []
    for i, (_, groups) in enumerate(compiled):
        total = 0
        for g, least in groups:
            c = sum(1 for _ in g.finditer(low))
            if c < least:
                break
            total += c
        else:
            if total >= min_hits:
                found.append(i)
    return found


def passages(text: str, n: int, min_words: int) -> list[str]:
    from semantic.index import spans

    return [norm(text[a:b]) for a, b, _ in spans(text, n, min_words)]


def scan_text(text: str, compiled: list, min_hits: int, n: int, min_words: int) -> dict:
    """Words, passage count and, for each topic passage, [position, topic indices...]."""
    ps = passages(text, n, min_words)
    hits = []
    for i, p in enumerate(ps):
        on = topics_of(p, compiled, min_hits)
        if on:
            hits.append([i, *on])
    return {"words": len(text.split()), "passages": len(ps), "hits": hits}


# ------------------------------------------------------------------------------------ pure numbers
def era_of(year: int | None, eras: dict) -> str | None:
    if year is None:
        return None
    for name, (lo, hi) in eras.items():
        if lo <= year <= hi:
            return name
    return None


def is_reprint(died: int | None, year: int | None, gap: int) -> bool:
    return died is not None and year is not None and died < year - gap


def life_eras(died: int, eras: dict, writing_years: int) -> set[str]:
    """Eras overlapping an author's writing life (the ``writing_years`` up to death); an author
    dead before the first era is given the first era."""
    lo = died - writing_years
    got = {e for e, (a, b) in eras.items() if a <= died and b >= lo}
    if not got and died < min(a for a, _ in eras.values()):
        got = {min(eras, key=lambda e: eras[e][0])}
    return got


def counts_of(topic_lists: list[list[int]], k: int) -> np.ndarray:
    c = np.zeros(k, dtype=np.int64)
    for ts in topic_lists:
        for t in ts:
            c[t] += 1
    return c


def shares(counts: np.ndarray, alpha: float) -> np.ndarray:
    x = counts.astype(float) + alpha
    return x / x.sum()


def jsd(p: np.ndarray, q: np.ndarray) -> float:
    """Jensen-Shannon distance (square root of the divergence, base 2; 0 same, 1 disjoint)."""
    m = (p + q) / 2

    def kl(a: np.ndarray) -> float:
        nz = a > 0
        return float((a[nz] * np.log2(a[nz] / m[nz])).sum())

    return float(np.sqrt(max(0.0, (kl(p) + kl(q)) / 2)))


def draw(n: int, k: int, rng: np.random.Generator) -> tuple[np.ndarray, bool]:
    """``k`` indices of ``n`` items: without replacement if there are enough, else with (flag)."""
    if n >= k:
        return rng.choice(n, k, replace=False), False
    return rng.choice(n, k, replace=True), True


def adjacent(a: str, b: str, order: list[str]) -> bool:
    return abs(order.index(a) - order.index(b)) <= 1


def placed_era(nearest: list[str], med: dict[str, float]) -> str:
    """The era nearest in most repeats; a tie goes to the smaller median distance."""
    c = Counter(nearest)
    top = max(c.values())
    return min((e for e in c if c[e] == top), key=lambda e: med[e])


def key_seed(key: str) -> int:
    return zlib.crc32(key.encode())


def verdict(nearest_share: dict, gap_share: float, rank_e6: int, fits_none: bool, d: dict) -> str:
    """The card's yes / no / cannot tell for the book."""
    if fits_none:
        return "cannot tell"
    if nearest_share.get("E6", 0) >= d["yes_share"] and gap_share >= d["yes_gap_share"]:
        return "yes"
    early = sum(nearest_share.get(e, 0) for e in ("E1", "E2", "E3", "E4"))
    if early >= d["no_share"] or rank_e6 >= d["no_rank"]:
        return "no"
    return "cannot tell"


# ------------------------------------------------------------------------------------ library
def tcp_collections() -> dict[str, str]:
    got = {}
    for line in TCP.read_text().splitlines():
        r = json.loads(line)
        got[r["id"]] = r.get("collection")
    return got


def library_rows(cfg: dict) -> list[dict]:
    """Religious works 1640-1829 (lab.debates genre and Bible rule), with era, death year and
    reprint flag."""
    d, old = settings(cfg), cfg["lab"]["debates"]
    bible = re.compile(old["bible_title"], re.IGNORECASE)
    rows = [
        r
        for r in registry.load().to_pylist()
        if r["kind"] == "work"
        and r["has_text"]
        and r["dup_keeper"]
        and not r["sealed"]
        and not r["ocr_excluded"]
        and r["year"]
        and d["year_min"] <= r["year"] <= d["year_max"]
        and old["gallery_genre"] in (r["genre"] or "").split(",")
    ]
    cat = door.catalog({r["work_id"] for r in rows})
    coll = tcp_collections()
    keep = []
    for r in rows:
        c = cat.get(r["work_id"])
        if c is None or not c["text_path"] or bible.search(" ".join((c["title"] or "").split())):
            continue
        died = death_year(c["author"])
        tcp = coll.get(c["source_id"]) if r["source"] == "tcp" else None
        keep.append({**c, **r, "died": died, "era": era_of(r["year"], d["eras"]),
                     "reprint": is_reprint(died, r["year"], d["reprint_gap"]),
                     "collection": tcp})  # fmt: skip
    return keep


_COMPILED: list = []
_ARGS: tuple = ()


def _init(topics: dict, min_hits: int, n: int, min_words: int) -> None:
    global _COMPILED, _ARGS
    _COMPILED = compile_topics(topics)
    _ARGS = (min_hits, n, min_words)


def _scan_job(row: dict) -> tuple[str, dict | None]:
    try:
        text = door.text_of(row)
    except OSError:
        return row["work_id"], None  # unreadable: not attempted, never a zero
    return row["work_id"], scan_text(text, _COMPILED, *_ARGS)


def scan_path(cfg: dict) -> Path:
    return SCAN / f"scan_{rules_hash(cfg)}.jsonl"


def load_scan(cfg: dict) -> dict[str, dict]:
    path = scan_path(cfg)
    got: dict[str, dict] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    continue  # a line cut by a stopped scan: that work is read again
                got[r["work_id"]] = r
    return got


def scan_library(cfg: dict, rows: list[dict]) -> dict[str, dict]:
    """Topic passages of every work, appended to the scan file as they come (resumes; an
    unreadable work is recorded as such and tried again on the next run)."""
    from concurrent.futures import ProcessPoolExecutor

    d, s = settings(cfg), cfg["semantic"]
    have = load_scan(cfg)
    todo = [r for r in rows if have.get(r["work_id"], {}).get("state") != "done"]
    print(f"scan: {len(rows):,} works, {len(todo):,} to read", flush=True)
    t0, n = time.time(), 0
    args = (d["topics"], d["min_hits"], s["passage_words"], s["min_passage_words"])
    with (
        ProcessPoolExecutor(d["workers"], initializer=_init, initargs=args) as ex,
        out(scan_path(cfg)).open("a") as fh,
    ):
        for wid, res in ex.map(_scan_job, todo, chunksize=8):
            rec = {"work_id": wid, "state": "unreadable"} if res is None else {
                "work_id": wid, "state": "done", **res}  # fmt: skip
            fh.write(json.dumps(rec) + "\n")
            have[wid] = rec
            n += 1
            if n % 2000 == 0:
                fh.flush()
                print(f"  {n:,}/{len(todo):,} ({time.time() - t0:.0f} s)", flush=True)
    return have


def hits_of(rec: dict) -> list[list[int]]:
    return [h[1:] for h in rec.get("hits", [])]


# ------------------------------------------------------------------------------------ eras
class Eras:
    """Per era and repeat: eligible reference works in a seeded order, each with its seeded
    subsample of ``ref_passages`` topic passages counted by topic."""

    def __init__(self, rows: list[dict], scan: dict, d: dict, k: int) -> None:
        self.d, self.k, self.order = d, k, list(d["eras"])
        self.eligible: dict[str, list[dict]] = {}
        for e in self.order:
            self.eligible[e] = [
                r
                for r in rows
                if r["era"] == e
                and not r["reprint"]
                and scan.get(r["work_id"], {}).get("state") == "done"
                and len(scan[r["work_id"]]["hits"]) >= d["ref_min_passages"]
            ]
        barred = [e for e in self.order if e not in d["unbarred_eras"]]
        self.n_ref = min(d["ref_works_max"], *(len(self.eligible[e]) for e in barred))
        self.ids: dict[tuple[str, int], np.ndarray] = {}
        self.auth: dict[tuple[str, int], np.ndarray] = {}
        self.mat: dict[tuple[str, int], np.ndarray] = {}
        for ei, e in enumerate(self.order):
            works = self.eligible[e]
            hl = [hits_of(scan[r["work_id"]]) for r in works]
            for rep in range(d["repeats"]):
                rng = np.random.default_rng([d["seed"], ei, rep])
                perm = rng.permutation(len(works))
                m = np.zeros((len(works), k), dtype=np.int32)
                for j, w in enumerate(perm):
                    idx = rng.choice(len(hl[w]), d["ref_passages"], replace=False)
                    m[j] = counts_of([hl[w][i] for i in idx], k)
                self.mat[(e, rep)] = m
                self.ids[(e, rep)] = np.array([works[w]["work_id"] for w in perm])
                self.auth[(e, rep)] = np.array([works[w]["author_norm"] or "" for w in perm])

    def profile(self, e: str, rep: int, leave_ids: set, leave_authors: set) -> np.ndarray:
        ids, auth = self.ids[(e, rep)], self.auth[(e, rep)]
        ok = ~np.isin(ids, list(leave_ids)) if leave_ids else np.ones(len(ids), dtype=bool)
        if leave_authors:
            ok &= ~np.isin(auth, [a for a in leave_authors if a])
        take = np.flatnonzero(ok)[: self.n_ref]
        return self.mat[(e, rep)][take].sum(axis=0)

    def summary(self) -> dict:
        return {"works_per_reference": self.n_ref,
                "eligible_works": {e: len(v) for e, v in self.eligible.items()},
                "reference_works_used": {e: min(self.n_ref, len(v))
                                         for e, v in self.eligible.items()}}  # fmt: skip


def place(hl: list[list[int]], eras: Eras, d: dict, key: str, leave_ids: set = frozenset(),
          leave_authors: set = frozenset()) -> dict | None:  # fmt: skip
    """Distances from a text's topic profile to every era, over the repeats."""
    if not hl:
        return None
    order, k = eras.order, eras.k
    dist = {e: [] for e in order}
    nearest, gaps, replaced = [], [], False
    for rep in range(d["repeats"]):
        rng = np.random.default_rng([d["seed"], key_seed(key), rep])
        idx, rep_flag = draw(len(hl), d["unit_passages"], rng)
        replaced |= rep_flag
        p = shares(counts_of([hl[i] for i in idx], k), d["alpha"])
        row = {e: jsd(p, shares(eras.profile(e, rep, set(leave_ids), set(leave_authors)),
                                d["alpha"])) for e in order}  # fmt: skip
        for e in order:
            dist[e].append(row[e])
        nearest.append(min(row, key=row.get))
        if "E6" in row:
            gaps.append(min(v for e, v in row.items() if e not in ("E5", "E6")) - row["E6"])
    med = {e: statistics.median(v) for e, v in dist.items()}
    ranked = sorted(order, key=lambda e: med[e])
    share = {e: round(nearest.count(e) / len(nearest), 3) for e in order}
    pl = placed_era(nearest, med)
    return {
        "topic_passages": len(hl),
        "with_replacement": replaced,
        "placed": pl,
        "placed_share": share[pl],
        "nearest_share": share,
        "median_distance": {e: round(v, 4) for e, v in med.items()},
        "rank_e6": ranked.index("E6") + 1 if "E6" in ranked else None,
        "gap_e6_share": round(sum(g > 0 for g in gaps) / len(gaps), 3) if gaps else None,
        "gap_e6_median": round(statistics.median(gaps), 4) if gaps else None,
        "gap_e6_range": [round(min(gaps), 4), round(max(gaps), 4)] if gaps else None,
    }


# ------------------------------------------------------------------------------------ named texts
def revelation_book_1() -> str | None:
    if not REVELATION_BOOK_1.exists():
        return None
    pages = [json.loads(x) for x in REVELATION_BOOK_1.read_text().splitlines() if x.strip()]
    pages.sort(key=lambda p: int(p.get("page") or 0))
    return "\n".join(p.get("text") or "" for p in pages)


def blocks(text: str, n: int) -> list[str]:
    words = text.split()
    size = -(-len(words) // n)
    return [" ".join(words[i : i + size]) for i in range(0, len(words), size)][:n]


def text_hits(text: str, cfg: dict, compiled: list) -> list[list[int]]:
    d, s = settings(cfg), cfg["semantic"]
    rec = scan_text(text, compiled, d["min_hits"], s["passage_words"], s["min_passage_words"])
    return hits_of(rec)


def bom_hits(cfg: dict, compiled: list, drop_kjv: bool) -> tuple[list[list[int]], int, int]:
    """Topic lists of the 1830 text's passages (King James passages dropped if asked), words,
    and passages."""
    from semantic.search import bom_queries

    s = cfg["semantic"]
    qs = [q for q in bom_queries(s["passage_words"]) if q["words"] >= s["min_passage_words"]]
    if drop_kjv:
        qs = [q for q in qs if q["kjv_share"] <= s["max_query_kjv_share"]]
    hl = [topics_of(norm(q["text"]), compiled, settings(cfg)["min_hits"]) for q in qs]
    return [h for h in hl if h], sum(q["words"] for q in qs), len(qs)


def read_paths(spec) -> str | None:
    paths = spec if isinstance(spec, list) else [spec]
    try:
        return "\n".join(Path(p).read_text(encoding="utf-8", errors="replace") for p in paths)
    except OSError:
        return None


# ------------------------------------------------------------------------------------ topics file
def campbell_check(d: dict) -> dict:
    """Is each of Campbell's labels in the held copy of Delusions, near "decides all the great
    controversies"? (Every word of four letters or more in the window.)"""
    if not DELUSIONS.exists():
        return {"state": "not attempted: Delusions not on disk"}
    low = norm(DELUSIONS.read_text(errors="replace")).replace("- ", "")
    at = low.find("decides all the great")
    if at < 0:
        return {"state": "not attempted: list not found in the OCR"}
    win = low[at : at + 700]
    found = {lab: all(w in win for w in re.findall(r"[a-z]{4,}", lab)) for lab in d["campbell"]}
    return {"state": "checked", "char_offset": at, "labels_found_in_ocr": found}


def survey_support(cfg: dict) -> dict:
    d = settings(cfg)
    cat = door.catalog(set(d["surveys"].values()))
    got = {}
    for name, wid in d["surveys"].items():
        try:
            low = norm(door.text_of(cat[wid]))
        except (OSError, KeyError):
            got[name] = None  # not attempted
            continue
        got[name] = {t: len(re.findall(p, low)) for t, p in d["survey_terms"].items()}
    return got


def topics_file(cfg: dict) -> tuple[dict, dict]:
    d = settings(cfg)
    sup = survey_support(cfg)
    lab_topics = cfg["lab"]["debates"]["topics"]
    copied = {t for t, g in d["topics"].items() if g in lab_topics.values()}
    topics = {}
    for t, groups in d["topics"].items():
        named = {s: c[t] for s, c in sup.items() if c is not None and c[t] > 0}
        topics[t] = {"rule": groups, "survey_term": d["survey_terms"][t],
                     "survey_counts": {s: (c[t] if c else None) for s, c in sup.items()},
                     "named_by_surveys": sorted(named),
                     "campbell": t in d["campbell"].values(),
                     "marker_1820s": t in d["markers"],
                     "copied_from_lab_debates": t in copied}  # fmt: skip
    cat = door.catalog(set(d["surveys"].values()))
    surveys = {n: {"work_id": w, "year": None, "author": (cat.get(w) or {}).get("author"),
                   "read": sup[n] is not None} for n, w in d["surveys"].items()}  # fmt: skip
    for n in d["surveys"]:
        surveys[n]["year"] = int(re.search(r"(1[678]\d\d)", n).group(1))
    allt = {"topics": topics, "count": len(topics), "surveys": surveys,
            "min_hits": d["min_hits"],
            "how_built": "union of Campbell's twenty (Delusions, 1831, point 7), the controversies "
                         "named in the surveys' headings and the issue's list; rules written "
                         "before any count; survey counts record support only"}  # fmt: skip
    camp = {"source": DELUSIONS_URL, "where": "point 7 of the review", "ocr_check":
            campbell_check(d), "topics": {lab: {"topic": t, "rule": d["topics"][t]}
                                          for lab, t in d["campbell"].items()},
            "vogel_1993": VOGEL}  # fmt: skip
    return allt, camp


# ------------------------------------------------------------------------------------ step 1
def window_counts(rec: dict, start: int, w: int, k: int) -> np.ndarray:
    return counts_of([h[1:] for h in rec["hits"] if start <= h[0] < start + w], k)


def replicate(cfg: dict, rows: list[dict], scan: dict) -> dict:
    d, s = settings(cfg), cfg["semantic"]
    names = list(d["topics"])
    k = len(names)
    camp = {lab: names.index(t) for lab, t in d["campbell"].items()}
    compiled = compile_topics(d["topics"])

    def rates(c: np.ndarray, words: int) -> dict:
        return {lab: round(float(c[i]) / words * 1e5, 2) for lab, i in camp.items()}

    book = {}
    for name, drop in (("whole_1830_text", False), ("king_james_passages_dropped", True)):
        hl, words, n = bom_hits(cfg, compiled, drop)
        r = rates(counts_of(hl, k), words)
        book[name] = {"words": words, "passages": n, "per_100k_words": r,
                      "present": {lab: v >= d["present_min"] for lab, v in r.items()}}  # fmt: skip
    bodies = {}
    for bname, spec in d["replication_bodies"].items():
        lo, hi = spec["years"]
        pool = [
            r
            for r in rows
            if lo <= r["year"] <= hi
            and not r["reprint"]
            and scan.get(r["work_id"], {}).get("state") == "done"
            and scan[r["work_id"]]["passages"] > 0
            and (spec.get("tcp_collection") is None or r["collection"] == spec["tcp_collection"])
            and (spec.get("not_source") is None or r["source"] != spec["not_source"])
        ]
        draws = []
        for j in range(d["replication_draws"]):
            rng = np.random.default_rng([d["seed"], key_seed(bname), j])
            c, words, used = np.zeros(k, dtype=np.int64), 0, 0
            for wi in rng.permutation(len(pool)):
                rec = scan[pool[wi]["work_id"]]
                w = d["replication_window_passages"]
                start = int(rng.integers(0, max(1, rec["passages"] - w + 1)))
                c += window_counts(rec, start, w, k)
                words += min(w, rec["passages"] - start) * s["passage_words"]
                used += 1
                if words >= d["replication_words"]:
                    break
            r = rates(c, max(words, 1))
            draws.append({"works": used, "words": words, "per_100k_words": r,
                          "present": sum(v >= d["present_min"] for v in r.values())})  # fmt: skip
        bodies[bname] = {"pool_works": len(pool), "draws": draws}
    per_topic = {}
    for lab in camp:
        row = {
            "topic": d["campbell"][lab],
            "book_per_100k": book["whole_1830_text"]["per_100k_words"][lab],
            "in_book": book["whole_1830_text"]["present"][lab],
            "in_book_without_king_james": book["king_james_passages_dropped"]["present"][lab],
        }
        for bname, b in bodies.items():
            v = [x["per_100k_words"][lab] for x in b["draws"]]
            row[bname] = {
                "present_in_draws": sum(x >= d["present_min"] for x in v),
                "of": len(v),
                "median_per_100k": round(statistics.median(v), 2),
            }
        row["reproduced"] = "yes" if row["in_book"] else "no"
        per_topic[lab] = row  # fmt: skip
    summary = {"topics_in_book": sum(r["in_book"] for r in per_topic.values()),
               "of": len(per_topic),
               "present_per_body_median": {b: statistics.median(x["present"] for x in v["draws"])
                                           for b, v in bodies.items()},
               "topics_present_in_every_draw_of_every_body": sum(
                   all(r[b]["present_in_draws"] == r[b]["of"] for b in bodies)
                   for r in per_topic.values())}  # fmt: skip
    return {"campbell": {"per_topic": per_topic, "summary": summary, "book": book,
                         "bodies": bodies, "present_min_per_100k": d["present_min"]},
            "vogel_1993": VOGEL}  # fmt: skip


# ------------------------------------------------------------------------------------ check
def present_count(rec: dict, idx: list[int], k: int, present_min: float) -> int:
    c = counts_of(hits_of(rec), k)
    words = max(rec["words"], 1)
    return sum(c[i] / words * 1e5 >= present_min for i in idx)


def pools(rows: list[dict], scan: dict, d: dict, k: int, names: list[str],
          decoy2: list[dict] | None = None) -> dict:  # fmt: skip
    """Candidate texts per known-answer group, seeded order, before drawing. ``decoy2`` fixes
    the heresy-catalogue group from elsewhere (the v4 rerun keeps the third design's group, chosen
    by step 1's rules)."""
    ok = [r for r in rows if scan.get(r["work_id"], {}).get("state") == "done"
          and len(scan[r["work_id"]]["hits"]) >= d["unit_passages"]]  # fmt: skip
    out_pools: dict[str, list[dict]] = {}
    if decoy2 is None:
        camp = [names.index(t) for t in d["campbell"].values()]
        named = [r for r in rows if r["work_id"] in d["decoy2_named"]]
        named.sort(key=lambda r: d["decoy2_named"].index(r["work_id"]))
        rest = [r for r in ok if r["era"] == "E1" and r["work_id"] not in d["decoy2_named"]
                and not r["reprint"]
                and present_count(scan[r["work_id"]], camp, k, d["present_min"])
                >= d["decoy2_min_campbell"]]  # fmt: skip
        _shuffle(rest, d, "decoy2")
        decoy2 = named + rest
    out_pools["decoy2_heresy_catalogues"] = decoy2
    taken = {r["work_id"] for r in out_pools["decoy2_heresy_catalogues"][: d["group_works"]]}
    for e in d["eras"]:
        p = [r for r in ok if r["era"] == e and not r["reprint"] and r["work_id"] not in taken]
        _shuffle(p, d, e)
        out_pools[e] = p
    lo, hi = d["decoy1_years"]
    p = [r for r in ok if lo <= r["year"] <= hi and r["died"] is not None
         and r["died"] < d["decoy1_died_before"]]  # fmt: skip
    _shuffle(p, d, "decoy1")
    out_pools["decoy1_old_reprints"] = p
    return out_pools


def _shuffle(rows: list, d: dict, name: str) -> None:
    rng = np.random.default_rng([d["seed"], key_seed(name)])
    perm = rng.permutation(len(rows))
    rows[:] = [rows[i] for i in perm]


def run_check(cfg: dict, rows: list[dict], scan: dict, eras: Eras, compiled: list,
              decoy2: list[dict] | None = None) -> dict:  # fmt: skip
    d = settings(cfg)
    names, order = list(d["topics"]), eras.order
    by_author: dict[str, set[str]] = {}
    for r in rows:
        if r["author_norm"]:
            by_author.setdefault(r["author_norm"], set()).add(r["work_id"])
    groups = {}
    own_dist: list[float] = []
    for gname, pool in pools(rows, scan, d, len(names), names, decoy2).items():
        texts = []
        for r in pool[: d["group_works"]]:
            rec = scan.get(r["work_id"], {})
            hl = hits_of(rec) if rec.get("state") == "done" else []
            leave = {r["work_id"]} | by_author.get(r["author_norm"] or "", set())
            pl = place(hl, eras, d, r["work_id"], leave, {r["author_norm"] or ""})
            if pl is None:
                texts.append(
                    {"work_id": r["work_id"], "state": "not attempted (no topic passages)"}
                )
                continue
            row = {"work_id": r["work_id"], "year": r["year"], "era": r["era"],
                   "source": r["source"], "died": r["died"], **pl}  # fmt: skip
            if gname in order:
                row["own"] = pl["placed"] == gname
                row["own_or_adjacent"] = adjacent(pl["placed"], gname, order)
                own_dist.append(pl["median_distance"][gname])
            elif gname == "decoy1_old_reprints":
                life = life_eras(r["died"], d["eras"], d["writing_years"])
                row["life_eras"] = sorted(life)
                row["in_life_era"] = pl["placed"] in life
            texts.append(row)
        groups[gname] = summarise(gname, texts, d, order)
    # register control: Revelation Book 1, four blocks
    rb = revelation_book_1()
    if rb is None:
        groups["register_revelation_book_1"] = {"state": "not attempted: source not on disk"}
    else:
        bl = []
        for i, b in enumerate(blocks(rb, d["register_blocks"])):
            pl = place(text_hits(b, cfg, compiled), eras, d, f"revelation_book_1:{i}")
            bl.append({"block": i + 1, "words": len(b.split()), **(pl or {"placed": None})})
        n_ok = sum(x["placed"] in d["register_eras"] for x in bl)
        groups["register_revelation_book_1"] = {
            "blocks": bl, "in_register_eras": n_ok,
            "passed": n_ok >= d["register_min_blocks"]}  # fmt: skip
    barred = [g for g in groups if g in order and g not in d["unbarred_eras"]]
    passed = all(groups[g].get("passed") for g in barred) and all(
        groups[g].get("passed")
        for g in ("decoy1_old_reprints", "decoy2_heresy_catalogues", "register_revelation_book_1")
    )
    thr = float(np.percentile(own_dist, d["fits_no_era_percentile"])) if own_dist else None
    return {"groups": groups, "barred_groups": barred + ["decoy1_old_reprints",
            "decoy2_heresy_catalogues", "register_revelation_book_1"],
            "passed": passed, "fits_no_era_distance": round(thr, 4) if thr else None,
            "reference": eras.summary()}  # fmt: skip


def summarise(gname: str, texts: list[dict], d: dict, order: list[str]) -> dict:
    ok = [t for t in texts if "placed" in t]
    n = len(ok)
    res: dict = {"texts": texts, "scored": n, "drawn": len(texts),
                 "placed": dict(Counter(t["placed"] for t in ok))}  # fmt: skip
    if gname in order:
        own = sum(t["own"] for t in ok)
        adj = sum(t["own_or_adjacent"] for t in ok)
        res |= {"own": own, "own_rate": round(own / max(n, 1), 3), "own_or_adjacent": adj,
                "own_or_adjacent_rate": round(adj / max(n, 1), 3),
                "chance_own": round(1 / len(order), 3)}  # fmt: skip
        if gname in d["unbarred_eras"] and n < d["group_works"]:
            res["bar"] = f"none ({n} of {d['group_works']} qualify)"
        res["passed"] = (n >= d["group_works"] and res["own_rate"] >= d["own_bar"]
                         and res["own_or_adjacent_rate"] >= d["adjacent_bar"])  # fmt: skip
    elif gname == "decoy1_old_reprints":
        e6 = sum(t["placed"] == "E6" for t in ok)
        life = sum(t["in_life_era"] for t in ok)
        res |= {"in_e6": e6, "e6_rate": round(e6 / max(n, 1), 3), "in_life_era": life,
                "life_rate": round(life / max(n, 1), 3)}  # fmt: skip
        res["passed"] = (n >= d["group_works"] and res["e6_rate"] <= d["decoy1_e6_max"]
                         and res["life_rate"] >= d["decoy1_life_min"])  # fmt: skip
    elif gname == "decoy2_heresy_catalogues":
        early = sum(t["placed"] in d["decoy2_early_eras"] for t in ok)
        e6 = sum(t["placed"] == "E6" for t in ok)
        res |= {"early": early, "early_rate": round(early / max(n, 1), 3), "in_e6": e6}
        res["passed"] = (n >= d["group_works"] and res["early_rate"] >= d["decoy2_early_min"]
                         and e6 <= d["decoy2_e6_max"])  # fmt: skip
    return res


# ------------------------------------------------------------------------------------ the book
def marker_rates(hl: list[list[int]], words: int, idx: dict[str, int]) -> dict:
    c = Counter(t for h in hl for t in h)
    return {m: round(c[i] / max(words, 1) * 1e5, 2) for m, i in idx.items()}


def run_book(cfg: dict, rows: list[dict], scan: dict, eras: Eras, compiled: list,
             chk: dict) -> dict:  # fmt: skip
    d = settings(cfg)
    names = list(d["topics"])
    hl, words, n = bom_hits(cfg, compiled, True)
    pl = place(hl, eras, d, "book_of_mormon_1830")
    fits_none = (
        chk["fits_no_era_distance"] is not None
        and min(pl["median_distance"].values()) > chk["fits_no_era_distance"]
    )
    ans = verdict(pl["nearest_share"], pl["gap_e6_share"], pl["rank_e6"], fits_none, d)
    midx = {m: names.index(m) for m in d["markers"] if m in names}
    e6 = [t for t in chk["groups"]["E6"]["texts"] if "placed" in t]
    e6_rates = []
    for t in e6:
        rec = scan[t["work_id"]]
        e6_rates.append(marker_rates(hits_of(rec), rec["words"], midx))
    rb = revelation_book_1()
    reg = marker_rates(text_hits(rb, cfg, compiled), len(rb.split()), midx) if rb else None
    c = counts_of(hl, len(names))
    book = {
        "passages": n, "words": words, "topic_passages": len(hl), **pl,
        "fits_no_era": fits_none, "verdict": ans,
        "topic_shares_all_passages": {t: round(float(c[i]) / max(len(hl), 1), 4)
                                      for i, t in enumerate(names)},
        "silent_topics": [t for i, t in enumerate(names) if c[i] == 0],
        "markers_per_100k": {
            "book": marker_rates(hl, words, midx),
            "e6_controls_range": {m: [min(r[m] for r in e6_rates), statistics.median(
                r[m] for r in e6_rates), max(r[m] for r in e6_rates)] for m in midx}
            if e6_rates else None,
            "register_control_revelation_book_1": reg,
        },
    }  # fmt: skip
    controls = {"bible_style": {}, "translations": {}, "joseph_smith_dictations": {}}
    for name, spec in cfg["lab"]["translation"]["imitations"].items():
        if name == "short_pieces":
            continue
        text = read_paths(spec)
        if text is None:
            controls["bible_style"][name] = {"state": "not attempted"}
            continue
        pl2 = place(text_hits(text, cfg, compiled), eras, d, "bible:" + name)
        controls["bible_style"][name] = pl2 or {"state": "no topic passages"}
    tr = re.compile(cfg["lab"]["translation"]["translation_title"], re.IGNORECASE)
    lo, hi = d["translation_years"]
    cand = [r for r in rows if lo <= r["year"] <= hi and r["died"] is not None
            and r["died"] < d["translation_written_before"]
            and tr.search(" ".join(f"{r['title'] or ''} {r['author'] or ''}".split()))
            and scan.get(r["work_id"], {}).get("state") == "done"]  # fmt: skip
    _shuffle(cand, d, "translations")
    for r in cand[: d["translations_n"]]:
        pl2 = place(hits_of(scan[r["work_id"]]), eras, d, r["work_id"], {r["work_id"]})
        life = life_eras(r["died"], d["eras"], d["writing_years"])
        controls["translations"][r["work_id"]] = (
            {**pl2, "year": r["year"], "died": r["died"], "life_eras": sorted(life),
             "placed_by_first_writing": pl2["placed"] in life, "placed_e6": pl2["placed"] == "E6"}
            if pl2 else {"state": "no topic passages"})  # fmt: skip
    controls["translations_candidates"] = len(cand)
    from lab import emode

    js = emode.js_texts()
    for name in ("js-1828-1829-revelations", "revelations-later-1830", "revelations-later-1831",
                 "dictated-visions_of_moses_1830"):  # fmt: skip
        text = js.get(name)
        pl2 = place(text_hits(text, cfg, compiled), eras, d, "js:" + name) if text else None
        controls["joseph_smith_dictations"][name] = pl2 or {"state": "not attempted"}
    return {"book_of_mormon": book, "controls": controls}


# ------------------------------------------------------------------------------------ precision
DESCRIBE = {
    "infant_baptism": "whether infants or young children should be baptized",
    "ordination": "ordaining ministers, priests or elders (laying on of hands, holy orders)",
    "trinity": "the Trinity or the Godhead (Father, Son and Spirit as one God)",
    "regeneration": "regeneration: being born again, a change of heart, a new creature",
    "repentance": "repentance from sin",
    "justification": "justification (by faith, works or grace; or antinomianism)",
    "fall_of_man": "the fall of Adam or of man, original sin, fallen human nature",
    "atonement": "the atonement: Christ's death as a sacrifice, ransom or satisfaction for sin",
    "transubstantiation": "the Lord's Supper or sacrament (bread and wine, real presence)",
    "fasting": "fasting (with prayer)",
    "penance": "penance, confession to a priest, absolution, purgatory or acts of mortification",
    "church_government": "church government or discipline (episcopacy, presbytery, "
                         "independency, casting out members)",
    "religious_experience": "religious experience: conversion, felt joy or pardon, visions, "
                            "being overcome by the Spirit",
    "call_to_ministry": "a call to the ministry or to preach",
    "general_resurrection": "the resurrection of the dead",
    "eternal_punishment": "eternal or endless punishment, hell, torment",
    "who_may_baptize": "who has authority to baptize",
    "freemasonry": "freemasonry or secret societies and their oaths",
    "republican_government": "kings against judges or republican government; liberty, tyranny",
    "rights_of_man": "rights, liberty, freedom of conscience, toleration",
    "universal_salvation": "universal salvation (that all will be saved) or its denial",
    "free_will_predestination": "free will against predestination or election",
    "paid_clergy": "paid clergy, priestcraft, preaching for gain, tithes",
    "revelation_ceased": "whether revelation, miracles or spiritual gifts have ceased",
    "gathering_israel": "the gathering or restoration of Israel or the Jews",
    "millennium": "the millennium or the second coming of Christ",
    "antitrinitarian": "the divinity of Christ (Arian, Socinian or Unitarian views)",
    "inner_light": "the inner light or the Spirit of Christ given to every man (Quakers)",
    "popery": "popery, the church of Rome, Antichrist, idolatry",
    "sabbath": "keeping or profaning the Sabbath",
    "oaths_war": "whether a Christian may swear oaths or bear arms (non-resistance)",
    "soul_state": "the state of the soul between death and resurrection (soul sleep, paradise)",
    "deism_infidelity": "deism, atheism or infidelity, denying God or revelation",
    "temperance": "drunkenness, strong drink or temperance",
    "missions_bible_societies": "missions: preaching to the heathen or other peoples, "
                                "missionary or Bible societies",
    "revivals": "revivals, awakenings, many being converted or added to the church",
    "slavery": "slavery, slaves or the slave trade",
    "marriage_divorce": "divorce, polygamy, many wives or concubines",
    "lay_preaching": "lay or unlearned preachers, women preaching, whether a learned ministry is "
                     "needed",
}  # fmt: skip


def precision_samples(cfg: dict, rows: list[dict], scan: dict) -> tuple[list[dict], dict]:
    """``precision_sample`` hits per topic per era (seeded), with their passages (private)."""
    d, s = settings(cfg), cfg["semantic"]
    names = list(d["topics"])
    by_id = {r["work_id"]: r for r in rows}
    want: dict[str, list[tuple[str, int, str]]] = {}
    counts = {}
    for e in d["eras"]:
        works = [r["work_id"] for r in rows if r["era"] == e and not r["reprint"]
                 and scan.get(r["work_id"], {}).get("state") == "done"]  # fmt: skip
        for ti, t in enumerate(names):
            hits = [(w, h[0]) for w in works for h in scan[w]["hits"] if ti in h[1:]]
            counts[f"{t}:{e}"] = len(hits)
            rng = np.random.default_rng([d["seed"], key_seed(f"{t}:{e}")])
            pick = rng.choice(len(hits), min(d["precision_sample"], len(hits)), replace=False) \
                if hits else []  # fmt: skip
            for i in pick:
                w, pos = hits[int(i)]
                want.setdefault(w, []).append((t, pos, e))
    samples = []
    for w, items in want.items():
        try:
            ps = passages(door.text_of(by_id[w]), s["passage_words"], s["min_passage_words"])
        except OSError:
            continue  # unreadable now: left out, counted below
        for t, pos, e in items:
            samples.append({"id": f"{t}|{e}|{w}|{pos}", "topic": t, "era": e, "work_id": w,
                            "passage": pos, "text": ps[pos]})  # fmt: skip
    return samples, counts


def judge_prompt(topic: str, text: str) -> str:
    return (
        "You are checking a word-search rule for a study of religious print, 1640-1829. Read "
        "the passage and answer with one word, YES or NO: is this passage about "
        f"{DESCRIBE[topic]}? A passing mention that is about something else is NO.\n\n{text}"
    )


def parse_yes_no(reply: str) -> str | None:
    m = re.match(r"\W*(YES|NO)\b", (reply or "").strip(), re.I)
    return m.group(1).upper() if m else None


def precision_from_answers(jobs: list[dict], answers: list[dict], d: dict) -> dict:
    """Per topic: share of judged hits answered YES, overall and per era; below the bar is
    flagged (simulated judging)."""
    got = {a["id"]: parse_yes_no(a["reply"]) for a in answers}
    per: dict[str, dict] = {}
    for j in jobs:
        t, e = j["id"].split("|")[:2]
        a = got.get(j["id"])
        if a is None:
            continue
        p = per.setdefault(t, {"yes": 0, "n": 0, "by_era": {}})
        p["n"] += 1
        p["yes"] += a == "YES"
        pe = p["by_era"].setdefault(e, [0, 0])
        pe[0] += a == "YES"
        pe[1] += 1
    for p in per.values():
        p["precision"] = round(p["yes"] / p["n"], 3) if p["n"] else None
        p["below_bar"] = p["precision"] is not None and p["precision"] < d["precision_min"]
    return per


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def precision_report(jobs: list[dict], answers: list[dict], d: dict) -> tuple[dict, list[dict]]:
    """The precision table (no text) and the unreadable replies (raw, for the local log).

    An unreadable reply is never counted: it is left out of every precision and returned so the
    driver can set it aside and ask again (simulated judging)."""
    ids = {j["id"] for j in jobs}
    last = {a["id"]: a for a in answers if a["id"] in ids}
    bad = [a for a in last.values() if parse_yes_no(a["reply"]) is None]
    good = [a for a in last.values() if parse_yes_no(a["reply"]) is not None]
    per = precision_from_answers(jobs, good, d)
    below = sorted(t for t, p in per.items() if p["below_bar"])
    counts = {"questions": len(ids), "answered": len(good), "unreadable": len(bad),
              "unanswered": len(ids) - len(last)}  # fmt: skip
    res = {"judging": JUDGING, "models": dict(Counter(a.get("model") for a in good)),
           "counts": counts, "complete": counts["answered"] == counts["questions"],
           "precision_min": d["precision_min"], "below_bar": below,
           "topics": dict(sorted(per.items()))}  # fmt: skip
    return res, bad


def agree_jobs(jobs: list[dict], n: int, seed: int) -> list[dict]:
    """A seeded sample of the precision questions, asked again (id + ``#2``) of a second model."""
    rng = np.random.default_rng(seed)
    pick = sorted(rng.choice(len(jobs), min(n, len(jobs)), replace=False).tolist())
    return [{**jobs[i], "id": jobs[i]["id"] + "#2"} for i in pick]


def agreement(answers: list[dict], second: list[dict]) -> dict:
    """Cohen's kappa between the first and second model's readable YES/NO on the same questions
    (simulated judging); unreadable replies on either side are left out and counted."""
    first = {a["id"]: parse_yes_no(a["reply"]) for a in answers}
    pairs, unread = [], 0
    for a in {b["id"]: b for b in second}.values():
        x, y = first.get(a["id"][:-2]), parse_yes_no(a["reply"])
        if x is None or y is None:
            unread += 1
            continue
        pairs.append((x, y))
    n = len(pairs)
    if not n:
        return {"items": 0, "unreadable": unread}
    po = sum(x == y for x, y in pairs) / n
    p1, p2 = sum(x == "YES" for x, _ in pairs) / n, sum(y == "YES" for _, y in pairs) / n
    pe = p1 * p2 + (1 - p1) * (1 - p2)
    k = (po - pe) / (1 - pe) if pe < 1 else 1.0
    return {"items": n, "unreadable": unread, "observed": round(po, 3), "kappa": round(k, 3),
            "yes_first": round(p1, 3), "yes_second": round(p2, 3)}  # fmt: skip


def precision_score(cfg: dict) -> int:
    d = settings(cfg)
    jobs = read_jsonl(PRECISION_JOBS)
    res, bad = precision_report(jobs, read_jsonl(PRECISION_ANSWERS), d)
    out(PRECISION_UNPARSED).write_text(
        "".join(json.dumps({"id": a["id"], "reply": a["reply"]}) + "\n" for a in bad))  # fmt: skip
    path = OUT / "precision_v3.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    keep = {k: old[k] for k in ("samples", "hits_by_topic_era") if k in old}
    if AGREE_ANSWERS.exists():
        ag = agreement(read_jsonl(PRECISION_ANSWERS), read_jsonl(AGREE_ANSWERS))
        res["agreement"] = {"model": d["precision_agree_model"], "post_hoc": True, **ag}
    write(path, stamp({**keep, **res}, cfg))
    print(json.dumps({"counts": res["counts"], "below_bar": res["below_bar"],
                      "precision": {t: p["precision"] for t, p in res["topics"].items()}},
                     indent=1))  # fmt: skip
    return 0 if res["complete"] else 1


# ------------------------------------------------------------------------------- the book's catches
SECRET = NOTES / "owner" / "2026-12-04-secret-passages"  # card, check items, jobs and answers
SECRET_TOPIC = "freemasonry"


def book_secret_passages(cfg: dict) -> list[dict]:
    """Every passage of the 1830 text (King James passages kept, as in step 1's 14.5 per 100,000)
    that the secret-society rule catches, normalised as the library passages were."""
    from semantic.search import bom_queries

    d, s = settings(cfg), cfg["semantic"]
    compiled = compile_topics(d["topics"])
    ti = list(d["topics"]).index(SECRET_TOPIC)
    qs = [q for q in bom_queries(s["passage_words"]) if q["words"] >= s["min_passage_words"]]
    rows = []
    for i, q in enumerate(qs):
        low = norm(q["text"])
        if ti in topics_of(low, compiled, d["min_hits"]):
            rows.append({"id": f"bom|{i}", "text": low, "kjv_share": round(q["kjv_share"], 3)})
    return rows


def secret_jobs(cfg: dict) -> dict:
    """The check (composed passages, key in ``check_items.json``), the book's catches, and the
    same catches for the second model (id + ``#2``); the question is the precision run's own."""
    ci = json.loads((SECRET / "check_items.json").read_text())
    check = [{"id": p["id"], "prompt": judge_prompt(SECRET_TOPIC, norm(p["text"]))}
             for p in ci["passages"]]  # fmt: skip
    rows = book_secret_passages(cfg)
    main = [{"id": r["id"], "prompt": judge_prompt(SECRET_TOPIC, r["text"])} for r in rows]
    agree = [{**j, "id": j["id"] + "#2"} for j in main]
    for name, js in (("check", check), ("main", main), ("agree", agree)):
        out(SECRET / f"jobs_{name}.jsonl").write_text(
            "".join(json.dumps(j, ensure_ascii=False) + "\n" for j in js))  # fmt: skip
    return {"check": len(check), "main": len(main), "agree": len(agree)}


def secret_read(name: str) -> dict:
    """Readable YES/NO by id; unreadable replies logged with raw text, never counted."""
    jobs = {j["id"] for j in read_jsonl(SECRET / f"jobs_{name}.jsonl")}
    got, bad = {}, {}
    for a in read_jsonl(SECRET / f"answers_{name}.jsonl"):
        if a["id"] not in jobs:
            continue
        v = parse_yes_no(a.get("reply"))
        if v is None:
            bad[a["id"]] = a.get("reply")
        else:
            got[a["id"]] = v
    unread = sorted(set(bad) - set(got))
    if unread:
        out(LOGS / f"debates3_secret_unparsed_{name}.jsonl").write_text(
            "".join(json.dumps({"id": i, "reply": bad[i]}) + "\n" for i in unread))  # fmt: skip
    return {"jobs": len(jobs), "answers": got, "unreadable": unread,
            "open": sorted(jobs - set(got) - set(bad))}  # fmt: skip


def secret_score(cfg: dict) -> dict:
    """The check, then the share of the book's catches really about oath-bound secret societies
    and the corrected rate (simulated judging); the library's bodies corrected by era precision."""
    d = settings(cfg)
    sb = d["book_secret"]
    r = {n: secret_read(n) for n in ("check", "main", "agree")}
    st = {n: {"jobs": x["jobs"], "answered": len(x["answers"]), "open": len(x["open"]),
              "unreadable": len(x["unreadable"])} for n, x in r.items()}  # fmt: skip
    if any(x["open"] or x["unreadable"] for x in r.values()):
        return {"refused": "answers open or unreadable", "answers": st}
    ci = json.loads((SECRET / "check_items.json").read_text())
    misses = [p["id"] for p in ci["passages"] if r["check"]["answers"][p["id"]] != p["key"]]
    right = len(ci["passages"]) - len(misses)
    passed = right >= sb["check_bar"]
    rep = json.loads((OUT / "replication_v3.json").read_text())["campbell"]
    book = rep["book"]["whole_1830_text"]
    main = r["main"]["answers"]
    yes = sorted(i for i, v in main.items() if v == "YES")
    pairs = [(v, r["agree"]["answers"][i + "#2"]) for i, v in main.items()]
    n = len(pairs)
    po = sum(x == y for x, y in pairs) / n
    p1, p2 = sum(x == "YES" for x, _ in pairs) / n, sum(y == "YES" for _, y in pairs) / n
    pe = p1 * p2 + (1 - p1) * (1 - p2)
    both = sum(x == y == "YES" for x, y in pairs)
    prec = json.loads((OUT / "precision_v3.json").read_text())["topics"][SECRET_TOPIC]
    bodies = {}
    for b, e in sb["body_eras"].items():
        med = rep["per_topic"][SECRET_TOPIC][b]["median_per_100k"]
        y, k = prec["by_era"][e]
        bodies[b] = {
            "era": e,
            "rule_per_100k": med,
            "era_precision": [y, k],
            "corrected_per_100k": round(med * y / k, 2) if k else None,
        }
    return {
        "judging": JUDGING + "; BOM-103 follow-up, 2026-12-04",
        "question": "the precision run's own (judge_prompt, topic freemasonry)",
        "answers": st,
        "check": {"right": right, "of": len(ci["passages"]), "bar": sb["check_bar"],
                  "misses": misses, "passed": bool(passed)},
        "book": {"words": book["words"], "caught": len(main), "yes": len(yes), "yes_ids": yes,
                 "precision": round(len(yes) / len(main), 3) if main else None,
                 "rule_per_100k": book["per_100k_words"][SECRET_TOPIC],
                 "corrected_per_100k": round(len(yes) / book["words"] * 1e5, 2),
                 "yes_both_models": both,
                 "both_per_100k": round(both / book["words"] * 1e5, 2)},
        "agreement": {"model": sb["second_model"], "items": n, "observed": round(po, 3),
                      "kappa": round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0,
                      "yes_first": round(p1, 3), "yes_second": round(p2, 3)},
        "library_precision": {"overall": prec["precision"], "by_era": prec["by_era"]},
        "library_bodies": bodies,
    }  # fmt: skip


# ------------------------------------------------------------------------------------ part B
PART_B_QUESTIONS = {
    "infant_baptism": ("Which side does this passage take on baptizing infants?",
                       ["FOR infant baptism", "AGAINST infant baptism", "NONE"]),
    "universal_salvation": ("Which side does it take on universal salvation?",
                            ["ALL will be saved", "NOT all will be saved", "NONE"]),
    "free_will_predestination": ("Which side does it take on salvation and the will?",
                                 ["FREE will (Arminian)", "PREDESTINATION (Calvinist)", "NONE"]),
    "paid_clergy": ("Which side does it take on paying ministers?",
                    ["AGAINST paid clergy", "FOR a maintained ministry", "NONE"]),
    "revelation_ceased": ("Which side does it take on revelation and spiritual gifts today?",
                          ["CONTINUE", "CEASED", "NONE"]),
    "trinity": ("Which view of the Godhead does it express?",
                ["TRINITARIAN", "ANTITRINITARIAN", "NONE"]),
    "church_government": ("Which church government does it favour?",
                          ["EPISCOPAL", "PRESBYTERIAN", "CONGREGATIONAL", "NONE"]),
    "republican_government": ("Which civil government does it favour?",
                              ["KINGS", "JUDGES or REPUBLIC", "NONE"]),
}  # fmt: skip


def part_b_prompt(topic: str, text: str) -> str:
    q, opts = PART_B_QUESTIONS[topic]
    first = [o.split()[0] for o in opts]
    return (f"{q} Answer with one word from: {', '.join(first)} (meaning: "
            f"{'; '.join(opts)}). If the passage only reports or quotes an opponent's view, answer "
            f"for the passage's own side. NONE if it takes no side.\n\n{text}")  # fmt: skip


def part_b_parse(reply: str, topic: str) -> str | None:
    first = [o.split()[0].upper() for o in PART_B_QUESTIONS[topic][1]]
    m = re.match(r"\W*([A-Z]+)\b", (reply or "").strip().upper())
    return m.group(1) if m and m.group(1) in first else None


# ---------------------------------------------------------------------------- v4: What's left
# Card: data/private/lab/owner/2026-12-04-debates-whats-left/card.md. Settings: lab.debates3_v4.
V4 = NOTES / "owner" / "2026-12-04-debates-whats-left"
V4_JOBS = V4 / "precision_jobs_v4.jsonl"
V4_ANSWERS = V4 / "precision_answers_v4.jsonl"
PB_JOBS = V4 / "partb_jobs.jsonl"
PB_ANSWERS = V4 / "partb_answers.jsonl"
PB_META = V4 / "partb_meta.jsonl"  # side and opponent flag per job (no text)
POST_HOC = ("post hoc: rules rewritten once after reading the 2026-12-03 precision answers "
            "(card 2026-12-04-debates-whats-left)")  # fmt: skip
PB_NO_GATE = ("Part B ran without Part A's gate (Part A's check missed); owner's instruction "
              "2026-12-04 to do every open item; post hoc")  # fmt: skip


def v4(cfg: dict) -> dict:
    return cfg["lab"]["debates3_v4"]


def cfg_v4(cfg: dict, names: list[str] | None = None) -> dict:
    """The config with ``lab.debates3``'s topics replaced by the v4 rules (all, or the named
    ones in list order); every other Part A setting unchanged."""
    import copy

    c = copy.deepcopy(cfg)
    t = v4(cfg)["topics"]
    c["lab"]["debates3"]["topics"] = {k: t[k] for k in t if names is None or k in names}
    return c


def rewritten(cfg: dict) -> list[str]:
    """Topics whose v4 rule differs from the third design's."""
    old = settings(cfg)["topics"]
    return [t for t, g in v4(cfg)["topics"].items() if g != old[t]]


def fresh_samples(cfg4: dict, rows: list[dict], scan: dict, only: list[str], seed: int,
                  exclude: set[str]) -> tuple[list[dict], dict]:  # fmt: skip
    """Like ``precision_samples``: for the ``only`` topics, ``precision_sample`` hits per era with a
    new seed, leaving out passages already read (ids in ``exclude``); hit counts for every topic."""
    d, s = settings(cfg4), cfg4["semantic"]
    names = list(d["topics"])
    by_id = {r["work_id"]: r for r in rows}
    want: dict[str, list[tuple[str, int, str]]] = {}
    counts = {}
    for e in d["eras"]:
        works = [r["work_id"] for r in rows if r["era"] == e and not r["reprint"]
                 and scan.get(r["work_id"], {}).get("state") == "done"]  # fmt: skip
        for ti, t in enumerate(names):
            hits = [(w, h[0]) for w in works for h in scan[w]["hits"] if ti in h[1:]]
            counts[f"{t}:{e}"] = len(hits)
            if t not in only:
                continue
            hits = [x for x in hits if f"{t}|{e}|{x[0]}|{x[1]}" not in exclude]
            rng = np.random.default_rng([seed, key_seed(f"{t}:{e}")])
            pick = rng.choice(len(hits), min(d["precision_sample"], len(hits)), replace=False) \
                if hits else []  # fmt: skip
            for i in pick:
                w, pos = hits[int(i)]
                want.setdefault(w, []).append((t, pos, e))
    samples = []
    for w, items in want.items():
        try:
            ps = passages(door.text_of(by_id[w]), s["passage_words"], s["min_passage_words"])
        except OSError:
            continue
        for t, pos, e in items:
            samples.append({"id": f"{t}|{e}|{w}|{pos}", "topic": t, "era": e, "work_id": w,
                            "passage": pos, "text": ps[pos]})  # fmt: skip
    return samples, counts


def sample_works(rows: list[dict], d: dict, n: int, seed: int) -> list[dict]:
    """A seeded sample of ``n`` non-reprint works per era: the precision questions are drawn from
    these, so the reading can start before the whole library is rescanned (two-stage sample)."""
    got = []
    for e in d["eras"]:
        pool = [r for r in rows if r["era"] == e and not r["reprint"]]
        rng = np.random.default_rng([seed, key_seed(f"works:{e}")])
        got += [pool[i] for i in sorted(rng.choice(len(pool), min(n, len(pool)), replace=False))]
    return got


def era_hit_counts(rows: list[dict], scan: dict, d: dict) -> dict:
    """Rule hits per topic and era in non-reprint works (the library's recall side)."""
    names = list(d["topics"])
    counts: Counter = Counter()
    for r in rows:
        rec = scan.get(r["work_id"], {})
        if r["reprint"] or rec.get("state") != "done":
            continue
        for h in rec["hits"]:
            for ti in h[1:]:
                counts[f"{names[ti]}:{r['era']}"] += 1
    return {f"{t}:{e}": counts[f"{t}:{e}"] for t in names for e in d["eras"]}


def hits_total(counts: dict, topic: str) -> int:
    return sum(v for k, v in counts.items() if k.split(":")[0] == topic)


def precision_v4_table(cfg: dict, v3: dict, new: dict, counts3: dict, counts4: dict) -> dict:
    """Per topic: old and new precision, hits before and after, and whether the rule passes
    (precision at least ``precision_min`` and at least ``min_rule_hits`` hits)."""
    d, k = settings(cfg), v4(cfg)
    redo = set(rewritten(cfg))
    rows, passing = {}, []
    for t in k["topics"]:
        old = v3["topics"].get(t, {})
        cur = new.get(t) if t in redo else old
        prec = cur.get("precision") if cur else None
        h4 = hits_total(counts4, t)
        ok = prec is not None and prec >= d["precision_min"] and h4 >= k["min_rule_hits"]
        rows[t] = {"rewritten": t in redo, "precision_v3": old.get("precision"),
                   "precision_v4": prec, "by_era_v4": cur.get("by_era") if cur else None,
                   "judged_v4": cur.get("n") if cur else 0,
                   "hits_v3": hits_total(counts3, t), "hits_v4": h4, "passes": ok}  # fmt: skip
        if ok:
            passing.append(t)
    return {"topics": rows, "passing": passing, "dropped": [t for t in rows if t not in passing]}


def precision_v4_score(cfg: dict, rows: list[dict]) -> int:
    """Precision of the rewritten rules from the fresh reading; hits from the whole v4 scan."""
    d = settings(cfg)
    c4 = cfg_v4(cfg)
    scan4 = load_scan(c4)
    st = scan_state(rows, scan4)
    if st.get("done", 0) < len(rows) - st.get("unreadable", 0):
        raise SystemExit(f"the whole-library v4 scan is not finished ({st}); run `scan-v4`")
    counts4 = era_hit_counts(rows, scan4, settings(c4))
    jobs = read_jsonl(V4_JOBS)
    res, bad = precision_report(jobs, read_jsonl(V4_ANSWERS), d)
    out(LOGS / "debates3_precision_v4_unparsed.jsonl").write_text(
        "".join(json.dumps({"id": a["id"], "reply": a["reply"]}) + "\n" for a in bad))  # fmt: skip
    path = OUT / "precision_v4.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    v3 = json.loads((OUT / "precision_v3.json").read_text())
    tab = precision_v4_table(cfg, v3, res["topics"], v3["hits_by_topic_era"], counts4)
    keep = {k: old[k] for k in ("samples", "rules_hash", "works_per_era", "sample_scan",
                                "hits_in_sampled_works") if k in old}  # fmt: skip
    full = {"post_hoc": POST_HOC, **keep, "judging": res["judging"], "models": res["models"],
            "counts": res["counts"], "complete": res["complete"],
            "precision_min": d["precision_min"], "min_rule_hits": v4(cfg)["min_rule_hits"],
            "hits_by_topic_era": counts4, "scan": st, **tab}  # fmt: skip
    write(path, stamp(full, cfg))
    print(json.dumps({"counts": res["counts"], "passing": tab["passing"],
                      "precision": {t: r["precision_v4"] for t, r in tab["topics"].items()}},
                     indent=1))  # fmt: skip
    return 0 if res["complete"] else 1


def check_v4(cfg: dict, rows: list[dict], which: str) -> dict:
    """Part A's known-answer check rerun with the v4 rules that pass (``which`` = passing) or with
    all 39 (``all``, descriptive). Every bar and setting is the third design's; the heresy-catalogue
    group is the third design's own (chosen by step 1's rules)."""
    names = list(v4(cfg)["topics"])
    if which == "passing":
        pv = json.loads((OUT / "precision_v4.json").read_text())
        if not pv.get("complete") or "passing" not in pv:
            raise SystemExit("the v4 precision reading is not complete")
        names = pv["passing"]
    c4 = cfg_v4(cfg, names)
    scan = load_scan(c4)
    st = scan_state(rows, scan)
    if st.get("done", 0) < len(rows) - st.get("unreadable", 0):
        flag = " --passing" if which == "passing" else ""
        raise SystemExit(f"the v4 scan is not finished ({st}); run `scan-v4{flag}`")
    d3, scan3 = settings(cfg), load_scan(cfg)
    n3 = list(d3["topics"])
    dec = pools(rows, scan3, d3, len(n3), n3)["decoy2_heresy_catalogues"]
    d = settings(c4)
    eras = Eras(rows, scan, d, len(names))
    compiled = compile_topics(d["topics"])
    chk = run_check(c4, rows, scan, eras, compiled, dec)
    res = {"post_hoc": POST_HOC, "which": which, "topics": names, "scan": st,
           "known_answer": chk}  # fmt: skip
    write(OUT / ("check_v4.json" if which == "passing" else "check_v4_all.json"), stamp(res, c4))
    print(json.dumps({g: {k: v for k, v in x.items() if k not in ("texts", "blocks")}
                      for g, x in chk["groups"].items()}, indent=1))  # fmt: skip
    print("passed" if chk["passed"] else "MISSED: the Book of Mormon is not scored")
    if which == "passing":
        rb = {"post_hoc": POST_HOC, "topics": names, "known_answer_passed": chk["passed"],
              "reference": chk["reference"]}  # fmt: skip
        if chk["passed"]:
            rb |= run_book(c4, rows, scan, eras, compiled, chk)
        else:
            rb["stopped"] = (
                "the known-answer check missed its bar; the Book of Mormon was not scored"
            )
        write(OUT / "result_v4.json", stamp(rb, c4))
    return res


# ------------------------------------------------------------------------------------ v4: Part B
def work_rows(ids: set[str]) -> dict[str, dict]:
    reg = {r["work_id"]: r for r in registry.load().to_pylist() if r["work_id"] in ids}
    cat = door.catalog(ids)
    return {i: {**cat[i], **reg[i]} for i in ids if i in cat and i in reg}


def topic_positions(ps: list[str], compiled: list, ti: int, min_hits: int) -> list[int]:
    return [i for i, p in enumerate(ps) if ti in topics_of(p, compiled, min_hits)]


def pick_reference(v4_pos: list[int], v3_pos: list[int], is_opp: list[bool], n: int, n_opp: int,
                   rng: np.random.Generator) -> list[int]:  # fmt: skip
    """Up to ``n`` positions: v4-rule passages first (v3-rule ones fill a short pool), of which at
    most ``n_opp`` from the opponent-reporting ones, the rest from the others, then any left."""
    pool = list(v4_pos)
    if len(pool) < n:
        extra = [p for p in v3_pos if p not in set(pool)]
        rng.shuffle(extra)
        pool += extra[: n - len(pool)]
    opp = [p for p in pool if is_opp[p]]
    rest = [p for p in pool if not is_opp[p]]
    rng.shuffle(opp)
    rng.shuffle(rest)
    take = opp[:n_opp]
    take += rest[: n - len(take)]
    if len(take) < n:
        take += [p for p in opp[n_opp:]][: n - len(take)]
    return sorted(take)


def first_group(groups: list) -> str:
    g = groups[0]
    return g if isinstance(g, str) else g[0]


def partb_jobs(cfg: dict, rows: list[dict]) -> dict:
    """Part B's questions: reference works, the book, and each era (private; quotes passages)."""
    from semantic.search import bom_queries

    pb, d, s = v4(cfg)["part_b"], settings(cfg), cfg["semantic"]
    seed = v4(cfg)["seed"]
    c4 = compile_topics(v4(cfg)["topics"])
    c3 = compile_topics(d["topics"])
    names = list(d["topics"])
    opp_re = re.compile(pb["opponent"])
    qs = d["part_b"]["controversies"]
    jobs, meta = [], []

    def add(jid: str, topic: str, text: str, **m) -> None:
        jobs.append({"id": jid, "prompt": part_b_prompt(topic, text)})
        meta.append({"id": jid, "topic": topic, **m})

    ids = {w for q in qs for ws in pb["references"][q].values() for w in ws}
    wr = work_rows(ids)
    for q in qs:
        ti = names.index(q)
        for side, ws in pb["references"][q].items():
            for w in ws:
                if w not in wr:
                    meta.append({"id": f"ref|{q}|{side}|{w}", "topic": q, "unreadable": True})
                    continue
                ps = passages(door.text_of(wr[w]), s["passage_words"], s["min_passage_words"])
                p4 = topic_positions(ps, c4, ti, d["min_hits"])
                p3 = topic_positions(ps, c3, ti, d["min_hits"])
                is_opp = [bool(opp_re.search(p)) for p in ps]
                rng = np.random.default_rng([seed, key_seed(f"ref:{q}:{w}")])
                for pos in pick_reference(p4, p3, is_opp, pb["reference_passages"],
                                          pb["opponent_passages"], rng):  # fmt: skip
                    add(
                        f"ref|{q}|{side}|{w}|{pos}",
                        q,
                        ps[pos],
                        kind="ref",
                        side=side,
                        work_id=w,
                        opponent=is_opp[pos],
                        rule="v4" if pos in p4 else "v3",
                    )
    bq = [x for x in bom_queries(s["passage_words"]) if x["words"] >= s["min_passage_words"]
          and x["kjv_share"] <= s["max_query_kjv_share"]]  # fmt: skip
    t3, t4 = d["topics"], v4(cfg)["topics"]
    vog = [re.compile(x["re"]) for x in v4(cfg)["vogel"]["markers"].values()]
    for q in qs:
        r3, r4 = re.compile(first_group(t3[q])), re.compile(first_group(t4[q]))
        low = [norm(x["text"]) for x in bq]
        pos = [i for i, p in enumerate(low) if r3.search(p) or r4.search(p)
               or (q in pb["book_vogel"] and any(v.search(p) for v in vog))]  # fmt: skip
        rng = np.random.default_rng([seed, key_seed(f"book:{q}")])
        take = sorted(rng.choice(pos, min(pb["book_passages"], len(pos)), replace=False).tolist()) \
            if pos else []  # fmt: skip
        meta.append({"id": f"book|{q}", "topic": q, "kind": "book_pool", "caught": len(pos)})
        for i in take:
            add(f"book|{q}|{i}", q, norm(bq[i]["text"]), kind="book")
    scan = load_scan(cfg_v4(cfg))
    by_id = {r["work_id"]: r for r in rows}
    want: dict[str, list[tuple[str, str, int]]] = {}
    for e in d["eras"]:
        works = [r["work_id"] for r in rows if r["era"] == e and not r["reprint"]
                 and scan.get(r["work_id"], {}).get("state") == "done"]  # fmt: skip
        for q in qs:
            ti = names.index(q)
            hits = [(w, h[0]) for w in works for h in scan[w]["hits"] if ti in h[1:]]
            rng = np.random.default_rng([seed, key_seed(f"era:{q}:{e}")])
            pick = rng.choice(len(hits), min(pb["era_passages"], len(hits)), replace=False) \
                if hits else []  # fmt: skip
            for i in pick:
                w, pos = hits[int(i)]
                want.setdefault(w, []).append((q, e, pos))
    for w, items in want.items():
        ps = passages(door.text_of(by_id[w]), s["passage_words"], s["min_passage_words"])
        for q, e, pos in items:
            add(f"era|{q}|{e}|{w}|{pos}", q, ps[pos], kind="era", era=e, work_id=w)
    out(PB_JOBS).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in jobs))
    out(PB_META).write_text("".join(json.dumps(m) + "\n" for m in meta))
    return dict(Counter(m.get("kind", "other") for m in meta))


def majority(c: Counter) -> str | None:
    sided = {k: v for k, v in c.items() if k != "NONE"}
    if not sided:
        return None
    top = max(sided.values())
    best = sorted(k for k, v in sided.items() if v == top)
    return best[0] if len(best) == 1 else "TIE"


def partb_report(cfg: dict, meta: list[dict], answers: list[dict]) -> tuple[dict, list[dict]]:
    """Part B's tables (no text): the judge's agreement with reference writers per question
    (bar on all and on opponent-reporting passages), the book's sides, each era's sides."""
    pb, d = v4(cfg)["part_b"], settings(cfg)
    m = {x["id"]: x for x in meta if x.get("kind") in ("ref", "book", "era")}
    last = {a["id"]: a for a in answers if a["id"] in m}
    got, bad = {}, []
    for i, a in last.items():
        v = part_b_parse(a["reply"], m[i]["topic"])
        if v is None:
            bad.append(a)
        else:
            got[i] = v
    res: dict = {}
    for q in d["part_b"]["controversies"]:
        ref = [(x, got[i]) for i, x in m.items() if x["topic"] == q and x["kind"] == "ref"
               and i in got]  # fmt: skip
        opp = [(x, v) for x, v in ref if x["opponent"]]
        agree = sum(v == x["side"] for x, v in ref)
        agree_o = sum(v == x["side"] for x, v in opp)
        by_side = {}
        for side in pb["references"][q]:
            xs = [(x, v) for x, v in ref if x["side"] == side]
            by_side[side] = {"n": len(xs), "agree": sum(v == side for _, v in xs),
                             "answers": dict(Counter(v for _, v in xs))}  # fmt: skip
        rate = round(agree / len(ref), 3) if ref else None
        rate_o = round(agree_o / len(opp), 3) if opp else None
        passed = bool(ref and opp and rate >= pb["judge_bar"] and rate_o >= pb["judge_bar"])
        book = Counter(got[i] for i, x in m.items() if x["topic"] == q and x["kind"] == "book"
                       and i in got)  # fmt: skip
        pool = next((x["caught"] for x in meta if x["id"] == f"book|{q}"), None)
        eras = {}
        for e in d["eras"]:
            c = Counter(got[i] for i, x in m.items() if x["topic"] == q and x["kind"] == "era"
                        and x["era"] == e and i in got)  # fmt: skip
            eras[e] = {"answers": dict(c), "n": sum(c.values()), "majority": majority(c)}
        bm = majority(book)
        res[q] = {"reference": {"n": len(ref), "agree": agree, "rate": rate,
                                "opponent_n": len(opp), "opponent_agree": agree_o,
                                "opponent_rate": rate_o, "by_side": by_side,
                                "passed": passed},
                  "book": {"caught_by_rule": pool, "read": sum(book.values()),
                           "answers": dict(book), "majority": bm},
                  "eras": eras,
                  "book_matches_era": {e: (bm is not None and bm == x["majority"])
                                       for e, x in eras.items()}}  # fmt: skip
    readable = [q for q, x in res.items() if x["reference"]["passed"]]
    match = {
        e: sum(
            res[q]["book_matches_era"][e]
            for q in readable
            if res[q]["book"]["majority"] not in (None, "TIE")
        )
        for e in d["eras"]
    }
    counts = {"questions": len(m), "answered": len(got), "unreadable": len(bad),
              "unanswered": len(m) - len(last)}  # fmt: skip
    ref_all = [(x, got[i]) for i, x in m.items() if x["kind"] == "ref" and i in got]
    pooled = round(sum(v == x["side"] for x, v in ref_all) / len(ref_all), 3) if ref_all else None
    return {"judging": JUDGING, "counts": counts, "complete": counts["answered"] ==
            counts["questions"], "judge_bar": pb["judge_bar"], "pooled_reference_rate": pooled,
            "readable_questions": readable, "book_matches_era_on_readable": match,
            "questions": res}, bad  # fmt: skip


def partb_score(cfg: dict) -> int:
    meta = read_jsonl(PB_META)
    res, bad = partb_report(cfg, meta, read_jsonl(PB_ANSWERS))
    out(LOGS / "debates3_partb_unparsed.jsonl").write_text(
        "".join(json.dumps({"id": a["id"], "reply": a["reply"]}) + "\n" for a in bad))  # fmt: skip
    chk = OUT / "check_v4.json"
    gate = json.loads(chk.read_text())["known_answer"]["passed"] if chk.exists() else None
    res = {
        "part_a_passed": gate,
        **({"gate": PB_NO_GATE} if gate is False else {}),
        "unreadable_works": [x["id"] for x in meta if x.get("unreadable")],
        **res,
    }
    write(OUT / "partb_v4.json", stamp(res, cfg))
    print(json.dumps({"counts": res["counts"], "readable": res["readable_questions"],
                      "match": res["book_matches_era_on_readable"],
                      "ref": {q: x["reference"]["rate"] for q, x in res["questions"].items()},
                      "book": {q: x["book"]["answers"] for q, x in res["questions"].items()}},
                     indent=1))  # fmt: skip
    return 0 if res["complete"] else 1


# ------------------------------------------------------------------------------------ v4: Vogel
def marker_counts(low: str, compiled: dict[str, re.Pattern]) -> dict[str, int]:
    return {m: sum(1 for _ in p.finditer(low)) for m, p in compiled.items()}


def rate_of(counts: dict[str, int], words: int) -> dict[str, float]:
    return {m: round(c / max(words, 1) * 1e5, 3) for m, c in counts.items()}


def body_jsd(a: dict[str, int], b: dict[str, int], alpha: float) -> float:
    keys = sorted(a)
    return jsd(shares(np.array([a[k] for k in keys], dtype=float), alpha),
               shares(np.array([b[k] for k in keys], dtype=float), alpha))  # fmt: skip


def vogel_outcome(dist: dict[str, dict[str, float]], check: bool) -> str:
    """The card's reading: the old orthodox case (B1 as near B3 as B2), period-specific (B1 apart
    from B3 and the book nearest B1), or neither."""
    if not check:
        return "not readable: the markers do not pick out the debate"
    b1 = "b1_anti_universalist_1775_1829"
    b2, b3 = "b2_universalist_1783_1824", "b3_eternal_punishment_1665_1740"
    if dist[b1][b3] <= dist[b1][b2]:
        return (
            "old case: American anti-Universalist writing carries the markers like "
            "1665-1740 writing"
        )
    near = min((k for k in dist["book"] if k != "book"), key=lambda k: dist["book"][k])
    if near == b1:
        return "period-specific: B1 stands apart from B3 and the book is nearest B1"
    return f"neither: B1 stands apart from B3 but the book is nearest {near}"


def vogel(cfg: dict, rows: list[dict]) -> dict:
    from semantic.search import bom_queries

    vg, d, s = v4(cfg)["vogel"], settings(cfg), cfg["semantic"]
    comp = {m: re.compile(x["re"]) for m, x in vg["markers"].items()}
    book_text = norm(" ".join(q["text"] for q in bom_queries(s["passage_words"])))
    bodies: dict[str, dict] = {}
    bc = marker_counts(book_text, comp)
    bw = len(book_text.split())
    bodies["book"] = {"works": 1, "words": bw, "counts": bc, "per_100k": rate_of(bc, bw)}
    wr = work_rows({w for ws in vg["bodies"].values() for w in ws})
    for name, ws in vg["bodies"].items():
        tot, words, per = Counter(), 0, {}
        for w in ws:
            if w not in wr:
                per[w] = {"state": "unreadable"}
                continue
            low = norm(door.text_of(wr[w]))
            c, n = marker_counts(low, comp), len(low.split())
            tot.update(c)
            words += n
            per[w] = {"year": wr[w]["year"], "words": n, "markers": sum(c.values()),
                      "present": sum(v > 0 for v in c.values())}  # fmt: skip
        cc = {m: tot[m] for m in comp}
        bodies[name] = {"works": len(ws), "words": words, "counts": cc,
                        "per_100k": rate_of(cc, words), "per_work": per}  # fmt: skip
    for name, era in vg["general"].items():
        pool = [r for r in rows if r["era"] == era and not r["reprint"]]
        _shuffle(pool, {"seed": v4(cfg)["seed"]}, f"vogel:{name}")
        tot, words, used = Counter(), 0, []
        for r in pool:
            if len(used) >= vg["general_works"]:
                break
            try:
                low = " ".join(norm(door.text_of(r)).split()[: vg["general_words"]])
            except OSError:
                continue
            tot.update(marker_counts(low, comp))
            words += len(low.split())
            used.append(r["work_id"])
        cc = {m: tot[m] for m in comp}
        bodies[name] = {"works": len(used), "words": words, "counts": cc,
                        "per_100k": rate_of(cc, words), "work_ids": used}  # fmt: skip
    for b in bodies.values():
        b["combined_per_100k"] = round(sum(b["counts"].values()) / max(b["words"], 1) * 1e5, 2)
        b["markers_present"] = sum(v > 0 for v in b["counts"].values())
    b1, b5 = bodies["b1_anti_universalist_1775_1829"], bodies["b5_print_1815_1829"]
    ratio = b1["combined_per_100k"] / b5["combined_per_100k"] if b5["combined_per_100k"] else None
    check = ratio is not None and ratio >= vg["check_ratio"]
    names = list(bodies)
    dist = {a: {b: round(body_jsd(bodies[a]["counts"], bodies[b]["counts"], d["alpha"]), 4)
                for b in names} for a in names}  # fmt: skip
    b3 = bodies["b3_eternal_punishment_1665_1740"]
    return {
        "source": "Vogel, 'Anti-Universalist Rhetoric in the Book of Mormon', in Metcalfe, ed., "
                  "New Approaches to the Book of Mormon (1993), 21-52",
        "markers": {m: {"page": x["page"]} for m, x in vg["markers"].items()},
        "replication": {"in_book": sum(v > 0 for v in bc.values()), "of": len(comp),
                        "absent_in_book": [m for m, v in bc.items() if v == 0]},
        "bodies": bodies,
        "check": {"b1_over_b5": round(ratio, 2) if ratio else None, "bar": vg["check_ratio"],
                  "passed": bool(check)},
        "distance": dist,
        "book_nearest": min((k for k in names if k != "book"), key=lambda k: dist["book"][k]),
        "book_has_b3_lacks": [m for m in comp if bc[m] > 0 and b3["counts"][m] == 0],
        "outcome": vogel_outcome(dist, check),
    }  # fmt: skip


# ------------------------------------------------------------------------------------ driver
def stamp(res: dict, cfg: dict) -> dict:
    res["settings_sha256"] = settings_hash(cfg)
    res["config_sha256"] = config.sha256_of_config()
    res["commit"] = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    return res


def write(path: Path, res: dict) -> None:
    out(path).write_text(json.dumps(res, indent=1) + "\n")
    print(f"-> {path}", flush=True)


def scan_state(rows: list[dict], scan: dict) -> dict:
    st = Counter(scan.get(r["work_id"], {}).get("state", "not attempted") for r in rows)
    return {"works": len(rows), **dict(st)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    cmds = ["topics", "scan", "replicate", "check", "run", "precision", "precision-score",
            "precision-agree", "partb", "partb-score", "secret-jobs", "secret-score", "scan-v4",
            "precision-v4", "precision-v4-score", "check-v4", "vogel"]  # fmt: skip
    ap.add_argument("cmd", choices=cmds)
    ap.add_argument("--passing", action="store_true", help="scan-v4: only the rules that pass")
    ap.add_argument("--all", action="store_true", help="check-v4: all 39 v4 rules (descriptive)")
    ap.add_argument(
        "--sample-works",
        type=int,
        default=0,
        help="scan-v4, precision-v4: only a seeded sample of N works per era",
    )
    a = ap.parse_args(argv)
    cfg = config.load()
    d = settings(cfg)
    if a.cmd == "partb-score":
        return partb_score(cfg)
    if a.cmd == "precision-score":
        return precision_score(cfg)
    if a.cmd == "precision-agree":
        d = settings(cfg)
        js = agree_jobs(read_jsonl(PRECISION_JOBS), d["precision_agree_n"], d["seed"])
        out(AGREE_JOBS).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in js))
        print(f"{len(js)} questions -> {AGREE_JOBS}")
        return 0
    if a.cmd == "secret-jobs":
        print(json.dumps(secret_jobs(cfg)))
        return 0
    if a.cmd == "secret-score":
        res = secret_score(cfg)
        if "refused" in res:
            print("refused:", res["refused"], json.dumps(res["answers"]))
            return 1
        write(OUT / "book_secret_v3.json", stamp(res, cfg))
        print(json.dumps({k: res[k] for k in ("check", "book", "agreement")}, indent=1))
        return 0 if res["check"]["passed"] else 1
    if a.cmd == "topics":
        allt, camp = topics_file(cfg)
        write(OUT / "topics_v3.json", stamp(allt, cfg))
        write(OUT / "campbell_topics_v3.json", stamp(camp, cfg))
        return 0
    rows = library_rows(cfg)
    if a.cmd == "precision-v4-score":
        return precision_v4_score(cfg, rows)
    if a.cmd == "scan-v4":
        names = None
        if a.passing:
            names = json.loads((OUT / "precision_v4.json").read_text())["passing"]
        some = sample_works(rows, d, a.sample_works, v4(cfg)["seed"]) if a.sample_works else rows
        scan = scan_library(cfg_v4(cfg, names), some)
        print(json.dumps(scan_state(some, scan)))
        return 0
    if a.cmd == "precision-v4":
        c4 = cfg_v4(cfg)
        scan4 = load_scan(c4)
        some = sample_works(rows, d, a.sample_works, v4(cfg)["seed"]) if a.sample_works else rows
        st = scan_state(some, scan4)
        if st.get("done", 0) < len(some) - st.get("unreadable", 0):
            raise SystemExit(f"the v4 scan of these works is not finished ({st})")
        seen = {j["id"] for j in read_jsonl(PRECISION_JOBS)}
        samples, counts = fresh_samples(c4, some, scan4, rewritten(cfg), v4(cfg)["seed"], seen)
        out(V4 / "precision_samples_v4.jsonl").write_text(
            "".join(json.dumps(x) + "\n" for x in samples))  # fmt: skip
        jobs = [{"id": x["id"], "prompt": judge_prompt(x["topic"], x["text"])} for x in samples]
        out(V4_JOBS).write_text("".join(json.dumps(j) + "\n" for j in jobs))
        write(OUT / "precision_v4.json", stamp({"post_hoc": POST_HOC, "samples": len(samples),
              "rules_hash": rules_hash(c4), "works_per_era": a.sample_works or "all",
              "sample_scan": st, "hits_in_sampled_works": counts,
              "judged": "not run"}, cfg))  # fmt: skip
        return 0
    if a.cmd == "check-v4":
        check_v4(cfg, rows, "all" if a.all else "passing")
        return 0
    if a.cmd == "partb":
        print(json.dumps(partb_jobs(cfg, rows)))
        return 0
    if a.cmd == "vogel":
        res = vogel(cfg, rows)
        write(OUT / "vogel_v4.json", stamp(res, cfg))
        print(
            json.dumps(
                {
                    k: res[k]
                    for k in (
                        "replication",
                        "check",
                        "book_nearest",
                        "book_has_b3_lacks",
                        "outcome",
                    )
                },
                indent=1,
            )
        )
        return 0
    if a.cmd == "scan":
        scan = scan_library(cfg, rows)
        print(json.dumps(scan_state(rows, scan)))
        return 0
    scan = load_scan(cfg)
    st = scan_state(rows, scan)
    if st.get("done", 0) < len(rows) - st.get("unreadable", 0):
        raise SystemExit(f"the scan is not finished ({st}); run `python -m lab.debates3 scan`")
    compiled = compile_topics(d["topics"])
    if a.cmd == "replicate":
        write(OUT / "replication_v3.json", stamp({"scan": st, **replicate(cfg, rows, scan)}, cfg))
        return 0
    if a.cmd == "precision":
        samples, counts = precision_samples(cfg, rows, scan)
        path = CARD / "precision_samples_v3.jsonl"
        out(path).write_text("".join(json.dumps(x) + "\n" for x in samples))
        jobs = [{"id": x["id"], "prompt": judge_prompt(x["topic"], x["text"])} for x in samples]
        out(CARD / "precision_jobs_v3.jsonl").write_text(
            "".join(json.dumps(j) + "\n" for j in jobs))  # fmt: skip
        write(OUT / "precision_v3.json", stamp({"samples": len(samples), "hits_by_topic_era":
                                                counts, "judged": "not run"}, cfg))  # fmt: skip
        return 0
    eras = Eras(rows, scan, d, len(d["topics"]))
    path = OUT / "check_v3.json"
    chk = None
    if a.cmd == "run" and path.exists():
        old = json.loads(path.read_text())
        if old.get("settings_sha256") == settings_hash(cfg):
            chk = old["known_answer"]
            print("known-answer check reused from check_v3.json (same settings)", flush=True)
    if chk is None:
        chk = run_check(cfg, rows, scan, eras, compiled)
        write(path, stamp({"scan": st, "known_answer": chk}, cfg))
    print(json.dumps({g: {k: v for k, v in x.items() if k not in ("texts", "blocks")}
                      for g, x in chk["groups"].items()}, indent=1))  # fmt: skip
    print("passed" if chk["passed"] else "MISSED: the Book of Mormon is not scored")
    if a.cmd == "check":
        return 0
    res = {"scan": st, "known_answer_passed": chk["passed"], "reference": chk["reference"]}
    if not chk["passed"]:
        res["stopped"] = "the known-answer check missed its bar; the Book of Mormon was not scored"
    else:
        res |= run_book(cfg, rows, scan, eras, compiled, chk)
        b = res["book_of_mormon"]
        print(
            json.dumps(
                {
                    k: b[k]
                    for k in (
                        "placed",
                        "nearest_share",
                        "median_distance",
                        "rank_e6",
                        "gap_e6_share",
                        "verdict",
                    )
                },
                indent=1,
            )
        )
    write(OUT / "result_v3.json", stamp(res, cfg))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
