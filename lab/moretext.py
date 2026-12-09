"""BOM-80/82/83/85: does more text change the first study's answers?

The study searched the Book of Mormon against its 1780-1830 library. This module reruns those
searches, with the study's own code, models and settings, over the library plus text the study
left out: the older books (every eligible volume dated before 1780, which the study holds and has
already indexed: EEBO-TCP 1473-1700, ECCO-TCP and Evans-TCP 1700-1779) and the period's
newspapers (Chronicling America, 1800-1830), which every study search set aside. No model is
trained or tuned. The card, written first, is
``data/private/lab/owner/2026-12-06-more-text/card.md``; settings are ``lab.moretext``.

1. ``news``: the newspaper pages' flags. The study's OCR rule (``ocr_excluded``) and page dedup
   are applied as they stand; then reprints: every kept page is cut as the passage index cuts a
   volume, each passage MinHashed over its word 5-grams, and passages that match an earlier
   passage on another page (LSH bands, MinHash agreement at least ``reprints.jaccard``) are
   flagged ``reprint``; the earliest member of each cluster is kept. Flags only; nothing deleted.
2. ``scan``: one pass over the added units (older books; kept newspaper pages, reprints out) for
   the masked Book of Mormon's 4-grams (rare phrases) and 5-grams (copied wording), and the
   study's seal check (4.2).
3. ``rare``: the rare-phrase ranking over the study's population plus the added units (rarity and
   null recomputed), three views; the run with nothing added must reproduce the study.
4. ``copied``: copied wording: seeds and candidates over ``bom:full`` plus the added units; the
   added candidates aligned with the study's passim settings and described as the study did.
5. ``embed-news``, ``semantic-scan``, ``semantic-score``: paraphrase. The kept newspaper
   passages embedded with the study's index model into a lab index; the Book of Mormon's query
   passages searched against them and against the older books' passages in the study's index;
   the best 100 per query merged with the study's window lists and scored by the study's rule.
6. ``sweep-*``: the author sweep over the older books' authors who have no study profile: the
   study's unit rules, King James masking, vocabulary, z-scoring, encoder and lead thresholds.
7. ``dating``: the study's dating models, not refitted, on newspaper pages they never saw.
8. ``paraphrase-*`` and ``story``: the added top-20 sources' best pairs read by two AI models
   (simulated judging, the study's triage question), and their story order (simulated event
   extraction, ``semantic.skeleton``'s settings).

Writes ids and numbers only under ``data/lab/moretext/``; derived tables that are large stay
under ``data/corpus/lab/moretext/`` (no text either).

Usage::

    python -m lab.moretext news [--workers 8]   # -> data/lab/moretext/news_pages.parquet
    python -m lab.moretext scan [--workers 8]   # -> data/corpus/lab/moretext/hits.parquet
    python -m lab.moretext rare                 # -> data/lab/moretext/rare.json
    python -m lab.moretext control              # newspapers' positive control -> rare.json
    python -m lab.moretext copied [--workers 8] # -> data/lab/moretext/copied.json
    python -m lab.moretext embed-news           # GPU -> data/corpus/lab/moretext/news_index/
    python -m lab.moretext semantic-scan        # GPU -> data/corpus/lab/moretext/semantic/
    python -m lab.moretext semantic-score       # -> data/lab/moretext/paraphrase.json
    python -m lab.moretext sweep-units          # -> data/lab/moretext/sweep_blocks.parquet
    python -m lab.moretext sweep-mask           # -> data/corpus/lab/moretext/sweep/spans.jsonl
    python -m lab.moretext sweep-tokens [--workers 8]
    python -m lab.moretext sweep-embed          # GPU -> data/corpus/lab/moretext/sweep/style.npz
    python -m lab.moretext sweep-score          # -> data/lab/moretext/sweep.json
    python -m lab.moretext dating               # -> data/lab/moretext/dating.json
    python -m lab.moretext paraphrase-jobs      # private jobs for lab.judge (first reading)
    python -m lab.moretext paraphrase-second-jobs
    python -m lab.moretext paraphrase-read      # -> paraphrase.json "reading"
    python -m lab.moretext rare-jobs            # private jobs for lab.judge (rare phrases)
    python -m lab.moretext rare-second-jobs
    python -m lab.moretext rare-read            # -> rare.json "reading"
    python -m lab.moretext story                # -> data/lab/moretext/story.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

from lab.paths import out
from metadata.config import derive_seed, stamp
from metadata.config import load as load_config

RES = Path("data/lab/moretext")
WORK = Path("data/corpus/lab/moretext")
NEWS = "chronicling_america"
_M1, _M2 = np.uint64(0xBF58476D1CE4E5B9), np.uint64(0x94D049BB133111EB)


def settings(cfg: dict | None = None) -> dict:
    return (cfg or load_config())["lab"]["moretext"]


def _mix(x: np.ndarray) -> np.ndarray:
    """splitmix64's finaliser on uint64 (wrapping arithmetic)."""
    with np.errstate(over="ignore"):
        x = (x ^ (x >> np.uint64(30))) * _M1
        x = (x ^ (x >> np.uint64(27))) * _M2
        return x ^ (x >> np.uint64(31))


def hash_seeds(n: int, seed_key: str, cfg: dict) -> np.ndarray:
    rng = np.random.default_rng(derive_seed(seed_key, cfg))
    return rng.integers(1, 2**63, size=n, dtype=np.uint64)


_NONWORD = re.compile(r"[^a-z0-9]+")


def shingles(text: str, n: int) -> np.ndarray:
    """Distinct hashed character ``n``-grams of the text lowercased, every run of other characters
    one space. Characters, not words: one OCR slip breaks ``n`` character shingles of several
    hundred, but every word n-gram it touches."""
    b = np.frombuffer(_NONWORD.sub(" ", text.lower()).strip().encode(), dtype=np.uint8)
    if len(b) < n:
        return np.zeros(0, dtype=np.uint64)
    h = np.zeros(len(b) - n + 1, dtype=np.uint64)
    with np.errstate(over="ignore"):
        for j in range(n):
            h = h * np.uint64(257) + b[j : len(b) - n + 1 + j].astype(np.uint64)
    return np.unique(_mix(h))


def minhash(sh: np.ndarray, seeds: np.ndarray) -> np.ndarray:
    """One MinHash signature (low 32 bits of each of ``len(seeds)`` minima)."""
    v = _mix(sh[None, :] ^ seeds[:, None]).min(axis=1)
    return (v & np.uint64(0xFFFFFFFF)).astype(np.uint32)


def band_key(sig: np.ndarray, b: int, bands: int) -> np.ndarray:
    """Band ``b``'s key per passage: the band's rows hashed together."""
    rows = sig.shape[1] // bands
    acc = np.full(sig.shape[0], np.uint64(b + 1), dtype=np.uint64)
    for j in range(rows):
        with np.errstate(over="ignore"):
            salt = np.uint64(j + 1) * _M1
        acc = _mix(acc ^ (sig[:, b * rows + j].astype(np.uint64) + salt))
    return acc


def reprint_links(sig: np.ndarray, page: np.ndarray, bands: int,
                  jaccard: float) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """Direct reprint links (later row, earlier row). Rows are in priority order (earliest first).
    In each LSH bucket every member is compared with the bucket's first (earliest) row; a link is
    made when the two rows are on different pages and agree on at least ``jaccard`` of the
    signature. A row with a link matches an earlier passage directly: it is a reprint."""
    n = sig.shape[0]
    src, dst = [], []
    idx = np.arange(n)
    for b in range(bands):
        key = band_key(sig, b, bands)
        order = np.lexsort((idx, key))
        k = key[order]
        start = np.r_[True, k[1:] != k[:-1]]
        grp = np.cumsum(start) - 1
        rep = order[np.flatnonzero(start)][grp]
        m = (rep != order) & (page[rep] != page[order])
        a, r = order[m], rep[m]
        for c in range(0, len(a), 500_000):  # bounded memory
            ac, rc = a[c : c + 500_000], r[c : c + 500_000]
            ok = (sig[ac] == sig[rc]).mean(axis=1) >= jaccard
            src.append(ac[ok])
            dst.append(rc[ok])
    if not src:
        return np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64)
    return np.concatenate(src), np.concatenate(dst)


def reprint_clusters(sig: np.ndarray, page: np.ndarray, bands: int, jaccard: float) -> np.ndarray:
    """Component label per passage over the direct links (for reporting only: chained links
    join passages that do not match each other)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components

    n = sig.shape[0]
    s, d = reprint_links(sig, page, bands, jaccard)
    if not len(s):
        return np.arange(n)
    g = coo_matrix((np.ones(len(s), dtype=np.int8), (s, d)), shape=(n, n))
    return connected_components(g, directed=False)[1]


# 1. newspaper pages ------------------------------------------------------------------------


def news_rows(cfg: dict) -> list[dict]:
    """Every Chronicling America page with text, with the study's OCR and dedup flags."""
    from metadata.dates import effective_year
    from metadata.pseudo_biblical import CATALOG, DUPES, VOLUMES

    vol = {r["work_id"]: r for r in pq.read_table(
        VOLUMES, columns=["work_id", "est_cer_clean", "ocr_excluded"]).to_pylist()
        if r["work_id"].startswith(NEWS)}  # fmt: skip
    nonkeeper = {r["work_id"] for r in pq.read_table(DUPES).to_pylist() if not r["is_keeper"]}
    cols = ["work_id", "source", "year", "date_raw", "has_text", "text_path", "title"]
    out_ = []
    for r in pq.read_table(CATALOG, columns=cols).to_pylist():
        if r["source"] != NEWS or not r["has_text"]:
            continue
        v = vol.get(r["work_id"], {})
        r["year"] = effective_year(r["work_id"], r["year"])
        r["est_cer_clean"] = v.get("est_cer_clean")
        r["ocr_excluded"] = bool(v.get("ocr_excluded", True))
        r["page_keeper"] = r["work_id"] not in nonkeeper
        out_.append(r)
    return sorted(out_, key=lambda r: (r["date_raw"] or "", r["work_id"]))


def _news_one(job: tuple[str, str, int, int, int, int, int, list[int]]) -> tuple:
    from semantic.index import spans

    wid, path, n, min_words, sh_n, min_sh, _, seeds = job
    s = np.array(seeds, dtype=np.uint64)
    try:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return wid, [], None
    sp = spans(text, n, min_words)
    sigs, rows = [], []
    for i, (a, b, w) in enumerate(sp):
        sh = shingles(text[a:b], sh_n)
        tested = len(sh) >= min_sh
        sigs.append(minhash(sh, s) if tested else np.zeros(len(s), dtype=np.uint32))
        rows.append((i, a, b, w, tested))
    return wid, rows, (np.stack(sigs) if sigs else None)


def news(workers: int) -> int:
    from ocr_fix.normalize import norm_path

    cfg = load_config()
    st, rp = cfg["semantic"], settings(cfg)["reprints"]
    seeds = hash_seeds(rp["hashes"], rp["seed"], cfg)
    pages = news_rows(cfg)
    kept = [r for r in pages if not r["ocr_excluded"] and r["page_keeper"] and r["year"]]
    print(f"{len(pages):,} pages; {len(kept):,} pass OCR and page dedup", flush=True)
    sig_path = out(WORK / "news_sigs.npz")
    page_of = {r["work_id"]: i for i, r in enumerate(kept)}
    if sig_path.exists():
        z = np.load(sig_path, allow_pickle=False)
        sig = z["sig"]
        meta = {c: z[c] for c in ("page", "passage", "char_begin", "char_end", "words", "tested")}
    else:
        jobs = [(r["work_id"], str(norm_path(r)), st["passage_words"], st["min_passage_words"],
                 rp["shingle"], rp["min_shingles"], 0, seeds.tolist()) for r in kept]  # fmt: skip
        cols: dict[str, list] = defaultdict(list)
        sigs, t0 = [], time.time()
        with ProcessPoolExecutor(workers) as pool:
            for k, (wid, rows, s) in enumerate(pool.map(_news_one, jobs, chunksize=16), 1):
                if s is None:
                    continue
                arr = np.array([x[:4] for x in rows], dtype=np.int64)
                cols["page"].append(np.full(len(rows), page_of[wid], dtype=np.int32))
                cols["passage"].append(arr[:, 0].astype(np.int32))
                cols["char_begin"].append(arr[:, 1])
                cols["char_end"].append(arr[:, 2])
                cols["words"].append(arr[:, 3].astype(np.int16))
                cols["tested"].append(np.array([x[4] for x in rows], dtype=bool))
                sigs.append(s)
                if k % 5000 == 0:
                    print(f"  {k:,}/{len(jobs):,} pages, {k / (time.time() - t0):.0f}/s",
                          flush=True)  # fmt: skip
        meta = {c: np.concatenate(v) for c, v in cols.items()}
        sig = np.concatenate(sigs)
        del sigs
        np.savez(out(sig_path.with_suffix(".tmp.npz")), sig=sig, **meta)
        sig_path.with_suffix(".tmp.npz").replace(sig_path)
    page, tested = meta["page"], meta["tested"]
    t_idx = np.flatnonzero(tested)
    n_pass = len(page)
    print(f"{n_pass:,} passages, {len(t_idx):,} tested for reprints", flush=True)
    ls, ld = reprint_links(sig[t_idx], page[t_idx], rp["bands"], rp["jaccard"])
    # a passage is a reprint when it matches an earlier passage on another page directly
    reprint = np.zeros(n_pass, dtype=bool)
    reprint[t_idx[np.unique(ls)]] = True
    # how many later passages match each earlier one directly (its reprint count, reported)
    copies = np.zeros(n_pass, dtype=np.int64)
    if len(ld):
        u, c = np.unique(ld, return_counts=True)
        copies[t_idx[u]] = c
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components

    nt = len(t_idx)
    g = coo_matrix((np.ones(len(ls), dtype=np.int8), (ls, ld)), shape=(nt, nt))
    comp_t = connected_components(g, directed=False)[1]
    comp = np.full(n_pass, -1, dtype=np.int64)
    comp[t_idx] = comp_t
    size = np.bincount(comp_t)
    csize = np.ones(n_pass, dtype=np.int64)
    csize[t_idx] = size[comp_t]
    wids = np.array([r["work_id"] for r in kept], dtype=object)
    passages = pa.table({
        "work_id": pa.array(wids[page].tolist()), "passage": meta["passage"],
        "char_begin": meta["char_begin"], "char_end": meta["char_end"], "words": meta["words"],
        "tested": tested, "cluster": comp, "cluster_size": csize, "reprint": reprint,
        "direct_copies": copies,
    })  # fmt: skip
    pq.write_table(passages, out(WORK / "news_passages.parquet"), compression="zstd")
    np_ = np.bincount(page, minlength=len(kept))
    nr = np.bincount(page, weights=reprint, minlength=len(kept)).astype(int)
    nw = np.bincount(page, weights=meta["words"], minlength=len(kept)).astype(int)
    nk = np.bincount(page, weights=meta["words"] * ~reprint, minlength=len(kept)).astype(int)
    per = {r["work_id"]: [int(np_[i]), int(nr[i]), int(nw[i]), int(nk[i])]
           for i, r in enumerate(kept)}  # fmt: skip
    rows = []
    for r in pages:
        p = per.get(r["work_id"], [0, 0, 0, 0])
        reason = ("ocr" if r["ocr_excluded"] else "duplicate_page" if not r["page_keeper"]
                  else "undated" if not r["year"] else "no_passages" if p[0] == 0
                  else "all_reprint" if p[0] == p[1] else "")  # fmt: skip
        rows.append({"work_id": r["work_id"], "date": r["date_raw"], "year": r["year"],
                     "est_cer_clean": r["est_cer_clean"], "ocr_excluded": r["ocr_excluded"],
                     "page_keeper": r["page_keeper"], "passages": p[0], "reprint_passages": p[1],
                     "words": p[2], "kept_words": p[3], "set_aside": reason})  # fmt: skip
    pq.write_table(pa.Table.from_pylist(rows), out(RES / "news_pages.parquet"), compression="zstd")
    reasons: dict[str, int] = defaultdict(int)
    for r in rows:
        reasons[r["set_aside"] or "kept"] += 1
    summary = {
        **stamp(),
        "pages": len(pages),
        "by_reason": dict(reasons),
        "passages": n_pass,
        "tested": int(len(t_idx)),
        "reprint_passages": int(reprint.sum()),
        "direct_links": int(len(ls)),
        "most_direct_copies": int(copies.max()) if len(copies) else 0,
        "chained_components_over_one": int((size > 1).sum()),
        "largest_chained_component": int(size.max()) if len(size) else 0,
        "kept_words": int(sum(r["kept_words"] for r in rows if not r["set_aside"])),
        "words_on_kept_pages": int(sum(r["words"] for r in rows if not r["set_aside"])),
    }
    (out(RES / "news_summary.json")).write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))
    return 0


def news_text(path: str, keep: list[tuple[int, int]]) -> str:
    """A page's searchable text: its kept passages, in order."""
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    return " ".join(text[a:b] for a, b in keep)


def news_kept_passages() -> dict[str, list[tuple[int, int]]]:
    t = pq.read_table(WORK / "news_passages.parquet",
                      columns=["work_id", "char_begin", "char_end", "reprint"])  # fmt: skip
    pages = {r["work_id"] for r in pq.read_table(RES / "news_pages.parquet").to_pylist()
             if not r["set_aside"]}  # fmt: skip
    out_: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for w, a, b, rpt in zip(*(t[c].to_pylist() for c in t.column_names), strict=True):
        if not rpt and w in pages:
            out_[w].append((a, b))
    return out_


# 2. scan -------------------------------------------------------------------------------------


def older_rows(cfg: dict) -> list[dict]:
    from reuse.exact import eligible_any_year

    before = settings(cfg)["older_before"]
    return sorted((r for r in eligible_any_year(cfg) if r["year"] < before),
                  key=lambda r: r["work_id"])  # fmt: skip


def added_units(cfg: dict) -> list[dict]:
    """(work_id, kind, path, keep spans or None) for every added unit."""
    from ocr_fix.normalize import norm_path

    split = settings(cfg)["older_split"]
    units = [{"work_id": r["work_id"], "kind": "older_1700" if r["year"] >= split
              else "older_pre1700", "year": r["year"], "path": str(norm_path(r)), "keep": None}
             for r in older_rows(cfg)]  # fmt: skip
    keep = news_kept_passages()
    cat = {r["work_id"]: r for r in news_rows(cfg)}
    for w in sorted(keep):
        r = cat[w]
        units.append({"work_id": w, "kind": "news", "year": r["year"],
                      "path": str(norm_path(r)), "keep": keep[w]})  # fmt: skip
    return units


_T: dict[str, set[int]] = {}


def _scan_one(job: tuple[str, str, list | None, str, str]) -> tuple:
    from metadata.sealed import shared_strings
    from reuse.rare import gram_ids, tokens

    wid, path, keep, g4, g5 = job
    if not _T:
        _T["4"] = {int(x) for x in Path(g4).read_text().split()}
        _T["5"] = {int(x) for x in Path(g5).read_text().split()}
    try:
        text = (news_text(path, keep) if keep is not None
                else Path(path).read_text(encoding="utf-8", errors="replace"))  # fmt: skip
    except OSError:
        return wid, 0, [], [], -1
    toks = tokens(text)
    return (
        wid,
        len(toks),
        sorted(gram_ids(toks, 4) & _T["4"]),
        sorted(gram_ids(toks, 5) & _T["5"]),
        shared_strings(text),
    )


def scan(workers: int) -> int:
    cfg = load_config()
    assert cfg["borrowing"]["ngram"] == 4 and cfg["kjv_mask"]["passim"]["ngram"] == 5
    units = added_units(cfg)
    dest = out(WORK / "hits.parquet")
    part = WORK / "hits_part.jsonl"
    done = set()
    if part.exists():
        for ln in part.read_text().splitlines():
            done.add(json.loads(ln)["work_id"])
    todo = [u for u in units if u["work_id"] not in done]
    print(f"{len(units):,} added units ({len(done):,} scanned)", flush=True)
    jobs = [(u["work_id"], u["path"], u["keep"], "data/reuse/bom/target_grams.txt",
             "data/reuse/exact/target_grams/bom.txt") for u in todo]  # fmt: skip
    t0 = time.time()
    with ProcessPoolExecutor(workers) as pool, out(part).open("a") as fh:
        for k, (wid, words, h4, h5, seal) in enumerate(pool.map(_scan_one, jobs, chunksize=16), 1):
            fh.write(json.dumps({"work_id": wid, "words": words, "hits4": h4, "hits5": h5,
                                 "seal": seal}) + "\n")  # fmt: skip
            if k % 5000 == 0:
                fh.flush()
                print(f"  {k:,}/{len(jobs):,} {k / (time.time() - t0):.0f}/s", flush=True)
    kind = {u["work_id"]: (u["kind"], u["year"]) for u in units}
    recs = [json.loads(ln) for ln in part.read_text().splitlines()]
    recs = [r | {"kind": kind[r["work_id"]][0], "year": kind[r["work_id"]][1]} for r in recs
            if r["work_id"] in kind]  # fmt: skip
    schema = pa.schema(
        [
            ("work_id", pa.string()),
            ("words", pa.int64()),
            ("hits4", pa.list_(pa.int64())),
            ("hits5", pa.list_(pa.int64())),
            ("seal", pa.int64()),
            ("kind", pa.string()),
            ("year", pa.int64()),
        ]
    )
    pq.write_table(pa.Table.from_pylist(recs, schema=schema), out(dest), compression="zstd")
    from metadata.sealed import MIN_SHARED

    by: dict[str, int] = defaultdict(int)
    sealed: dict[str, int] = defaultdict(int)
    for r in recs:
        by[r["kind"]] += 1
        sealed[r["kind"]] += int(r["seal"] >= MIN_SHARED)
    print(f"-> {dest}: {dict(by)}; sealed {dict(sealed)}")
    return 0


# 3. rare phrases ----------------------------------------------------------------------------

VIEWS = {
    "none": (),
    "older": ("older_1700", "older_pre1700"),
    "older_1700": ("older_1700",),
    "news": ("news",),
    "both": ("older_1700", "older_pre1700", "news"),
}


def _added(cfg: dict) -> tuple[list[dict], list[dict]]:
    """Scanned added units (sealed out) and the sealed ones."""
    from metadata.sealed import MIN_SHARED

    recs = [r for r in pq.read_table(WORK / "hits.parquet").to_pylist() if r["words"]]
    return ([r for r in recs if r["seal"] < MIN_SHARED],
            [r for r in recs if r["seal"] >= MIN_SHARED])  # fmt: skip


def study_rare_population(cfg: dict) -> list[dict]:
    """The study's rare-phrase population exactly as ``reuse.rare.score`` builds it."""
    from metadata.dates import catalog_years, effective_year
    from metadata.sealed import MIN_SHARED

    lo, hi = cfg["corpus"]["date_range"]
    years = catalog_years()
    recs = [r for r in pq.read_table("data/reuse/bom/hits.parquet").to_pylist() if r["words"]]
    seal = json.loads(Path("data/reuse/bom/sealed_check.json").read_text())["counts"]
    recs = [r for r in recs if seal.get(r["work_id"], 0) < MIN_SHARED]
    keep = []
    for r in recs:
        y = effective_year(r["work_id"], years.get(r["work_id"]))
        if y is not None and lo <= y <= hi:
            keep.append(r | {"kind": "study", "year": y})
    return keep


def rare_rank(recs: list[dict], cfg: dict) -> dict:
    """Densities, ranks and p-values over ``recs`` by the study's rule."""
    from reuse.rare import densities, doc_freq, p_value

    b = cfg["borrowing"]
    df = doc_freq(recs, b["df_by_text"])
    rare = {g for g, c in df.items() if c <= b["max_df"]}
    dens = densities(recs, rare, b["per_words"])
    null = np.array(list(dens.values()))
    order = sorted(dens, key=lambda w: (-dens[w], w))
    srt = np.sort(null)

    def p(x: float) -> float:
        return float((len(srt) - np.searchsorted(srt, x, "left") + 1) / (len(srt) + 1))

    assert abs(p(dens[order[0]]) - p_value(null, dens[order[0]])) < 1e-12
    hits = {r["work_id"]: r["hits"] for r in recs}
    return {
        "rare": rare,
        "dens": dens,
        "order": order,
        "p": p,
        "hits": hits,
        "p99": float(np.percentile(null, b["null_percentile"])),
    }


def rare() -> int:
    import re

    from eval.replicate import NAMED_SOURCES
    from metadata.pseudo_biblical import CATALOG

    cfg = load_config()
    s = settings(cfg)["rare"]
    study = study_rare_population(cfg)
    added, sealed = _added(cfg)
    added = [{"work_id": r["work_id"], "words": r["words"], "hits": r["hits4"], "kind": r["kind"],
              "year": r["year"]} for r in added]  # fmt: skip
    meta = {r["work_id"]: r for r in study + added}
    cols = ["work_id", "title", "author_norm"]
    want = set(meta)
    cat = {r["work_id"]: r for r in pq.read_table(CATALOG, columns=cols).to_pylist()
           if r["work_id"] in want}  # fmt: skip
    ref = json.loads(Path("data/reuse/bom/rare.json").read_text())
    pats = {**NAMED_SOURCES, "view_of_the_hebrews": r"view of the hebrews"}
    views = {}
    for name, kinds in VIEWS.items():
        recs = study + [r for r in added if r["kind"] in kinds]
        rk = rare_rank(recs, cfg)
        dens, order, rank = rk["dens"], rk["order"], {}
        rank = {w: i + 1 for i, w in enumerate(order)}

        def row(w: str, rk: dict = rk, rank: dict = rank) -> dict:
            return {"work_id": w, "kind": meta[w]["kind"], "year": meta[w]["year"],
                    "title": ((cat.get(w) or {}).get("title") or "")[:100],
                    "density": rk["dens"][w], "p": rk["p"](rk["dens"][w]), "rank": rank[w],
                    "shared": sum(g in rk["rare"] for g in rk["hits"][w])}  # fmt: skip

        named = {}
        for key, pat in pats.items():
            cands = [w for w in dens if meta[w]["kind"] == "study"
                     and re.search(pat, (cat.get(w) or {}).get("title") or "", re.I)]  # fmt: skip
            best = min(cands, key=lambda w: rank[w]) if cands else None
            named[key] = (
                None if best is None else row(best) | {"passes": rk["p"](dens[best]) <= s["max_p"]}
            )
        sig = [w for w in order if rk["p"](dens[w]) <= 1 - cfg["borrowing"]["null_percentile"]
               / 100]  # fmt: skip
        top = [row(w) for w in order[: s["top"]]]
        new_top = [r for r in top if r["kind"] != "study"]
        strong = [row(w) for w in sig if meta[w]["kind"] != "study"
                  and sum(g in rk["rare"] for g in rk["hits"][w]) >= s["min_shared"]]  # fmt: skip
        lost = [k for k in ("the_late_war", "first_book_of_napoleon")
                if named.get(k) and not named[k]["passes"]]  # fmt: skip
        views[name] = {
            "population": len(recs), "added_units": len(recs) - len(study),
            "rare_grams": len(rk["rare"]), "null_p99_density": rk["p99"],
            "significant": len(sig),
            "significant_added": sum(meta[w]["kind"] != "study" for w in sig),
            "top": top, "named": named,
            "added_in_top": len(new_top), "added_passing_with_min_shared": strong[:50],
            "named_lost": lost,
            "changes_list": bool(new_top), "changes_answer": bool(strong or lost),
        }  # fmt: skip
        print(f"{name}: {len(recs):,} units, {len(rk['rare']):,} rare, {len(sig)} significant, "
              f"{len(new_top)} added in top {s['top']}, {len(strong)} strong added, lost {lost}",
              flush=True)  # fmt: skip
    v0 = views["none"]
    repro = {"population": v0["population"] == ref["population"],
             "rare_grams": v0["rare_grams"] == ref["rare_grams"],
             "significant": v0["significant"] == ref["significant"],
             "top20": [r["work_id"] for r in v0["top"]] == [r["work_id"] for r in ref["top"][:20]],
             "named": all(abs(v0["named"][k]["density"] - ref["named"][k]["density"]) < 1e-9
                          for k in ("the_late_war", "first_book_of_napoleon"))}  # fmt: skip
    res = {**stamp(), "card": "data/private/lab/owner/2026-12-06-more-text/card.md",
           "study_reproduced": repro, "sealed_added": [
               {"work_id": r["work_id"], "kind": r["kind"], "year": r["year"],
                "strings": r["seal"]} for r in sorted(sealed, key=lambda r: -r["seal"])],
           "views": views}  # fmt: skip
    (out(RES / "rare.json")).write_text(json.dumps(res, indent=1) + "\n")
    print(f"reproduced: {repro} -> {RES / 'rare.json'}")
    return 0


def control() -> int:
    """The newspapers' positive control: pages the seal check marks; with fewer than
    ``control.min_sealed_pages``, seeded kept pages with the full text of *The Late War* appended
    (the study's catalog copy), each scored alone against the "both" population by the study's
    rare-phrase rule. Every planted page must pass (p at most 0.01)."""
    import random

    from ocr_fix.normalize import norm_path
    from reuse.rare import STAND_IN, gram_ids, tokens

    cfg = load_config()
    sc = settings(cfg)["control"]
    added, sealed = _added(cfg)
    sealed_news = [r for r in sealed if r["kind"] == "news"]
    res = json.loads((RES / "rare.json").read_text())
    if len(sealed_news) >= sc["min_sealed_pages"]:
        res["control"] = {"kind": "sealed pages", "pages": len(sealed_news)}
        out(RES / "rare.json").write_text(json.dumps(res, indent=1) + "\n")
        print("sealed pages exist; score them unsealed (not implemented)")
        return 1
    study = study_rare_population(cfg)
    base = study + [{"work_id": r["work_id"], "words": r["words"], "hits": r["hits4"],
                     "kind": r["kind"], "year": r["year"]} for r in added]  # fmt: skip
    target = {int(x) for x in Path("data/reuse/bom/target_grams.txt").read_text().split()}
    cat = {r["work_id"]: r for r in pq.read_table(
        "data/catalog/catalog.parquet", columns=["work_id", "source", "text_path"]).to_pylist()
        if r["work_id"] == STAND_IN}  # fmt: skip
    lw = Path(norm_path(cat[STAND_IN])).read_text(encoding="utf-8", errors="replace")
    units = {u["work_id"]: u for u in added_units(cfg) if u["kind"] == "news"}
    rng = random.Random(derive_seed(sc["planted_seed"], cfg))
    pick = rng.sample(sorted(units), sc["planted_pages"])
    rows = []
    for w in pick:
        u = units[w]
        toks = tokens(news_text(u["path"], u["keep"]) + " " + lw)
        rec = {"work_id": f"planted:{w}", "words": len(toks), "kind": "planted", "year": u["year"],
               "hits": sorted(gram_ids(toks, 4) & target)}  # fmt: skip
        rk = rare_rank(base + [rec], cfg)
        d = rk["dens"][rec["work_id"]]
        rows.append({"page": w, "words": rec["words"], "density": d, "p": rk["p"](d),
                     "shared": sum(g in rk["rare"] for g in rec["hits"]),
                     "rank": rk["order"].index(rec["work_id"]) + 1,
                     "passes": rk["p"](d) <= settings(cfg)["rare"]["max_p"]})  # fmt: skip
        print(rows[-1], flush=True)
    res["control"] = {"kind": "planted: The Late War appended to seeded kept pages",
                      "sealed_news_pages": len(sealed_news), "pages": rows,
                      "passes": all(r["passes"] for r in rows)}  # fmt: skip
    out(RES / "rare.json").write_text(json.dumps(res, indent=1) + "\n")
    print(f"control passes: {res['control']['passes']}")
    return 0


# 4. copied wording ---------------------------------------------------------------------------


def copied(workers: int) -> int:
    """Seeds and candidates over the study's ``bom:full`` plus the added units; the added
    candidates aligned as ``reuse.exact.align`` aligns, described as ``reuse.exact.sources``."""
    import bisect
    import unicodedata
    from collections import Counter
    from difflib import SequenceMatcher

    from metadata.sealed import MIN_SHARED, shared_strings
    from reuse import exact as X
    from reuse.rare import gram_ids, tokens

    cfg = load_config()
    rc, p = cfg["reuse"], cfg["kjv_mask"]["passim"]
    n, min_tokens = p["ngram"], cfg["kjv_mask"]["verbatim"]["min_tokens"]
    ids = json.loads((X.OUT / "searches.json").read_text())["searches"]["bom:full"]
    study_hits = X._search_hits("bom:full", ids)
    added, _ = _added(cfg)
    units = {u["work_id"]: u for u in added_units(cfg)}
    add_hits = {r["work_id"]: r["hits5"] for r in added}
    df: Counter = Counter()
    for h in study_hits.values():
        df.update(h)
    df_study = Counter(df)
    for h in add_hits.values():
        df.update(h)
    seeds = {g for g, c in df.items() if c <= rc["seed_max_df"]}
    seeds_study = {g for g, c in df_study.items() if c <= rc["seed_max_df"]}
    cands = sorted(w for w, h in add_hits.items() if sum(g in seeds for g in h) >= rc["min_seeds"])
    study_cands = [w for w, h in study_hits.items()
                   if sum(g in seeds_study for g in h) >= rc["min_seeds"]]  # fmt: skip
    study_still = [w for w, h in study_hits.items()
                   if sum(g in seeds for g in h) >= rc["min_seeds"]]  # fmt: skip
    print(f"{len(ids):,} study volumes + {len(add_hits):,} added; {len(seeds):,} seeds "
          f"(study {len(seeds_study):,}); {len(cands):,} added candidates; study candidates "
          f"{len(study_cands):,} -> {len(study_still):,}", flush=True)  # fmt: skip
    work = out(WORK / "copied" / "x").parent
    seeds_file = work / "seeds.txt"
    out(seeds_file).write_text("\n".join(map(str, sorted(seeds))))
    target = unicodedata.normalize("NFKC", X.targets_text(cfg, "bom"))
    ttoks = X._toks(target)
    starts = [t[1] for t in ttoks]
    pieces = X._pieces(target)
    # a page is aligned from a lab copy of its searchable text (reprints out), so the alignment
    # reads what was scanned; the copy is corpus text and stays on local disk
    paths = {}
    for w in cands:
        u = units[w]
        if u["keep"] is None:
            paths[w] = u["path"]
        else:
            dst = out(work / "pages" / (hashlib.sha1(w.encode()).hexdigest() + ".txt"))
            if not dst.exists():
                out(dst).write_text(news_text(u["path"], u["keep"]), encoding="utf-8")
            paths[w] = str(dst)

    def run_pass(vols: list[str], margin: int | None) -> list[dict]:
        found: list[dict] = []
        jobs = [(w, paths[w], n, margin) for w in vols]
        with ProcessPoolExecutor(workers, initializer=X._init_seeds,
                                 initargs=(str(seeds_file),)) as pool:  # fmt: skip
            stream = pool.map(X._regions_job, jobs, chunksize=16)
            for bi, batch in enumerate(X._batches(stream, p["batch_words"]), 1):
                by_id = {r["id"]: r for r in batch}
                for pb, pe in pieces:
                    docs = [{"id": f"t@{pb}", "series": "target", "text": target[pb:pe]}]
                    docs += [{"id": r["id"], "series": "source", "text": r["text"]}
                             for r in batch]  # fmt: skip
                    for a in X._passim(docs, work, cfg):
                        src = by_id[a["s"]]
                        tb, te = pb + a["tb"], pb + a["te"]
                        i, j = bisect.bisect_left(starts, tb), bisect.bisect_left(starts, te)
                        tw = [t[0] for t in ttoks[i:j]]
                        if len(tw) < min_tokens:
                            continue
                        sw = [t[0] for t in X._toks(src["text"][a["sb"] : a["se"]])]
                        tg = {X._hash(tw[x : x + n]) for x in range(len(tw) - n + 1)} & seeds
                        k = len(tg & {X._hash(sw[x : x + n]) for x in range(len(sw) - n + 1)})
                        if k < rc["min_seeds"]:
                            continue
                        sm = SequenceMatcher(a=tw, b=sw, autojunk=False)
                        same = sum(b.size for b in sm.get_matching_blocks())
                        at_edge = (src["edge_lo"] and a["sb"] < 200) or (
                            src["edge_hi"] and a["se"] > len(src["text"]) - 200
                        )
                        found.append({"work_id": src["work_id"], "t_begin": tb, "t_end": te,
                                      "t_tok_begin": i, "t_tok_end": j, "tokens": len(tw),
                                      "identity": round(same / len(tw), 4), "seeds": k,
                                      "at_edge": bool(at_edge), "margin": margin})  # fmt: skip
                print(f"  margin {margin} batch {bi}: {len(found):,} passages", flush=True)
        return found

    found = run_pass(cands, X.MARGINS[0]) if cands else []
    for margin in X.MARGINS[1:]:
        redo = sorted({r["work_id"] for r in found if r["at_edge"]})
        if not redo:
            break
        found = [r for r in found if r["work_id"] not in set(redo)] + run_pass(redo, margin)
    found.sort(key=lambda r: (r["work_id"], r["t_begin"], -r["tokens"]))
    kept: list[dict] = []
    for r in found:
        if kept and kept[-1]["work_id"] == r["work_id"] and r["t_begin"] < kept[-1]["t_end"]:
            continue
        kept.append(r)
    # describe each added source as reuse.exact.sources does (labels post hoc in the study)
    year = cfg["reuse"]["english_year"]["bom"]
    kjv = set()
    for ln in Path("data/kjv/kjv.jsonl").read_text().splitlines():
        kjv |= gram_ids(tokens(json.loads(ln)["text"]), 5)
    vols = []
    for wid in sorted({r["work_id"] for r in kept}):
        body = Path(paths[wid]).read_text(encoding="utf-8", errors="replace")
        ys = X._years(body)
        later = sum(c for y, c in ys.items() if y > year)
        modal = max(ys, key=ys.get) if ys else None
        rows = [x for x in kept if x["work_id"] == wid]
        ksh = []
        for x in rows:
            g = gram_ids(tokens(target[x["t_begin"] : x["t_end"]]), 5)
            ksh.append(len(g & kjv) / len(g) if g else 0.0)
        after = bool(modal and modal > year and later >= 10)
        seal = shared_strings(body)
        kind = (
            "later quotation"
            if after or seal >= MIN_SHARED
            else "missed Bible text"
            if min(ksh) >= 0.5
            else "shared period phrase"
        )
        vols.append({"work_id": wid, "kind_of_unit": units[wid]["kind"],
                     "year": units[wid]["year"], "passages": len(rows),
                     "tokens": sum(x["tokens"] for x in rows),
                     "longest_tokens": max(x["tokens"] for x in rows),
                     "mean_identity": sum(x["identity"] for x in rows) / len(rows),
                     "modal_year": modal, "after_target": after, "seal_strings": seal,
                     "kjv_share": ksh, "kind": kind})  # fmt: skip
    counts = {v["work_id"]: v for v in vols}
    cov = set()
    for r in kept:
        if counts[r["work_id"]]["kind"] == "shared period phrase":
            cov.update(range(r["t_tok_begin"], r["t_tok_end"]))
    s = settings(cfg)["copied"]
    real = [v for v in vols if v["kind"] == "shared period phrase"]
    longest = max((v["longest_tokens"] for v in real), default=0)
    share = len(cov) / len(ttoks)
    res = {**stamp(), "card": "data/private/lab/owner/2026-12-06-more-text/card.md",
           "study_volumes": len(ids), "added_units": len(add_hits), "seeds": len(seeds),
           "seeds_study": len(seeds_study), "added_candidates": len(cands),
           "study_candidates": len(study_cands), "study_candidates_still": len(study_still),
           "passages": len(kept), "sources": len(vols), "target_tokens": len(ttoks),
           "added_share_shared_period_phrase": share,
           "longest_added_passage_tokens": longest,
           "by_kind": {k: sum(v["kind"] == k for v in vols) for k in
                       ("later quotation", "missed Bible text", "shared period phrase")},
           "by_unit": {k: sum(v["kind_of_unit"] == k for v in vols) for k in
                       ("older_1700", "older_pre1700", "news")},
           "changes_answer": bool(longest > s["study_longest_tokens"]
                                  or share >= s["study_share"]),
           "volumes": vols,
           "rows": [{k: r[k] for k in ("work_id", "t_tok_begin", "t_tok_end", "tokens",
                                        "identity", "seeds")} for r in kept]}  # fmt: skip
    (out(RES / "copied.json")).write_text(json.dumps(res, indent=1) + "\n")
    print(f"{len(kept)} passages from {len(vols)} added units; shared period phrase share "
          f"{share:.4%}, longest {longest} -> {RES / 'copied.json'}")  # fmt: skip
    return 0


# 5. paraphrase -------------------------------------------------------------------------------

NEWS_INDEX = WORK / "news_index"
SEM = WORK / "semantic"
NEWS_BIT = 1 << 62  # global passage ids of the newspaper index carry this bit


def embed_news(pages_per_shard: int = 1000) -> int:
    """The kept newspaper passages (reprints out) embedded with the study's index model and
    settings into shards of the study index's format. Resumes at the first shard without
    ``.done``."""
    from semantic.index import META, _model

    cfg = load_config()
    s = cfg["semantic"]
    t = pq.read_table(WORK / "news_passages.parquet")
    keep = news_kept_passages()
    pages = sorted(keep)
    paths = {r["work_id"]: r for r in news_rows(cfg)}
    from ocr_fix.normalize import norm_path

    sel = {(w, a) for w in pages for a, _ in keep[w]}
    rows = [r for r in t.select(["work_id", "passage", "char_begin", "char_end", "words"])
            .to_pylist() if (r["work_id"], r["char_begin"]) in sel]  # fmt: skip
    by: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by[r["work_id"]].append(r)
    NEWS_INDEX.mkdir(parents=True, exist_ok=True)
    out(NEWS_INDEX / "settings.json").write_text(json.dumps({**stamp(), "semantic": s}) + "\n")
    st = None
    t0, n = time.time(), 0
    for k in range(0, len(pages), pages_per_shard):
        name = NEWS_INDEX / f"shard_{k // pages_per_shard:05d}"
        if name.with_suffix(".done").exists():
            continue
        st = st or _model(cfg)
        meta, texts = [], []
        for w in pages[k : k + pages_per_shard]:
            text = Path(norm_path(paths[w])).read_text(encoding="utf-8", errors="replace")
            for r in by[w]:
                meta.append(r)
                texts.append(" ".join(text[r["char_begin"] : r["char_end"]].split()))
        vec = st.encode(texts, batch_size=s["batch_size"], normalize_embeddings=True,
                        convert_to_numpy=True, show_progress_bar=False)  # fmt: skip
        tmp = name.with_suffix(".tmp.npy")
        np.save(out(tmp), vec.astype(np.float16))
        tmp.rename(name.with_suffix(".npy"))
        pq.write_table(pa.Table.from_pylist(meta, schema=META), out(name.with_suffix(".parquet")))
        out(name.with_suffix(".done")).write_text(
            json.dumps({"pages": len(pages[k : k + pages_per_shard]), "passages": len(meta)}) + "\n"
        )
        n += len(meta)
        print(f"{name.name}: {len(meta):,} passages; {n / (time.time() - t0):.0f}/s", flush=True)
    print("embed-news complete")
    return 0


def _news_shards() -> list[Path]:
    return [d.with_suffix("") for d in sorted(NEWS_INDEX.glob("shard_*.done"))]


def _older_gallery(cfg: dict) -> set[str]:
    from metadata.sealed import sealed_ids

    return {r["work_id"] for r in older_rows(cfg)} - sealed_ids()


def semantic_scan() -> int:
    """The Book of Mormon's query passages against the older books' passages (in the study's
    index) and the newspapers' (the lab index): the ``semantic.keep`` best per query for each,
    in half precision and rescored in full, as ``semantic.corpus.scan``. Checkpointed per shard."""
    import torch

    from semantic.corpus import CELLS
    from semantic.corpus import WORK as SWORK
    from semantic.index import _done

    cfg = load_config()
    keep = cfg["semantic"]["keep"]
    dev = "mps" if torch.backends.mps.is_available() else "cpu"
    qv = torch.from_numpy(np.load(SWORK / "q_bom.npz")["q"]).to(dev)
    study_shards = [Path(p) for p in json.loads((SWORK / "scan_done.json").read_text())["shards"]]
    assert [d.with_suffix("") for d in _done()] == study_shards
    older = _older_gallery(cfg)
    SEM.mkdir(parents=True, exist_ok=True)
    state, done_p = out(SEM / "scan_state.npz"), SEM / "scan_done.json"
    jobs = [("older", si, b) for si, b in enumerate(study_shards)]
    jobs += [("news", si, b) for si, b in enumerate(_news_shards())]
    nq = qv.shape[0]
    top = {g: [torch.full((nq, keep), -2.0, device=dev),
               torch.full((nq, keep), -1, dtype=torch.int64, device=dev)]
           for g in ("older", "news")}  # fmt: skip
    done: list[str] = []
    if done_p.exists():
        done = json.loads(done_p.read_text())["done"]
        z = np.load(state)
        for g in top:
            top[g] = [torch.from_numpy(z[f"{g}|s"]).to(dev), torch.from_numpy(z[f"{g}|i"]).to(dev)]

    def save() -> None:
        arr = {}
        for g, (s_, i_) in top.items():
            arr[f"{g}|s"], arr[f"{g}|i"] = s_.cpu().numpy(), i_.cpu().numpy()
        np.savez(out(SEM / "scan_state.tmp.npz"), **arr)
        (SEM / "scan_state.tmp.npz").replace(state)
        out(done_p).write_text(json.dumps({"done": done}))

    t0, last = time.time(), time.time()
    for g, si, base in jobs:
        tag = f"{g}:{base.name}"
        if tag in done:
            continue
        wids = pq.read_table(base.with_suffix(".parquet"), columns=["work_id"])["work_id"]
        if g == "older":
            enc = wids.dictionary_encode().combine_chunks()
            ok = np.array([w in older for w in enc.dictionary.to_pylist()], dtype=bool)
            rows = np.flatnonzero(ok[enc.indices.to_numpy()]) if ok.any() else np.array([], int)
        else:
            rows = np.arange(len(wids))
        if len(rows):
            vec = np.load(base.with_suffix(".npy"), mmap_mode="r")
            step = max(4096, CELLS // nq)
            for c in range(0, len(rows), step):
                rc = rows[c : c + step]
                v = torch.from_numpy(np.ascontiguousarray(vec[rc])).to(dev)
                gid = (si << 32) | rc.astype(np.int64)
                if g == "news":
                    gid = gid | NEWS_BIT
                gid = torch.from_numpy(gid).to(dev)
                kk = min(keep, len(rc))
                _, idx = torch.topk(qv @ v.T, kk, dim=1)
                exact = torch.einsum("qd,qkd->qk", qv.float(), v[idx].float())
                s_, i_ = top[g]
                best, pos = torch.topk(torch.cat([s_, exact], 1), keep, dim=1)
                top[g] = [best, torch.gather(torch.cat([i_, gid[idx]], 1), 1, pos)]
        done.append(tag)
        if dev == "mps":
            torch.mps.empty_cache()
        if time.time() - last > 600:
            save()
            last = time.time()
            print(f"  {len(done)}/{len(jobs)} shards, {time.time() - t0:.0f}s", flush=True)
    save()
    print("semantic-scan complete")
    return 0


def _decode_all(ids: np.ndarray, study_shards: list[Path]) -> dict[int, tuple]:
    from semantic.corpus import _decode

    ids = ids[ids >= 0]
    news = ids[(ids & NEWS_BIT) != 0]
    out_ = _decode(ids[(ids & NEWS_BIT) == 0], study_shards)
    for k, v in _decode(news & ~NEWS_BIT, _news_shards()).items():
        out_[k | NEWS_BIT] = v
    return out_


def semantic_score() -> int:
    """The study's Book of Mormon scoring (``semantic.corpus.score``) on its window's lists merged
    with the added ones, per view; the view with nothing added must reproduce the study."""
    import random

    from reuse.exact import BIBLE
    from semantic.corpus import WORK as SWORK
    from semantic.corpus import _cat, _genre, _source_scores, _volume_words, galleries

    cfg = load_config()
    s, ms = cfg["semantic"], settings(cfg)["paraphrase"]
    info = json.loads((SWORK / "scan_done.json").read_text())
    study_shards = [Path(p) for p in info["shards"]]
    st = np.load(SWORK / "scan_state.npz")
    base_s, base_i = st["bom|bom:window|s"], st["bom|bom:window|i"]
    lab = np.load(SEM / "scan_state.npz")
    q = np.load(SWORK / "q_bom.npz")
    scored = q["kjv_share"] <= s["max_query_kjv_share"]
    sw = int(q["words"][scored].sum())
    where = _decode_all(np.concatenate([base_i.ravel(), lab["older|i"].ravel(),
                                        lab["news|i"].ravel()]), study_shards)  # fmt: skip
    gal, moved = galleries(cfg)
    window = gal["bom:window"]
    older = _older_gallery(cfg)
    news_words: dict[str, int] = defaultdict(int)
    for d in _news_shards():
        tt = pq.read_table(d.with_suffix(".parquet"), columns=["work_id", "words"])
        for r in tt.group_by("work_id").aggregate([("words", "sum")]).to_pylist():
            news_words[r["work_id"]] += int(r["words_sum"])
    vwords = {**_volume_words(), **news_words}
    genre = _genre()
    cat = _cat({w for w, *_ in where.values()} | window | older)
    ncat = {r["work_id"]: r for r in news_rows(cfg)}
    title = {w: (c["title"] or "") for w, c in cat.items()}
    title |= {w: r["title"] or "" for w, r in ncat.items()}
    bible = {w for w, t in title.items() if BIBLE.search(t)}
    ref = json.loads(Path("data/semantic/corpus_bom.json").read_text())
    kind = {}
    for w in older:
        kind[w] = "older"
    for w in news_words:
        kind[w] = "news"

    def year(w: str) -> int | None:
        return (
            (ncat.get(w) or {}).get("year") if w in news_words else (cat.get(w) or {}).get("year")
        )

    views = {"none": (), "older": ("older",), "news": ("news",), "both": ("older", "news")}
    res_views = {}
    for name, extra in views.items():
        cs = [base_s] + [lab[f"{g}|s"] for g in extra]
        ci_ = [base_i] + [lab[f"{g}|i"] for g in extra]
        sc_all, ix_all = np.concatenate(cs, 1), np.concatenate(ci_, 1)
        hv, pars = [], []
        for i in range(len(sc_all)):
            cand, seen = [], set()
            for a, b in zip(sc_all[i], ix_all[i], strict=True):
                m = where.get(int(b)) if b >= 0 else None
                if m and m[:2] not in seen:
                    seen.add(m[:2])
                    cand.append((float(a), int(b), m))
            cand = sorted(cand, key=lambda x: -x[0])[: s["keep"]]
            ok = [(a, b, m) for a, b, m in cand if a > q["bar"][i]]
            hv.append({m[0] for *_, m in ok})
            pars.append(ok)
        src = _source_scores(hv, scored, sw)
        gallery = (
            window
            | {w for w in older if "older" in extra}
            | (set(news_words) if "news" in extra else set())
        )
        pool: dict[str, list[str]] = defaultdict(list)
        for w in sorted(gallery - bible):
            if w in vwords:
                pool[genre.get(w, "uncertain")].append(w)
        ranked = sorted((w for w in src if w not in bible), key=lambda w: (-src[w], w))
        lo_ci = _boot_lower(hv, scored, q["words"], ranked, s, cfg)
        rows = []
        for rank, w in enumerate(ranked, 1):
            g, n = genre.get(w, "uncertain"), vwords.get(w, 0)
            f = s["null_length_factor"]
            cands = [x for x in pool[g] if x != w and n / f <= vwords[x] <= n * f]
            rng = random.Random(derive_seed(f"{s['null_seed']}:bom:{w}", cfg))
            null = np.array([src.get(x, 0.0) for x in
                             rng.sample(cands, min(s["null_volumes"], len(cands)))])  # fmt: skip
            p99 = (float(np.percentile(null, cfg["borrowing"]["null_percentile"]))
                   if len(null) else None)  # fmt: skip
            rows.append({"rank": rank, "work_id": w, "kind": kind.get(w, "study"),
                         "year": year(w), "genre": g, "words": n, "score": src[w],
                         "score_ci95_low": lo_ci[w], "null_p99": p99,
                         "stands_out": bool(p99 is not None and lo_ci[w] > p99)})  # fmt: skip
        top = rows[: ms["top"]]
        jos = sum("josephus" in title.get(r["work_id"], "").lower() for r in top)
        named = {}
        for key, pat in (
            ("view_of_the_hebrews", "view of the hebrews"),
            ("late_war", "late war"),
            ("napoleon", "first book of napoleon"),
        ):
            hits = [r for r in rows if pat in title.get(r["work_id"], "").lower()
                    and r["kind"] == "study"]  # fmt: skip
            named[key] = ({"work_id": hits[0]["work_id"], "rank": hits[0]["rank"],
                           "stands_out": hits[0]["stands_out"]} if hits else None)  # fmt: skip
        listed_bible = sorted((w for w in src if w in bible), key=lambda w: -src[w])[:50]
        res_views[name] = {
            "gallery_volumes": len(gallery), "parallels": sum(len(p) for p in pars),
            "sources": len(rows), "stand_out": sum(r["stands_out"] for r in rows),
            "stand_out_added": sum(r["stands_out"] and r["kind"] != "study" for r in rows),
            "top": [r | {"title": title.get(r["work_id"], "")[:100]} for r in top],
            "josephus_in_top": jos, "named": named,
            "added_in_top": [r["work_id"] for r in top if r["kind"] != "study"],
            "bible_listed": [{"work_id": w, "kind": kind.get(w, "study"), "year": year(w),
                              "score": src[w]} for w in listed_bible[:20]],
            "added_first": bool(top and top[0]["kind"] != "study"),
        }  # fmt: skip
        if name == "both":
            prow = [{"query": i, "work_id": m[0], "passage": m[1], "char_begin": m[2],
                     "char_end": m[3], "score": a, "bar": float(q["bar"][i]),
                     "kind": kind.get(m[0], "study")}
                    for i, ok in enumerate(pars) for a, _, m in ok
                    if kind.get(m[0], "study") != "study"]  # fmt: skip
            pq.write_table(pa.Table.from_pylist(prow), out(SEM / "parallels_added.parquet"))
        print(f"{name}: {res_views[name]['sources']:,} sources, "
              f"{res_views[name]['stand_out']} stand out, added in top "
              f"{res_views[name]['added_in_top']}, Josephus {jos}", flush=True)  # fmt: skip
    v0 = res_views["none"]
    repro = {"sources": v0["sources"] == ref["sources"],
             "stand_out": v0["stand_out"] == ref["stand_out"],
             "top20": {r["work_id"] for r in v0["top"]} == set(ref["top_search_sources"]),  # ties
             "top_scores": all(abs(a["score"] - b["score"]) < 1e-9 for a, b in
                               zip(v0["top"], ref["ranking"][:20], strict=True))}  # fmt: skip
    ref_named = {k: v for k, v in v0["named"].items()}
    flips = {k: [ref_named[k] and ref_named[k]["stands_out"],
                 res_views["both"]["named"][k] and res_views["both"]["named"][k]["stands_out"]]
             for k in ref_named}  # fmt: skip
    both = res_views["both"]
    res = {
        **stamp(),
        "card": "data/private/lab/owner/2026-12-06-more-text/card.md",
        "study_reproduced": repro,
        "views": res_views,
        "named_flips": flips,
        "changes_list": bool(both["added_in_top"]),
        "changes_answer_by_rank": bool(
            both["added_first"]
            or both["josephus_in_top"] < ms["min_josephus"]
            or any(a != b for a, b in flips.values())
        ),
    }
    (out(RES / "paraphrase.json")).write_text(json.dumps(res, indent=1) + "\n")
    print(f"reproduced {repro} -> {RES / 'paraphrase.json'}")
    return 0


def _boot_lower(hv: list[set[str]], scored: np.ndarray, words: np.ndarray, ids: list[str],
                s: dict, cfg: dict) -> dict[str, float]:  # fmt: skip
    """The 2.5th percentile of each source's score over ``semantic.bootstrap`` resamples of the
    scored queries, as ``semantic.corpus.score``'s ``boot_ci`` (same seed and draws)."""
    widx = np.flatnonzero(scored)
    col = {w: j for j, w in enumerate(ids)}
    h = np.zeros((len(widx), len(ids)), dtype=np.float32)
    for r, i in enumerate(widx):
        for w in hv[i]:
            if w in col:
                h[r, col[w]] = 1
    rng = np.random.default_rng(derive_seed(s["bootstrap_seed"], cfg))
    b = rng.integers(0, len(widx), (s["bootstrap"], len(widx)))
    mult = np.zeros((s["bootstrap"], len(widx)), dtype=np.float32)
    np.add.at(mult, (np.arange(s["bootstrap"])[:, None], b), 1)
    bw = mult @ words[widx].astype(np.float32)
    out_: dict[str, float] = {}
    for c in range(0, len(ids), 2000):
        bs = 10000 * (mult @ h[:, c : c + 2000]) / bw[:, None]
        lo = np.percentile(bs, 2.5, axis=0)
        out_ |= {w: float(lo[j]) for j, w in enumerate(ids[c : c + 2000])}
    return out_


# 6. author sweep -----------------------------------------------------------------------------

SWEEP = WORK / "sweep"


def older_authors(cfg: dict) -> dict[str, dict[str, list[tuple[str, int]]]]:
    """``sweep.units.authors``'s rules over the older books: personal-name, non-corporate
    authors with at least ``sweep.min_words`` words there and no study profile."""
    import re as _re

    from reuse.exact import _title_key
    from style_embed.data import _named
    from sweep.units import OUT as SOUT
    from sweep.units import volume_words

    s, se = cfg["sweep"], cfg["style_embed"]
    bad = _re.compile(r"\b(" + "|".join(_re.escape(c) for c in se["corporate"]) + r")\b")
    ids = _older_gallery(cfg)
    study = {a["author"] for a in pq.read_table(SOUT / "authors.parquet").to_pylist()}
    nwords = volume_words()
    from semantic.corpus import _volume_words

    sem_words = _volume_words()
    by: dict[str, dict[str, list]] = defaultdict(lambda: defaultdict(list))
    cols = ["work_id", "author_norm", "title"]
    for r in pq.read_table("data/catalog/catalog.parquet", columns=cols).to_pylist():
        a = (r["author_norm"] or "").strip()
        if r["work_id"] not in ids or not _named(a) or bad.search(a) or a in study:
            continue
        key = " ".join(_title_key(r["title"]).split()[: se["work_title_words"]])
        n = nwords.get(r["work_id"]) or sem_words.get(r["work_id"], 0)
        by[a][key].append((r["work_id"], n))
    return {a: {k: sorted(v) for k, v in sorted(ws.items())} for a, ws in sorted(by.items())
            if sum(n for v in ws.values() for _, n in v) >= s["min_words"]}  # fmt: skip


def sweep_units() -> int:
    import random

    from sweep.units import sample

    cfg = load_config()
    s = cfg["sweep"]
    swept = older_authors(cfg)
    rows, auth = [], []
    for a, ws in swept.items():
        rng = random.Random(derive_seed(f"{s['block_seed']}:{a}", cfg))
        got = sample(ws, s["max_blocks"], s["block_words"], rng)
        for i, (v, st) in enumerate(got):
            rows.append({"block_id": f"profile:{a}:{i}", "author": a, "role": "profile",
                         "work_id": v, "start": st, "words": s["block_words"]})  # fmt: skip
        auth.append(
            {
                "author": a,
                "works": len(ws),
                "volumes": sum(len(v) for v in ws.values()),
                "words": sum(n for v in ws.values() for _, n in v),
                "blocks": len(got),
            }
        )
    pq.write_table(pa.Table.from_pylist(auth), out(RES / "sweep_authors.parquet"))
    pq.write_table(pa.Table.from_pylist(rows), out(RES / "sweep_blocks.parquet"))
    print(f"{len(auth):,} older authors, {len(rows):,} blocks -> {RES}")
    return 0


def sweep_mask() -> int:
    """King James masking of the blocks as ``kjv_mask.run sweep`` masks the study's (its
    batching, passim settings and resolution), written to the lab."""
    from dataclasses import replace

    from kjv_mask import run as K
    from kjv_mask.align import registered_params, resolve
    from sweep.units import block_text

    if not K.validation_passed():
        raise SystemExit("kjv_mask.validate has not passed")
    params = registered_params()
    blocks = pq.read_table(RES / "sweep_blocks.parquet").to_pylist()
    need = {b["work_id"] for b in blocks}
    cat = {r["work_id"]: r for r in pq.read_table(
        "data/catalog/catalog.parquet", columns=["work_id", "source", "text_path"]).to_pylist()
        if r["work_id"] in need}  # fmt: skip
    docs = [{"id": b["block_id"], "words": b["words"],
             "load": lambda r=cat[b["work_id"]], b=b: block_text(r, b["start"], b["words"])}
            for b in blocks]  # fmt: skip
    batches = K._batches(K._units(docs))
    found: dict[str, list] = {d["id"]: [] for d in docs}
    work = out(SWEEP / "passim" / "x").parent
    for i, batch in enumerate(batches, 1):
        pdocs, where = K._materialise(batch)
        for pid, spans in K.mask_resilient(pdocs, work, params, log=[]).items():
            doc_id, offset = where[pid]
            found[doc_id] += [replace(x, start=x.start + offset, end=x.end + offset) for x in spans]
        if i % 20 == 0:
            print(f"  batch {i}/{len(batches)}", flush=True)
    dest = out(SWEEP / "spans.jsonl")
    with dest.with_suffix(".tmp").open("w") as fh:
        for d in docs:
            fh.write(
                json.dumps({"id": d["id"], "spans": [x.__dict__ for x in resolve(found[d["id"]])]})
                + "\n"
            )
    dest.with_suffix(".tmp").replace(dest)
    print(f"{len(docs):,} blocks masked -> {dest}")
    return 0


def _author_tokens(job: tuple[str, list[dict], dict]) -> tuple[str, list[str]]:
    from classic.features import tokenize
    from segment.build import original_words
    from sweep.units import block_text

    a, blocks, cat = job
    toks: list[str] = []
    for b in blocks:
        text = block_text(cat[b["work_id"]], b["start"], b["words"])
        toks += tokenize(" ".join(original_words(text, b["spans"])))
    return a, toks


def bom_discovery() -> list[str]:
    """The 22 discovery chunks as the blind run scored them (sealed rows the key marks)."""
    from blind.seal import KEY, SEALED

    key = json.loads(KEY.read_text())
    split = json.loads(Path("data/bom/segments/split.json").read_text())["assignment"]
    rows = [json.loads(ln) for ln in SEALED.read_text().splitlines()]
    return [r["id"] for r in rows if key[r["id"]]["kind"] == "bom"
            and split.get(key[r["id"]]["chunk_id"]) == "discovery"]  # fmt: skip


def sweep_score(workers: int = 6) -> int:
    """Each older author's distance to the 22 discovery chunks under both signals, with the
    study's vocabulary, z-scoring and encoder; the code check on 200 study authors first."""
    import random
    from collections import Counter

    from blind.seal import SEALED
    from classic.features import relative_frequencies, tokenize
    from sweep.calibrate import _load, distances
    from sweep.units import OUT as SOUT

    cfg = load_config()
    ss = settings(cfg)["sweep"]
    vocab = json.loads((SOUT / "vocabulary.json").read_text())["vocabulary"]
    mfw, sty = _load("mfw.npz", "X"), _load("style.npz", "V")
    authors = sorted(u.split(":", 1)[1] for u in mfw if u.startswith("profile:"))
    gm = np.stack([mfw[f"profile:{a}"] for a in authors]).astype(np.float64)
    mean, std = gm.mean(axis=0), gm.std(axis=0, ddof=1)
    std[std == 0] = 1.0
    disc = set(bom_discovery())
    rows = [json.loads(ln) for ln in SEALED.read_text().splitlines()]
    q = [r for r in rows if r["id"] in disc]
    qtok = [tokenize(r["text"]) for r in q]
    qm = np.stack([relative_frequencies(Counter(t), vocab) for t in qtok])
    z = np.load("data/corpus/blind/sweep_distances.npz")
    zi = [z["ids"].tolist().index(r["id"]) for r in q]
    zauth = z["authors"].tolist()
    rng = random.Random(derive_seed(ss["check_seed"], cfg))
    pick = rng.sample(authors, ss["check_authors"])
    chk_m = distances(np.stack([mfw[f"profile:{a}"] for a in pick]).astype(np.float64),
                      qm, "mfw", mean, std)  # fmt: skip
    ref_m = z["mfw"][zi][:, [zauth.index(a) for a in pick]].mean(axis=0)
    check = {"authors": len(pick), "mfw_max_abs_diff": float(np.abs(chk_m - ref_m).max())}
    style_ok = (SWEEP / "style.npz").exists()
    if style_ok:
        from style_embed.benchmark import MODEL, embedder

        emb = embedder(MODEL, cfg)
        qs = np.stack([emb(t) for t in qtok])
        chk_s = distances(np.stack([sty[f"profile:{a}"] for a in pick]).astype(np.float64),
                          qs, "style")  # fmt: skip
        ref_s = z["style"][zi][:, [zauth.index(a) for a in pick]].mean(axis=0)
        check["style_max_abs_diff"] = float(np.abs(chk_s - ref_s).max())
    check["passes"] = all(v <= ss["check_tol"] for k, v in check.items() if k.endswith("diff"))
    print(f"code check: {check}", flush=True)
    om = np.load(SWEEP / "mfw.npz")
    names = om["units"].tolist()
    dm = distances(om["X"].astype(np.float64), qm, "mfw", mean, std)
    t = json.loads((SOUT / "calibration.json").read_text())["lead_threshold"]
    study_near = json.loads(Path("data/blind/unblinded.json").read_text())["methods"]["sweep"][
        "nearest_20"
    ]
    res: dict = {**stamp(), "card": "data/private/lab/owner/2026-12-06-more-text/card.md",
                 "code_check": check, "older_authors": len(names), "thresholds": t,
                 "query_chunks": len(q), "style_done": style_ok}  # fmt: skip
    if style_ok:
        sv = np.load(SWEEP / "style.npz")
        assert sv["units"].tolist() == names
        ds = distances(sv["V"].astype(np.float64), qs, "style")
        lead = (dm < t["mfw"]) & (ds < t["style"])
        both = [{"author": a, "mfw": float(m), "style": float(s_), "kind": "older"}
                for a, m, s_ in zip(names, dm, ds, strict=True)]  # fmt: skip
        merged = sorted(both + [x | {"kind": "study"} for x in study_near],
                        key=lambda x: x["mfw"] + x["style"])[: ss["nearest"]]  # fmt: skip
        res |= {"leads": [names[j] for j in np.flatnonzero(lead)], "lead_count": int(lead.sum()),
                "nearest_20": merged,
                "older_in_nearest": [x["author"] for x in merged if x["kind"] == "older"],
                "nearest_older": sorted(both, key=lambda x: x["mfw"] + x["style"])[:20],
                "changes_answer": bool(lead.any()),
                "changes_list": any(x["kind"] == "older" for x in merged)}  # fmt: skip
    else:
        order = np.argsort(dm)[:20]
        res |= {"mfw_only_nearest": [{"author": names[j], "mfw": float(dm[j])} for j in order],
                "mfw_under_threshold": int((dm < t["mfw"]).sum())}  # fmt: skip
    (out(RES / "sweep.json")).write_text(json.dumps(res, indent=1) + "\n")
    print(f"-> {RES / 'sweep.json'}: leads {res.get('lead_count')}")
    return 0


def sweep_tokens(workers: int) -> int:
    """Each older author's profile tokens (blocks, King James spans out, benchmark word form),
    then their relative frequencies over the study's 300 words."""
    from collections import Counter
    from multiprocessing import Pool

    from classic.features import relative_frequencies
    from sweep.units import OUT as SOUT

    vocab = json.loads((SOUT / "vocabulary.json").read_text())["vocabulary"]
    spans = {json.loads(ln)["id"]: json.loads(ln)["spans"]
             for ln in (SWEEP / "spans.jsonl").read_text().splitlines()}  # fmt: skip
    blocks = pq.read_table(RES / "sweep_blocks.parquet").to_pylist()
    need = {b["work_id"] for b in blocks}
    cat = {r["work_id"]: r for r in pq.read_table(
        "data/catalog/catalog.parquet", columns=["work_id", "source", "text_path"]).to_pylist()
        if r["work_id"] in need}  # fmt: skip
    by: dict[str, list[dict]] = defaultdict(list)
    for b in blocks:
        by[b["author"]].append(b | {"spans": spans[b["block_id"]]})
    jobs = [(a, bs, {b["work_id"]: cat[b["work_id"]] for b in bs}) for a, bs in sorted(by.items())]
    names, X = [], []
    tok_dir = out(SWEEP / "tokens" / "x").parent
    with Pool(workers) as pool:
        for a, toks in pool.imap(_author_tokens, jobs, chunksize=8):
            if not toks:
                continue
            names.append(a)
            X.append(relative_frequencies(Counter(toks), vocab))
            h = hashlib.sha1(a.encode()).hexdigest()
            out(tok_dir / f"{h}.txt").write_text(" ".join(toks), encoding="utf-8")
    np.savez_compressed(out(SWEEP / "mfw.npz"), X=np.stack(X).astype(np.float32),
                        units=np.array(names))  # fmt: skip
    print(f"{len(names):,} older authors' tokens and frequencies -> {SWEEP}")
    return 0


def sweep_embed() -> int:
    """Each older author's style vector with the registered encoder (GPU)."""
    from style_embed.benchmark import MODEL, embedder

    cfg = load_config()
    names = np.load(SWEEP / "mfw.npz")["units"].tolist()
    emb = embedder(MODEL, cfg)
    V = []
    for k, a in enumerate(names, 1):
        h = hashlib.sha1(a.encode()).hexdigest()
        V.append(emb((SWEEP / "tokens" / f"{h}.txt").read_text(encoding="utf-8").split()))
        if k % 1000 == 0:
            print(f"  {k:,}/{len(names):,}", flush=True)
    np.savez_compressed(out(SWEEP / "style.npz"), V=np.stack(V).astype(np.float32),
                        units=np.array(names))  # fmt: skip
    print(f"{len(names):,} style vectors -> {SWEEP / 'style.npz'}")
    return 0


# 7. dating -----------------------------------------------------------------------------------


def dating() -> int:
    """The study's grammar and lexical dating models (not refitted) on newspaper pages they never
    saw: a seeded sample of kept pages per year; grammar from the printed text, lexical from the
    normalised text, each cut into ``dating.segment_words`` segments as the study cuts them."""
    import random

    import joblib

    from dating import classifier as C
    from dating import features as F

    cfg = load_config()
    d, sd = cfg["dating"], settings(cfg)["dating"]
    edges = C.bin_edges(d)
    models = joblib.load(C.LEX / "models.joblib")
    vocab = json.loads((C.OUT / "models.json").read_text())["lexical"]["vocabulary"]
    kept = {r["work_id"] for r in pq.read_table(RES / "news_pages.parquet").to_pylist()
            if not r["set_aside"]}  # fmt: skip
    rows = [r for r in news_rows(cfg) if r["work_id"] in kept]
    by: dict[int, list[dict]] = defaultdict(list)
    for r in rows:
        by[r["year"]].append(r)
    lo, hi = sd["years"]
    rng = random.Random(derive_seed(sd["seed"], cfg))
    sample = [r for y in range(lo, hi + 1) for r in
              rng.sample(sorted(by[y], key=lambda r: r["work_id"]),
                         min(sd["pages_per_year"], len(by[y])))]  # fmt: skip
    recs = []
    for r in sample:
        pg = C.text_segments(C.printed(r), d["segment_words"])
        nm = C.text_segments(C.normalised(r), d["segment_words"])
        k = min(len(pg), len(nm))
        keep = [i for i in range(k) if C.is_prose(F.tokens(pg[i]), d)
                and len(pg[i].split()) >= d["segment_words"]]  # fmt: skip
        if not keep:
            continue
        g = C.predict_texts([pg[i] for i in keep], models, vocab, d)["grammar"]
        lx = C.predict_texts([nm[i] for i in keep], models, vocab, d)["lexical"]
        for name, prob in (("grammar", g), ("lexical", lx)):
            for p in prob:
                med, a, b = C.summary(p, edges, d["interval"])
                recs.append({"work_id": r["work_id"], "year": r["year"], "model": name,
                             "median": med, "low": a, "high": b})  # fmt: skip
    res: dict = {
        **stamp(),
        "card": "data/private/lab/owner/2026-12-06-more-text/card.md",
        "pages_sampled": len(sample),
        "segment_words": d["segment_words"],
    }
    val = json.loads((C.OUT / "validation.json").read_text())["held_out"]
    lo_w, hi_w = cfg["corpus"]["date_range"]
    for name in ("grammar", "lexical"):
        rs = [x for x in recs if x["model"] == name]
        err = np.array([x["median"] - x["year"] for x in rs])
        res[name] = {
            "segments": len(rs), "pages": len({x["work_id"] for x in rs}),
            "mae_years": float(np.abs(err).mean()), "bias_years": float(err.mean()),
            "median_abs_error": float(np.median(np.abs(err))),
            "interval_coverage": float(np.mean([x["low"] <= x["year"] <= x["high"] for x in rs])),
            "share_median_in_1780_1830": float(np.mean([lo_w <= x["median"] <= hi_w
                                                        for x in rs])),
            "study_held_out_1780_1830": {k: (val.get(name) or {}).get("1780-1830", {}).get(k)
                                         for k in ("mae_years", "bias_years",
                                                   "interval_coverage", "share_median_window")},
            "by_decade": {str(dec): float(np.abs(np.array([x["median"] - x["year"] for x in rs
                                                           if x["year"] // 10 * 10 == dec])).mean())
                          for dec in (1800, 1810, 1820, 1830)
                          if any(x["year"] // 10 * 10 == dec for x in rs)},
        }  # fmt: skip
        print(name, {k: v for k, v in res[name].items() if k != "by_decade"}, flush=True)
    (out(RES / "dating.json")).write_text(json.dumps(res, indent=1) + "\n")
    print(f"-> {RES / 'dating.json'}")
    return 0


# 8. reading the new pairs, and story order --------------------------------------------------

NOTES = Path("data/private/lab/owner/2026-12-06-more-text")


def parse_label(reply: str, job: dict | None = None) -> str | None:
    """The study's triage label (BIBLICAL, COMMON, SPECIFIC) from a reply, or None."""
    from semantic.triage import parse

    got = parse(reply or "")
    return got[0] if got else None


def _added_top(cfg: dict) -> list[dict]:
    res = json.loads((RES / "paraphrase.json").read_text())
    return [r for r in res["views"]["both"]["top"] if r["kind"] != "study"]


def _passage_text(work_id: str, a: int, b: int, cfg: dict) -> str:
    from ocr_fix.normalize import norm_path

    if work_id.startswith(NEWS):
        row = next(r for r in news_rows(cfg) if r["work_id"] == work_id)
    else:
        row = next(r for r in older_rows(cfg) if r["work_id"] == work_id)
    return " ".join(Path(norm_path(row)).read_text(encoding="utf-8", errors="replace")[a:b].split())


def paraphrase_jobs() -> int:
    """For each added source in the paraphrase top 20, its best pairs (largest margin over the
    query's bar) as the study's triage question; first reading (private job file)."""
    from semantic.search import bom_queries
    from semantic.triage import PROMPT

    cfg = load_config()
    ms = settings(cfg)["paraphrase"]
    top = _added_top(cfg)
    par = pq.read_table(SEM / "parallels_added.parquet").to_pylist()
    queries = bom_queries(cfg["semantic"]["passage_words"])
    jobs = []
    for r in top:
        best = sorted((p for p in par if p["work_id"] == r["work_id"]),
                      key=lambda p: p["bar"] - p["score"])[: ms["pairs_per_source"]]  # fmt: skip
        for p in best:
            b = _passage_text(p["work_id"], p["char_begin"], p["char_end"], cfg)
            jobs.append({"id": f"{p['work_id']}:{p['query']}:{p['passage']}",
                         "source": p["work_id"],
                         "prompt": PROMPT.format(title=r["title"], year=r["year"],
                                                 a=queries[p["query"]]["text"], b=b)})  # fmt: skip
    path = out(NOTES / "jobs_first.jsonl")
    path.write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(f"{len(jobs)} pairs from {len(top)} added top-20 sources -> {path}")
    return 0


def _answers(name: str) -> dict[str, str]:
    p = NOTES / name
    if not p.exists():
        return {}
    rows = [json.loads(ln) for ln in p.read_text().splitlines() if ln.strip()]
    return {r["id"]: lab for r in rows if (lab := parse_label(r["reply"])) is not None}


READ_FILES = {  # group -> (first jobs, first answers, second jobs, second answers)
    "paraphrase": ("jobs_first.jsonl", "answers_first.jsonl", "jobs_second.jsonl",
                   "answers_second.jsonl"),
    "rare": ("jobs_rare_first.jsonl", "answers_rare_first.jsonl", "jobs_rare_second.jsonl",
             "answers_rare_second.jsonl"),
}  # fmt: skip


def _context_at(text: str, gram: int, n: int) -> str | None:
    """``n`` words either side of the first 4-gram of ``text`` whose hashed id is ``gram`` (the
    study's tokenisation, ``reuse.rare``), cut from the original text."""
    import unicodedata

    from reuse.rare import _WORD

    t = unicodedata.normalize("NFKC", text)
    spans = [(m.start(), m.end(), m.group(0).lower()) for m in _WORD.finditer(t)]
    for i in range(len(spans) - 3):
        g = " ".join(x[2] for x in spans[i : i + 4])
        h = int.from_bytes(hashlib.blake2b(g.encode(), digest_size=8).digest(), "big") >> 1
        if h == gram:
            lo, hi = spans[max(0, i - n)][0], spans[min(len(spans), i + 4 + n) - 1][1]
            return " ".join(t[lo:hi].split())
    return None


def rare_units(res: dict) -> list[tuple[str, str]]:
    """(work_id, view) for every added unit in a rare-phrase top 20 or passing with at least
    ``rare.min_shared`` phrases, each with the first view (both, older, older_1700, news) that
    lists it."""
    seen: dict[str, str] = {}
    for view in ("both", "older", "older_1700", "news"):
        v = res["views"][view]
        for r in v["top"] + v["added_passing_with_min_shared"]:
            if r["kind"] != "study" and r["work_id"] not in seen:
                seen[r["work_id"]] = view
    return list(seen.items())


def rare_jobs() -> int:
    """The rare phrases each added top-20 (or strongly passing) unit shares with the masked Book
    of Mormon, at most ``reading.rare_per_unit`` a unit (seeded), each 40 words either side in both
    texts, as the study's triage question; first reading (private job file)."""
    import random

    from reuse.rare import bom_text
    from semantic.triage import CONTEXT, PROMPT

    cfg = load_config()
    rs = settings(cfg)["reading"]
    res = json.loads((RES / "rare.json").read_text())
    units = rare_units(res)
    study = study_rare_population(cfg)
    added, _ = _added(cfg)
    added = [{"work_id": r["work_id"], "words": r["words"], "hits": r["hits4"], "kind": r["kind"],
              "year": r["year"]} for r in added]  # fmt: skip
    rare_by_view = {}
    for view in {v for _, v in units}:
        recs = study + [r for r in added if r["kind"] in VIEWS[view]]
        rare_by_view[view] = rare_rank(recs, cfg)["rare"]
    hits = {r["work_id"]: r["hits"] for r in added}
    au = {u["work_id"]: u for u in added_units(cfg)}
    titles = {r["work_id"]: (r["title"], r["year"]) for v in res["views"].values()
              for r in v["top"] + v["added_passing_with_min_shared"]}  # fmt: skip
    bom = bom_text()
    rng = random.Random(derive_seed(rs["rare_seed"], cfg))
    jobs, missing = [], 0
    for w, view in units:
        grams = sorted(g for g in hits[w] if g in rare_by_view[view])
        pick = sorted(rng.sample(grams, min(rs["rare_per_unit"], len(grams))))
        u = au[w]
        text = (news_text(u["path"], u["keep"]) if u["keep"] is not None
                else Path(u["path"]).read_text(encoding="utf-8", errors="replace"))  # fmt: skip
        title, year = titles[w]
        for g in pick:
            a, b = _context_at(bom, g, CONTEXT), _context_at(text, g, CONTEXT)
            if not a or not b:
                missing += 1
                continue
            jobs.append({"id": f"rare:{w}:{g}", "source": w, "view": view, "shared": len(grams),
                         "prompt": PROMPT.format(title=title, year=year, a=a, b=b)})  # fmt: skip
    path = out(NOTES / READ_FILES["rare"][0])
    path.write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(f"{len(jobs)} phrases from {len(units)} added units ({missing} not located) -> {path}")
    return 0


def second_jobs(group: str) -> int:
    """Every first-labelled pair for the blind second model (card addendum 2026-12-08)."""
    f_jobs, f_ans, s_jobs, _ = READ_FILES[group]
    jobs = [json.loads(ln) for ln in (NOTES / f_jobs).read_text().splitlines()]
    first = _answers(f_ans)
    pick = [j for j in jobs if j["id"] in first]
    path = out(NOTES / s_jobs)
    path.write_text("".join(json.dumps(j) + "\n" for j in pick))
    print(f"{len(pick)} of {len(jobs)} pairs for the second reading -> {path}")
    return 0


def kappa(f1: dict[str, str], f2: dict[str, str], ids: list[str]) -> dict:
    """Agreement and Cohen's kappa of two label maps over ``ids``."""
    from collections import Counter

    n = len(ids)
    if not n:
        return {"n": 0, "agreement": None, "kappa": None}
    po = sum(f1[i] == f2[i] for i in ids) / n
    c1, c2 = Counter(f1[i] for i in ids), Counter(f2[i] for i in ids)
    pe = sum(c1[k] * c2[k] for k in ("BIBLICAL", "COMMON", "SPECIFIC")) / n**2
    return {"n": n, "agreement": po, "kappa": (po - pe) / (1 - pe) if pe < 1 else None}


def _card_subset(jobs: list[dict], first: dict[str, str], cfg: dict) -> list[str]:
    """The pairs the card's first rule would have sent to the second model: every first-reading
    SPECIFIC and a seeded share of the rest."""
    import random

    ms = settings(cfg)["paraphrase"]
    rng = random.Random(derive_seed(ms["second_seed"], cfg))
    return [j["id"] for j in jobs if j["id"] in first
            and (first[j["id"]] == "SPECIFIC" or rng.random() < ms["second_share"])]  # fmt: skip


def read(group: str) -> int:
    """Labels of both readings (simulated judging by an AI model): counts, agreement, Cohen's
    kappa (all pairs, and the card's first subset), the pairs both call SPECIFIC, per source;
    merged into the group's result file as ``reading``."""
    from collections import Counter

    cfg = load_config()
    f_jobs, f_ans, _, s_ans = READ_FILES[group]
    jobs = [json.loads(ln) for ln in (NOTES / f_jobs).read_text().splitlines()]
    f1, f2 = _answers(f_ans), _answers(s_ans)
    both = [j["id"] for j in jobs if j["id"] in f1 and j["id"] in f2]
    sub = [i for i in _card_subset(jobs, f1, cfg) if i in f2]
    spec = [i for i in both if f1[i] == f2[i] == "SPECIFIC"]
    src = {j["id"]: j["source"] for j in jobs}
    per = {}
    for w in dict.fromkeys(j["source"] for j in jobs):
        ids = [i for i in both if src[i] == w]
        per[w] = {"read": len(ids),
                  "first": dict(Counter(f1[i] for i in ids)),
                  "second": dict(Counter(f2[i] for i in ids)),
                  "specific_both": sum(i in spec for i in ids)}  # fmt: skip
    reading = {"note": "simulated judging by an AI model (first sonnet, second opus, blind to the "
                       "first); a model, not a person, did this reading",
               "items": len(jobs), "first_labelled": len(f1), "both_labelled": len(both),
               "first_counts": dict(Counter(f1[i] for i in both)),
               "second_counts": dict(Counter(f2[i] for i in both)),
               "all": kappa(f1, f2, both), "card_subset": kappa(f1, f2, sub),
               "confusion": {f"{a}|{b}": n for (a, b), n in
                             sorted(Counter((f1[i], f2[i]) for i in both).items())},
               "specific_both": [{"item": i, "source": src[i]} for i in spec],
               "by_source": per}  # fmt: skip
    p = RES / ("paraphrase.json" if group == "paraphrase" else "rare.json")
    res = json.loads(p.read_text())
    res["reading"] = reading
    if group == "paraphrase":
        res["changes_answer"] = bool(res["changes_answer_by_rank"] or spec)
    else:
        mp = settings(cfg)["rare"]["max_p"]
        passing = {r["work_id"] for v in res["views"].values()
                   for r in v["top"] + v["added_passing_with_min_shared"]
                   if r["kind"] != "study" and r["p"] <= mp}  # fmt: skip
        res["reading_changes_answer"] = any(src[i] in passing for i in spec)
    out(p).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: v for k, v in reading.items() if k != "by_source"}, indent=1))
    return 0


def story(workers: int = 4, procs: int = 4) -> int:
    """Story order for each added source in the paraphrase top 20, as ``semantic.skeleton top``
    does; the Book of Mormon's events read from the study's files, the new texts' written to the
    lab (simulated extraction by an AI model)."""
    from ocr_fix.normalize import norm_path
    from semantic import skeleton as sk

    cfg = load_config()
    ss, s = settings(cfg)["story"], cfg["skeleton"]
    thr = json.loads((sk.OUT / "check.json").read_text())["event_match"]
    top = _added_top(cfg)
    bom_events = sk._rows("bom")
    nb = len(bom_events)
    assert nb and all(bom_events[i]["blocks"] == nb for i in range(nb)), "study events missing"
    ev = {"bom": [bom_events[i]["events"] for i in range(nb)]}
    sk.EVENTS = out(WORK / "skeleton" / "events" / "x").parent  # new texts' events: lab only
    texts = {}
    for r in top:
        w = r["work_id"]
        row = (next(x for x in news_rows(cfg) if x["work_id"] == w) if w.startswith(NEWS)
               else next(x for x in older_rows(cfg) if x["work_id"] == w))  # fmt: skip
        texts[w] = Path(norm_path(row)).read_text(encoding="utf-8", errors="replace")
    got = sk.extract_all(texts, cfg, workers)
    if set(got) != set(texts):
        print("extraction incomplete; rerun to finish")
        return 1
    ev |= got
    vec, blk = sk._vectors(ev, cfg)
    res = sk._compare_many([("bom", w) for w in texts], vec, blk, thr, cfg, procs)
    rows = []
    for r in top:
        x = res[("bom", r["work_id"])]
        rows.append({"work_id": r["work_id"], "kind": r["kind"], "search_rank": r["rank"],
                     "events": x.get("events_b"), "matched": x.get("matched"),
                     "score": x.get("score"), "order_p": x.get("order_p"),
                     "bom_blocks": x.get("a_blocks"),
                     "source_blocks": x.get("b_blocks")})  # fmt: skip
    changed = [x for x in rows if (x["matched"] or 0) > ss["study_longest_run"]
               and (x["order_p"] or 1) <= ss["max_p"]]  # fmt: skip
    doc = {**stamp(), "note": "events extracted by an AI model (simulated)",
           "event_match": thr, "bom_events": len(vec["bom"]), "sources": rows,
           "max_order_p": s["max_order_p"], "changes_answer": bool(changed)}  # fmt: skip
    out(RES / "story.json").write_text(json.dumps(doc, indent=1) + "\n")
    print(json.dumps(rows, indent=1))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    with_workers = {"news": news, "scan": scan, "copied": copied, "sweep-tokens": sweep_tokens,
                    "sweep-score": sweep_score}  # fmt: skip
    plain = {"rare": rare, "control": control, "embed-news": embed_news,
             "semantic-scan": semantic_scan, "semantic-score": semantic_score,
             "sweep-units": sweep_units, "sweep-mask": sweep_mask, "sweep-embed": sweep_embed,
             "dating": dating, "paraphrase-jobs": paraphrase_jobs, "rare-jobs": rare_jobs,
             "paraphrase-second-jobs": lambda: second_jobs("paraphrase"),
             "rare-second-jobs": lambda: second_jobs("rare"),
             "paraphrase-read": lambda: read("paraphrase"), "rare-read": lambda: read("rare"),
             "story": story}  # fmt: skip
    for c in with_workers:
        sub.add_parser(c).add_argument("--workers", type=int, default=8)
    for c in plain:
        sub.add_parser(c)
    a = ap.parse_args(argv)
    if a.cmd in with_workers:
        return with_workers[a.cmd](a.workers)
    return plain[a.cmd]()


if __name__ == "__main__":
    sys.exit(main())
