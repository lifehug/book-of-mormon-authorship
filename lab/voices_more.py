"""BOM-121 What's left: who or where, novels told in letters, encoders, author models, relabelling.

The first run (``lab.voices``) found the book's five largest speakers further apart than one
playwright's characters, but random stretches of the book nearly as far apart. This module adds
the four items its write-up left open, each on the first run's instrument (2,000-word voices,
the 150 most frequent words of the neutral library background, Burrows's Delta) unless it says
otherwise:

* ``who-where``: cells of (speaker, book of the Book of Mormon) with 2,000 words; pairs of the
  same speaker in different parts against different speakers in the same part; the known answer
  (Isaiah in 2 Nephi, another hand, must sit further from Nephi in 2 Nephi than Nephi in 1 Nephi
  does); the same pair kinds on the BOM-105 set of writers in two kinds of writing; King James
  5-grams dropped as a variant. ``--labels second`` reads the second labelling.
* ``letters``: eight novels told in letters by one author each (Project Gutenberg, group
  ``letters``); each letter goes to its writer by the heading or the signature (per-novel rules in
  the config); a novel's writers against its own random stretches, and against leads of different
  authors (the known answer).
* ``embed``, ``encoders``: the study's two style encoders on the same sets (nothing retrained);
  a fixed pool of windows embedded once, distance 1 - cosine.
* ``alm-train``, ``alm``: one 125M author model per voice at the study's small dose, held-out
  chunks scored across; distance = mean of the two cross-model excess losses.
* ``relabel``, ``second``: a blind second labelling of the book's speakers by another model
  (simulated, labelled as such) with the study's own prompt and units, its agreement with the
  first (Cohen's kappa over units), and the spread and Hilton's (1990) Nephi-Alma design on both.

The card addendum, written first, is ``data/private/lab/owner/2026-12-04-voices-more/card.md``;
settings are ``lab.voices_more`` (and ``lab.voices``) in the config. Results hold ids and numbers.

Usage::

    python -m lab.voices_more who-where [--labels second]  # -> who_where[_second].json
    python -m lab.voices_more letters                       # -> letters.json
    python -m lab.voices_more embed [--encoder bom30|v2] [--device cpu]  # window vectors (not git)
    python -m lab.voices_more encoders                      # -> encoders.json
    python -m lab.voices_more alm-train [--limit N]         # Mac GPU; per-voice losses (not git)
    python -m lab.voices_more alm                           # -> author_models.json
    python -m lab.voices_more relabel [--model opus]        # resumable second labelling
    python -m lab.voices_more second                        # -> second_labelling.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import time
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np

from lab import twovoices, voices
from lab.paths import FAST, REGISTRY, out
from metadata import config

OUT = REGISTRY / "reruns" / "voice_diversity"
SECOND = OUT / "speakers_second.jsonl"  # labels only (chapter, segments), no text
FIRST = Path("data/benchmark/replication/larsen_speakers.jsonl")
LETTERS = FAST / "sources" / "letters"
VECS = FAST / "voices_more"  # window vectors and author-model losses (not git)
WORD = voices.WORD
ENCODERS = ("bom30", "v2")


def _seed(*parts) -> int:
    return int(hashlib.sha256(":".join(map(str, parts)).encode()).hexdigest()[:8], 16)


def _q(xs) -> dict:
    return voices.quantiles(xs) if len(xs) else {"n": 0}


# ------------------------------------------------------------------------------ labels


def records(path: Path) -> dict[str, dict]:
    """The last record per chapter of a labelling file."""
    last: dict[str, dict] = {}
    for ln in path.read_text().splitlines():
        r = json.loads(ln)
        last[r["chapter"]] = r
    return last


def unit_labels(path: Path) -> dict[str, list[str]]:
    """{chapter: one label per 15-word unit} for every chapter labelled ``DONE``."""
    from eval import speakers

    done = records(path)
    res = {}
    for c in speakers.chapters():
        r = done.get(speakers._key(c))
        if not r or r.get("state") != "DONE":
            continue
        n = len(speakers.units(c["text"]))
        segs = r["segments"]
        lab: list[str] = []
        for sg, nxt in zip(segs, [*segs[1:], {"from": n + 1}], strict=True):
            lab += [sg["speaker"]] * (nxt["from"] - sg["from"])
        res[speakers._key(c)] = lab[:n]
    return res


def by_cell(path: Path) -> tuple[dict[tuple[str, str], list[str]], dict[str, list[str]]]:
    """({(speaker, book): words}, {speaker: words}) in book order; "other: ..." left out."""
    from eval import speakers

    labs = unit_labels(path)
    cells: dict[tuple[str, str], list[str]] = defaultdict(list)
    whole: dict[str, list[str]] = defaultdict(list)
    for c in speakers.chapters():
        lab = labs.get(speakers._key(c))
        if lab is None:
            continue
        for u, sp in zip(speakers.units(c["text"]), lab, strict=False):
            if sp.startswith("other"):
                continue
            w = WORD.findall(" ".join(u).lower())
            cells[(sp, c["book"])].extend(w)
            whole[sp].extend(w)
    return dict(cells), dict(whole)


def book_words() -> list[str]:
    from eval import speakers

    res: list[str] = []
    for c in speakers.chapters():
        res.extend(WORD.findall(c["text"].lower()))
    return res


# ------------------------------------------------------------------------------ the instrument


def instrument(cfg: dict, grams=None) -> tuple[voices.Ctx, set]:
    """The first run's context: 2,000-word voices on the neutral background (King James 5-grams
    dropped from it when ``grams`` is given)."""
    t = cfg["lab"]["voices"]
    vocab, _ = twovoices.kjv_vocab_and_grams(t["kjv_ngram"])
    windows = voices.background_windows(cfg, vocab, grams)
    return voices.Ctx(windows, cfg, t["sample_words"]), vocab


def pair_kinds(keys: list[tuple[str, str]]) -> dict[str, list[tuple]]:
    """Unordered pairs of (who, where) keys by kind."""
    res: dict[str, list[tuple]] = {
        "same_who_other_where": [],
        "other_who_same_where": [],
        "other_both": [],
    }
    for a, b in combinations(sorted(keys), 2):
        if a[0] == b[0]:
            res["same_who_other_where"].append((a, b))
        elif a[1] == b[1]:
            res["other_who_same_where"].append((a, b))
        else:
            res["other_both"].append((a, b))
    return res


def pair_medians(arrs: dict, ctx: voices.Ctx, n: int, seed: int) -> dict[tuple, float]:
    rng = np.random.default_rng(seed)
    res = {}
    for a, b in combinations(sorted(arrs), 2):
        ds = [ctx.spread([ctx.z(arrs[a], rng), ctx.z(arrs[b], rng)])[0] for _ in range(n)]
        res[(a, b)] = float(np.median(ds))
    return res


def summarise_pairs(med: dict[tuple, float], keys: list) -> dict:
    kinds = pair_kinds(keys)
    res: dict = {}
    for k, prs in kinds.items():
        res[k] = _q([med[p] for p in prs])
    a = [med[p] for p in kinds["other_who_same_where"]]
    b = [med[p] for p in kinds["same_who_other_where"]]
    res["share_other_who_same_where_further_than_same_who_other_where"] = (
        voices.auc(a, b) if a and b else None
    )
    return res


def _k(c: tuple) -> str:
    return f"{c[0]} | {c[1]}"


def who_where(cfg: dict, labels: Path) -> dict:
    t, m = cfg["lab"]["voices"], cfg["lab"]["voices_more"]
    size, n = t["sample_words"], m["pair_draws"]
    ctx, vocab = instrument(cfg)
    cells, _ = by_cell(labels)
    keep = {c: w for c, w in cells.items() if len(w) >= size}
    arrs = {c: ctx.ids(w) for c, w in keep.items()}
    res: dict = {
        "cells": {_k(c): len(w) for c, w in sorted(keep.items(), key=lambda x: -len(x[1]))}
    }
    # the known answer first: Isaiah in 2 Nephi is another hand on every reading
    isa, n1, n2 = ("isaiah", "2 Nephi"), ("nephi", "1 Nephi"), ("nephi", "2 Nephi")
    if all(c in arrs for c in (isa, n1, n2)):
        rng = np.random.default_rng(m["seed"])
        wins = 0
        for _ in range(t["draws"]):
            za, zb, zc = (ctx.z(arrs[c], rng) for c in (isa, n2, n1))
            wins += ctx.spread([za, zb])[0] > ctx.spread([zc, zb])[0]
        share = wins / t["draws"]
        res["known_answer"] = {
            "share": round(share, 4),
            "bar": m["known_isaiah_bar"],
            "passed": share >= m["known_isaiah_bar"],
        }
    else:
        res["known_answer"] = {"passed": False, "not_attempted": "an Isaiah or Nephi cell is short"}
    med = pair_medians(arrs, ctx, n, m["seed"] + 1)
    res["pairs"] = {f"{_k(a)} ~ {_k(b)}": round(v, 4) for (a, b), v in med.items()}
    res["summary"] = summarise_pairs(med, list(arrs))
    no_isa = [c for c in arrs if c[0] != "isaiah"]
    res["summary_without_isaiah"] = summarise_pairs(
        {p: v for p, v in med.items() if p[0][0] != "isaiah" and p[1][0] != "isaiah"}, no_isa
    )
    # each speaker with two or more parts: his own cross-part pairs beside his same-part pairs
    per: dict = {}
    for sp in sorted({c[0] for c in arrs}):
        mine = [c for c in arrs if c[0] == sp]
        if len(mine) < 2:
            continue
        own = [v for (a, b), v in med.items() if a[0] == sp and b[0] == sp]
        same_part = [
            v for (a, b), v in med.items() if (a[0] == sp) != (b[0] == sp) and a[1] == b[1]
        ]
        per[sp] = {
            "parts": [c[1] for c in mine],
            "own_other_parts": _q(own),
            "others_same_part": _q(same_part),
        }
    res["per_speaker"] = per
    mh, mm = ("mormon", "Helaman"), ("mormon", "Mormon")
    named = {}
    for a, b in [
        (mh, mm),
        *[(mh, c) for c in arrs if c[1] == "Helaman" and c != mh],
        *[(mm, c) for c in arrs if c[1] == "Mormon" and c != mm],
    ]:
        key = tuple(sorted((a, b)))
        if key in med:
            named[f"{_k(a)} ~ {_k(b)}"] = round(med[key], 4)
    res["named"] = named
    # reference: writers in two kinds of writing (the BOM-105 set)
    rec, texts = twovoices.build_set(cfg, vocab)
    ref = {
        (w, v): ctx.ids(tv[v])
        for w, tv in texts.items()
        for v in twovoices.VOICES
        if len(tv[v]) >= size
    }
    rmed = pair_medians(ref, ctx, n, m["seed"] + 2)
    res["reference_two_voices"] = {
        "cells": {_k(c): int(len(a)) for c, a in ref.items()},
        "summary": summarise_pairs(rmed, list(ref)),
        "note": "who = writer, where = kind of writing (prophetic or ordinary)",
    }
    # variant: King James 5-grams dropped everywhere (Isaiah left out)
    _, grams = twovoices.kjv_vocab_and_grams(t["kjv_ngram"])
    kctx, _ = instrument(cfg, grams)
    kc = {
        c: twovoices.drop_kjv(w, grams, t["kjv_ngram"]) for c, w in keep.items() if c[0] != "isaiah"
    }
    karr = {c: kctx.ids(w) for c, w in kc.items() if len(w) >= size}
    kmed = pair_medians(karr, kctx, n, m["seed"] + 3)
    res["kjv_5grams_dropped"] = {"cells": len(karr), "summary": summarise_pairs(kmed, list(karr))}
    return res


# ------------------------------------------------------------------------------ letters


def gutenberg_body(text: str) -> str:
    a, b = text.find("*** START"), text.find("*** END")
    if a >= 0:
        text = text[text.find("\n", a) + 1 :]
        b = text.find("*** END")
    return text[:b] if b >= 0 else text


def parse_letters(text: str, spec: dict, same: str, stop: str) -> tuple[dict, dict]:
    """({writer: words}, counts): each letter from a ``start`` line to the next; the writer named
    in the heading (``head``: the part before " to " of the first line after the start, or that
    whole line) or in the signature (``sig``: the last three lines joined), by the first of the
    novel's ``writers`` patterns that matches; "the same" / continuation keeps the writer before.
    Unmatched letters are "unassigned", never guessed."""
    start, stop_re, same_re = re.compile(spec["start"]), re.compile(stop), re.compile(same, re.I)
    pats = [(k, re.compile(p, re.I)) for k, p in spec["writers"]]
    lines = text.split("\n")
    starts = [i for i, ln in enumerate(lines) if start.match(ln)]
    by: dict[str, list[str]] = defaultdict(list)
    prev = None
    counts: Counter = Counter()
    for a, b in zip(starts, [*starts[1:], len(lines)], strict=True):
        body = [ln.strip() for ln in lines[a + 1 : b] if ln.strip()]
        for j, ln in enumerate(body):
            if stop_re.match(ln):
                body = body[:j]
                break
        if not body:
            continue
        if spec["mode"] == "head":
            h = body[0]
            zone = re.split(r"\s+to\s+", h, maxsplit=1, flags=re.I)[0]
            text_lines = body[1:]
        else:
            zone = " ".join(body[-3:])
            text_lines = body
        who = next((k for k, p in pats if p.search(zone)), None)
        if who is None and spec["mode"] == "head" and same_re.search(zone):
            who = prev
        words = WORD.findall(" ".join(text_lines).lower())
        counts["letters"] += 1
        counts["words"] += len(words)
        if who is None:
            counts["unassigned_letters"] += 1
            counts["unassigned_words"] += len(words)
            prev = None
            continue
        by[who].extend(words)
        prev = who
    return dict(by), dict(counts)


def novels(cfg: dict) -> tuple[dict, dict]:
    m = cfg["lab"]["voices_more"]
    res, failed = {}, {}
    for name, spec in m["novels"].items():
        try:
            text = "\n".join(
                gutenberg_body((LETTERS / f).read_text(encoding="utf-8")) for f in spec["files"]
            )
        except OSError as e:
            failed[name] = str(e)
            continue
        by, counts = parse_letters(text, spec, m["same"], m["stop"])
        allw = [w for ws in by.values() for w in ws]
        res[name] = {
            "author": spec["author"],
            "year": spec["year"],
            "writers": by,
            "all": allw,
            "counts": counts,
        }
    return res, failed


def letters(cfg: dict) -> dict:
    t, m = cfg["lab"]["voices"], cfg["lab"]["voices_more"]
    size = t["sample_words"]
    ctx, _ = instrument(cfg)
    nov, failed = novels(cfg)
    res: dict = {"not_attempted": failed, "novels": {}}
    for name, nv in nov.items():
        c = nv["counts"]
        share = 1 - c.get("unassigned_words", 0) / max(c.get("words", 1), 1)
        res["novels"][name] = {
            "author": nv["author"],
            "year": nv["year"],
            "letters": c.get("letters", 0),
            "words": c.get("words", 0),
            "assigned_share": round(share, 4),
            "parse_passed": share >= m["letters_parse_bar"],
            "writers": {
                w: len(x) for w, x in sorted(nv["writers"].items(), key=lambda x: -len(x[1]))
            },
        }
    use = {n: nv for n, nv in nov.items() if res["novels"][n]["parse_passed"]}
    by, allw = voices.book_speakers()
    res["by_k"] = {}
    for k in m["letters_k"]:
        rng = np.random.default_rng(m["seed"] + k)
        tops = {}
        for n, nv in use.items():
            big = sorted(
                ((len(v), w) for w, v in nv["writers"].items() if len(v) >= size), reverse=True
            )
            if len(big) >= k:
                tops[n] = [w for _, w in big[:k]]
        leads = {}
        for n, nv in use.items():
            big = sorted(
                ((len(v), w) for w, v in nv["writers"].items() if len(v) >= size), reverse=True
            )
            if big:
                leads[n] = big[0][1]
        row: dict = {"novels_with_k_writers": sorted(tops), "novels_with_a_lead": sorted(leads)}
        per = {}
        within_all, floor_all = [], []
        for n, names in tops.items():
            arrs = [ctx.ids(use[n]["writers"][w]) for w in names]
            whole = ctx.ids(use[n]["all"])
            sp = [ctx.spread([ctx.z(a, rng) for a in arrs])[0] for _ in range(t["draws"])]
            fl = [ctx.spread([ctx.z(whole, rng) for _ in range(k)])[0] for _ in range(t["draws"])]
            within_all += sp
            floor_all += fl
            per[n] = {
                "writers": names,
                "spread": _q(sp),
                "random_stretches": _q(fl),
                "ratio": round(float(np.median(sp) / np.median(fl)), 3),
            }
        row["per_novel"] = per
        diff = []
        authors = sorted(leads)  # one author a novel
        if len(authors) >= k:
            for _ in range(t["draws"]):
                pick = rng.choice(len(authors), size=k, replace=False)
                diff.append(
                    ctx.spread(
                        [
                            ctx.z(ctx.ids(use[authors[j]]["writers"][leads[authors[j]]]), rng)
                            for j in pick
                        ]
                    )[0]
                )
        row["within_novel"] = _q(within_all)
        row["random_stretches"] = _q(floor_all)
        row["different_authors_leads"] = _q(diff)
        ka = voices.auc(diff, within_all) if diff and within_all else None
        row["known_answer"] = {
            "auc_different_authors_over_one_novel": ka,
            "bar": m["letters_known_bar"],
            "passed": ka is not None and ka >= m["letters_known_bar"],
        }
        bk = voices.score_book(by, allw, ctx, k, cfg, m["seed"] + 100 + k)
        if "not_attempted" not in bk:
            row["book"] = {
                "speakers": bk["speakers"],
                "spread": bk["delta"],
                "random_stretches": bk["floor_delta"],
                "ratio": round(bk["delta"]["median"] / bk["floor_delta"]["median"], 3),
            }
            if within_all:
                row["book"]["share_of_novel_sets_below_book"] = voices.share_below(
                    within_all, bk["delta"]["median"]
                )
            ratios = [v["ratio"] for v in per.values()]
            row["book"]["novels_with_higher_ratio"] = sum(r >= row["book"]["ratio"] for r in ratios)
        res["by_k"][str(k)] = row
    return res


# ------------------------------------------------------------------------------ shared voice sets


class _Size:
    def __init__(self, size: int):
        self.size = size


def voice_sets(cfg: dict) -> dict:
    """Every voice the encoder and author-model runs use, as {key: words}, and the structure the
    sets are drawn from: plays (``voices.pools`` at the first run's size), the book's top
    speakers and random stretches, the cells, and the novels' writers."""
    t, m = cfg["lab"]["voices"], cfg["lab"]["voices_more"]
    k, size = t["k_voices"], t["sample_words"]
    plays, _ = voices.load_plays(cfg)
    pl = voices.pools(plays, _Size(size), k, cfg)
    words: dict[str, list[str]] = {}
    tops, leads, genre = {}, {}, {}
    tops3 = {}
    for p, names in voices.pools(plays, _Size(size), 3, cfg)["tops"]:
        tops3[p["id"]] = [f"play|{p['id']}|{n}" for n in names]
        for n in names:
            words[f"play|{p['id']}|{n}"] = p["speech"][n]
        words[f"playall|{p['id']}"] = p["ordered"]
        genre[p["id"]] = p["genre"]
    for p, names in pl["tops"]:
        tops[p["id"]] = [f"play|{p['id']}|{n}" for n in names]
        for n in names:
            words[f"play|{p['id']}|{n}"] = p["speech"][n]
        words[f"playall|{p['id']}"] = p["ordered"]
        genre[p["id"]] = p["genre"]
    for pid, (p, n) in pl["lead"].items():
        leads[pid] = f"play|{pid}|{n}"
        words[leads[pid]] = p["speech"][n]
        genre[pid] = p["genre"]
    authors = {a: ids for a, ids in pl["authors"].items()}
    by, allw = voices.book_speakers()
    ranked = [s_ for _, s_ in sorted(((len(v), s_) for s_, v in by.items()), reverse=True)][:k]
    book = [f"book|{s_}" for s_ in ranked]
    for s_ in ranked:
        words[f"book|{s_}"] = by[s_]
    words["bookall"] = allw
    cells, _ = by_cell(FIRST)
    cell_keys = []
    for (sp, bk), w in cells.items():
        if len(w) >= size:
            cell_keys.append(f"cell|{sp}|{bk}")
            words[cell_keys[-1]] = w
    nov, _ = novels(cfg)
    letters_ = {}
    for n, nv in nov.items():
        big = sorted(
            ((len(v), w) for w, v in nv["writers"].items() if len(v) >= size), reverse=True
        )
        letters_[n] = [f"letter|{n}|{w}" for _, w in big[: max(m["letters_k"])]]
        for _, w in big[: max(m["letters_k"])]:
            words[f"letter|{n}|{w}"] = nv["writers"][w]
        words[f"letterall|{n}"] = nv["all"]
    return {
        "words": words,
        "tops": tops,
        "tops3": tops3,
        "leads": leads,
        "authors": authors,
        "genre": genre,
        "book": book,
        "cells": sorted(cell_keys),
        "letters": letters_,
    }


def windows_of(key: str, words: list[str], n: int, size: int) -> list[list[str]]:
    rng = np.random.default_rng(_seed("window", key))
    if len(words) <= size:
        return [words]
    return [words[s : s + size] for s in rng.integers(0, len(words) - size + 1, size=n)]


# ------------------------------------------------------------------------------ encoders


def embed(cfg: dict, name: str, device: str | None = None) -> None:
    """Vectors of a fixed pool of 2,000-word windows under one encoder (the whole window as one
    episode, ``sweep.index.episode_vectors``'s unit vector); written to ``VECS``."""
    import torch
    from tokenizers import Tokenizer

    from style_embed.train import load_encoder
    from sweep.index import episode_vectors
    from timelocked_lm.release import TOKENIZER

    t, m, se = cfg["lab"]["voices"], cfg["lab"]["voices_more"], cfg["style_embed"]
    path = Path(cfg["lab"]["two_voices_enc"]["encoders"][name])
    if not path.exists():
        raise OSError(f"encoder weights missing: {path}")
    dev = device or ("mps" if torch.backends.mps.is_available() else "cpu")
    vs = voice_sets(cfg)
    enc = load_encoder(path, cfg).to(dev).eval()
    tok = Tokenizer.from_file(str(TOKENIZER))
    n, per, size = se["passage_tokens"], se["episode_passages"], t["sample_words"]
    keys, vecs, t0 = [], [], time.time()
    for key, words in sorted(vs["words"].items()):
        many = key.startswith(("book", "playall", "letterall"))
        k = m["enc_book_windows"] if many else m["enc_windows"]
        for j, w in enumerate(windows_of(key, words, k, size)):
            ids = tok.encode(" ".join(w)).ids
            keys.append(f"{key}#{j}")
            vecs.append(episode_vectors(enc, ids, n, per, dev)[1])
    p = out(VECS / f"vectors_{name}.npz")
    np.savez(p, keys=np.array(keys), vecs=np.stack(vecs).astype(np.float32))
    print(f"{name}: {len(keys)} windows on {dev} in {time.time() - t0:.0f} s -> {p}", flush=True)


def load_vecs(name: str) -> dict[str, np.ndarray]:
    p = VECS / f"vectors_{name}.npz"
    if not p.exists():
        raise OSError(f"{p} missing: run embed --encoder {name}")
    z = np.load(p)
    res: dict[str, list] = defaultdict(list)
    for k, v in zip(z["keys"], z["vecs"], strict=True):
        res[str(k).rsplit("#", 1)[0]].append(v / np.linalg.norm(v))
    return {k: np.stack(v) for k, v in res.items()}


def cos_spread(vs: list[np.ndarray]) -> float:
    x = np.stack(vs)
    d = 1 - x @ x.T
    return float(d[np.triu_indices(len(x), 1)].mean())


def set_draws(vs: dict, pick, cfg: dict, genre: str | None, seed: int) -> dict:
    """The first run's comparison sets drawn from a pool: ``pick(key, rng)`` gives one window's
    representation of a voice and ``spread`` is applied by the caller's ``dist``."""
    t = cfg["lab"]["voices"]
    k, draws = t["k_voices"], t["draws"]
    rng = np.random.default_rng(seed)
    tops = [(p, ks) for p, ks in vs["tops"].items() if genre is None or vs["genre"][p] == genre]
    authors = {
        a: [i for i in ids if genre is None or vs["genre"][i] == genre]
        for a, ids in vs["authors"].items()
    }
    authors = {a: ids for a, ids in authors.items() if len(ids) >= max(t["min_author_plays"], k)}
    names = sorted(authors)
    res: dict[str, list] = {
        "within_play": [],
        "floor_play": [],
        "same_author": [],
        "different_authors": [],
    }
    for _ in range(draws if tops else 0):
        p, ks = tops[int(rng.integers(len(tops)))]
        res["within_play"].append([pick(x, rng) for x in ks])
        res["floor_play"].append(pick(f"playall|{p}", rng, k))
    for _ in range(draws if names else 0):
        ids = authors[names[int(rng.integers(len(names)))]]
        res["same_author"].append(
            [
                pick(vs["leads"][ids[int(j)]], rng)
                for j in rng.choice(len(ids), size=k, replace=False)
            ]
        )
    for _ in range(draws if len(names) >= k else 0):
        res["different_authors"].append(
            [
                pick(
                    vs["leads"][
                        authors[names[int(j)]][int(rng.integers(len(authors[names[int(j)]])))]
                    ],
                    rng,
                )
                for j in rng.choice(len(names), size=k, replace=False)
            ]
        )
    return res


def known(sp_all: dict, sp_com: dict, cfg: dict) -> dict:
    t = cfg["lab"]["voices"]
    row = {}
    for tag, sp, bar in (
        ("all_plays", sp_all, t["known_bar"]),
        ("comedies", sp_com, t["known_bar_genre"]),
    ):
        if sp["different_authors"] and sp["same_author"]:
            a = voices.auc(sp["different_authors"], sp["same_author"])
            row[tag] = {"auc": a, "bar": bar, "passed": a >= bar}
        else:
            row[tag] = {"auc": None, "passed": False, "not_attempted": "pool too small"}
    row["passed"] = all(v["passed"] for v in row.values() if isinstance(v, dict))
    return row


def place_book(book_sp: list[float], floor_sp: list[float], sp: dict, cfg: dict) -> dict:
    t = cfg["lab"]["voices"]
    x = float(np.median(book_sp))
    shares = {
        kind: voices.share_below(sp[kind], x)
        for kind in ("within_play", "same_author")
        if sp.get(kind)
    }
    if len(shares) == 2 and all(s > t["larger_share"] for s in shares.values()):
        v = "beyond"
    elif any(s <= t["typical_share"] for s in shares.values()):
        v = "within the range"
    else:
        v = "at the edge"
    return {
        "book": _q(book_sp),
        "book_random_stretches": _q(floor_sp),
        "ratio_to_random_stretches": round(x / float(np.median(floor_sp)), 3),
        "share_of_single_author_sets_below_book": shares,
        "verdict": v,
        "different_authors_median": float(np.median(sp["different_authors"]))
        if sp.get("different_authors")
        else None,
    }


def letters_and_cells(vs: dict, pick, dist, pair_d, cfg: dict, seed: int) -> dict:
    """The who-where pairs and the novels on any instrument: ``pair_d(a, b)`` is the median
    distance between two voices over their windows."""
    t, m = cfg["lab"]["voices"], cfg["lab"]["voices_more"]
    rng = np.random.default_rng(seed)
    res: dict = {}
    keys = [tuple(c.split("|")[1:]) for c in vs["cells"]]
    med = {}
    for a, b in combinations(sorted(keys), 2):
        v = pair_d("cell|" + "|".join(a), "cell|" + "|".join(b))
        if v is not None:
            med[(a, b)] = v
    res["who_where"] = summarise_pairs(med, [k_ for k_ in keys if any(k_ in p for p in med)])
    isa, n1, n2 = ("isaiah", "2 Nephi"), ("nephi", "1 Nephi"), ("nephi", "2 Nephi")
    ks = {c: "cell|" + "|".join(c) for c in (isa, n1, n2)}
    if all(v in vs["words"] for v in ks.values()):
        wins = 0
        for _ in range(t["draws"]):
            a, b, c = pick(ks[isa], rng), pick(ks[n2], rng), pick(ks[n1], rng)
            wins += dist([a, b]) > dist([c, b])
        sh = wins / t["draws"]
        res["who_where"]["known_answer_isaiah"] = {
            "share": round(sh, 4),
            "passed": sh >= m["known_isaiah_bar"],
        }
    mh, mm, sam = ("mormon", "Helaman"), ("mormon", "Mormon"), ("samuel the lamanite", "Helaman")
    res["who_where"]["named"] = {
        "mormon | Helaman ~ mormon | Mormon": med.get(tuple(sorted((mh, mm)))),
        "mormon | Helaman ~ samuel the lamanite | Helaman": med.get(tuple(sorted((mh, sam)))),
    }
    for kk in m["letters_k"]:
        within, floor_, diff, per = [], [], [], {}
        for n, ks_ in vs["letters"].items():
            if len(ks_) < kk:
                continue
            sp = [dist([pick(x, rng) for x in ks_[:kk]]) for _ in range(t["draws"])]
            fl = [dist(pick(f"letterall|{n}", rng, kk)) for _ in range(t["draws"])]
            within += sp
            floor_ += fl
            per[n] = round(float(np.median(sp) / np.median(fl)), 3)
        leads = [ks_[0] for ks_ in vs["letters"].values() if ks_]
        for _ in range(t["draws"] if len(leads) >= kk else 0):
            diff.append(
                dist(
                    [
                        pick(leads[int(j)], rng)
                        for j in rng.choice(len(leads), size=kk, replace=False)
                    ]
                )
            )
        bk = [dist([pick(x, rng) for x in vs["book"][:kk]]) for _ in range(t["draws"])]
        bf = [dist(pick("bookall", rng, kk)) for _ in range(t["draws"])]
        ka = voices.auc(diff, within) if diff and within else None
        res[f"letters_k{kk}"] = {
            "within_novel": _q(within),
            "random_stretches": _q(floor_),
            "different_authors_leads": _q(diff),
            "ratio_per_novel": per,
            "known_answer": {"auc": ka, "passed": ka is not None and ka >= m["letters_known_bar"]},
            "book": _q(bk),
            "book_random_stretches": _q(bf),
            "book_ratio": round(float(np.median(bk) / np.median(bf)), 3),
        }
    return res


def encoders(cfg: dict) -> dict:
    vs = voice_sets(cfg)
    t = cfg["lab"]["voices"]
    res: dict = {
        "note": "the study's two style encoders, nothing retrained; a 2,000-word window "
        "is one episode; distance 1 - cosine; sets drawn from a fixed pool of windows",
        "encoders": {},
    }
    for e in ENCODERS:
        try:
            z = load_vecs(e)
        except OSError as ex:
            res["encoders"][e] = {"not_attempted": str(ex)}
            continue

        def pick(key, rng, n=None, z=z):
            a = z[key]
            if n is None:
                return a[int(rng.integers(len(a)))]
            return list(a[rng.choice(len(a), size=n, replace=len(a) < n)])

        def pair_d(a, b, z=z):
            if a not in z or b not in z:
                return None
            return float(np.median(1 - z[a] @ z[b].T))

        seed = cfg["lab"]["voices_more"]["seed"] + 500
        sp_all = {
            k_: [cos_spread(x) for x in v] for k_, v in set_draws(vs, pick, cfg, None, seed).items()
        }
        sp_com = {
            k_: [cos_spread(x) for x in v]
            for k_, v in set_draws(vs, pick, cfg, "comedy", seed + 1).items()
        }
        row: dict = {
            "windows": int(sum(len(v) for v in z.values())),
            "spreads": {k_: _q(v) for k_, v in sp_all.items()},
            "known_answer": known(sp_all, sp_com, cfg),
        }
        rng = np.random.default_rng(seed + 2)
        book = [cos_spread([pick(x, rng) for x in vs["book"]]) for _ in range(t["draws"])]
        floor_ = [cos_spread(pick("bookall", rng, t["k_voices"])) for _ in range(t["draws"])]
        if row["known_answer"]["passed"]:
            row["book"] = place_book(book, floor_, sp_all, cfg)
        else:
            row["book"] = {
                "not_scored": "the known-answer check missed its bar",
                "described_only": {"book": _q(book), "random_stretches": _q(floor_)},
            }
        row.update(letters_and_cells(vs, pick, cos_spread, pair_d, cfg, seed + 3))
        res["encoders"][e] = row
    return res


# ------------------------------------------------------------------------------ author models


def alm_voices(cfg: dict) -> dict:
    """{voice key: (train ids, held-out ids)} for every voice long enough for the small dose and
    one held-out chunk, plus the floors (random stretches) and families (which held-out chunks
    each model scores)."""
    from tokenizers import Tokenizer

    from eval.library_pool import small_tokens
    from timelocked_lm.release import TOKENIZER

    m = cfg["lab"]["voices_more"]
    vs = voice_sets(cfg)
    tok = Tokenizer.from_file(str(TOKENIZER))
    dose, held = small_tokens(), m["alm_heldout_tokens"]
    need = dose + held

    def ids_of(words: list[str]) -> list[int] | None:
        ids = tok.encode(" ".join(words[: need * 2])).ids
        return ids[:need] if len(ids) >= need else None

    units: dict[str, list[int]] = {}

    def add(key: str, words: list[str]) -> bool:
        if key in units:
            return True
        ids = ids_of(words)
        if ids is None:
            return False
        units[key] = ids
        return True

    fams: dict[str, list[str]] = {}
    nf = m["alm_floor_voices"]

    def stretches(key: str, words: list[str]) -> list[str]:
        L = len(words)
        span = len(words) // nf
        ks = []
        for j in range(nf):
            k_ = f"{key}~{j}"
            if add(k_, words[j * span : (j + 1) * span]):
                ks.append(k_)
        return ks if len(ks) == nf and L > 0 else []

    within: dict[int, dict] = {5: {}, 3: {}}
    for kk, tops in ((5, vs["tops"]), (3, vs["tops3"])):
        for p, ks in tops.items():
            if all(add(k_, vs["words"][k_]) for k_ in ks):
                fl = stretches(f"playall|{p}", vs["words"][f"playall|{p}"])
                if fl:
                    within[kk][p] = ks
                    fams[f"play|{p}"] = sorted(set(fams.get(f"play|{p}", []) + ks + fl))
    leads = {p: k_ for p, k_ in vs["leads"].items() if add(k_, vs["words"][k_])}
    fams["leads"] = sorted(set(leads.values()))
    book = [k_ for k_ in vs["book"] if add(k_, vs["words"][k_])]
    bfl = stretches("bookall", vs["words"]["bookall"])
    cells = [k_ for k_ in vs["cells"] if add(k_, vs["words"][k_])]
    fams["book"] = book + bfl + cells
    letters_ = {}
    for n, ks in vs["letters"].items():
        ok = [k_ for k_ in ks if add(k_, vs["words"][k_])]
        if ok:
            letters_[n] = ok
            fams[f"novel|{n}"] = ok
    fams["letter_leads"] = [ks[0] for ks in letters_.values()]
    used = sorted({k_ for f in fams.values() for k_ in f})
    return {
        "units": {k_: units[k_] for k_ in used},
        "dose": dose,
        "held": held,
        "fams": fams,
        "within": within,
        "leads": leads,
        "authors": vs["authors"],
        "genre": vs["genre"],
        "book": book,
        "book_floor": bfl,
        "cells": cells,
        "letters": letters_,
    }


def alm_train(cfg: dict, limit: int | None) -> int:
    """One fine-tune of the 125M base per voice (the study's recipe and small dose); each model
    scores the held-out chunks of every family its voice is in. Losses only are kept (the
    weights would need hundreds of gigabytes; each is rebuilt from its seed). Resumes per voice."""
    import torch

    from alm.benchmark import _base, _device, finetune, window_losses
    from lab.twovoices_alm import MICRO, SCORE_ROWS, free

    a = cfg["alm"]
    lr = cfg["timelocked_lm"]["finetune_lr"]
    av = alm_voices(cfg)
    work = VECS / "alm"
    dev = _device()
    model = _base(cfg["lab"]["two_voices_alm"]["size"], cfg).to(dev).eval()
    state = {k: v.clone() for k, v in model.state_dict().items()}
    fam_of: dict[str, set] = defaultdict(set)
    for f, ks in av["fams"].items():
        for k_ in ks:
            fam_of[k_].add(f)
    keys = sorted(av["units"])
    print(f"{len(keys)} voices, dose {av['dose']} tokens, held-out {av['held']}", flush=True)
    done, t0 = 0, time.time()
    for k_ in keys:
        name = hashlib.sha256(k_.encode()).hexdigest()[:16]
        if (work / f"{name}.json").exists():
            continue
        if limit is not None and done >= limit:
            print(f"stopped after {done} models (--limit)", flush=True)
            return 0
        t1 = time.time()
        targets = sorted({x for f in fam_of[k_] for x in av["fams"][f]})
        tests = [av["units"][x][av["dose"] :] for x in targets]
        model.load_state_dict(state)
        seed = config.derive_seed(f"{a['train_seed']}:bom121-voices-more:{k_}", cfg)
        torch.manual_seed(seed)
        ids = np.array(av["units"][k_][: av["dose"]], dtype=np.int32)
        info = finetune(model, ids, cfg, seed, MICRO, dev, lr)
        free(dev)
        model.eval()
        got = window_losses(model, tests, a["score_window"], dev, rows=SCORE_ROWS)
        rec = {
            "voice": k_,
            "targets": targets,
            "loss": [float(np.mean(w)) for w in got],
            "seed": seed,
            "train_tokens": len(ids),
            **info,
            "sec": round(time.time() - t1, 1),
        }
        out(work / f"{name}.json").write_text(json.dumps(rec))  # the done mark
        done += 1
        if done % 10 == 0:
            print(f"  {done} models, {(time.time() - t0) / 60:.1f} min", flush=True)
    print(f"trained {done} models in {(time.time() - t0) / 60:.1f} min", flush=True)
    return 0


def alm(cfg: dict) -> dict:
    t = cfg["lab"]["voices"]
    av = alm_voices(cfg)
    L: dict[tuple[str, str], float] = {}
    missing = 0
    for k_ in av["units"]:
        name = hashlib.sha256(k_.encode()).hexdigest()[:16]
        p = VECS / "alm" / f"{name}.json"
        if not p.exists():
            missing += 1
            continue
        r = json.loads(p.read_text())
        for x, v in zip(r["targets"], r["loss"], strict=True):
            L[(k_, x)] = v

    def d(i: str, j: str) -> float | None:
        need = [(i, j), (j, j), (j, i), (i, i)]
        if not all(x in L for x in need):
            return None
        return 0.5 * ((L[(i, j)] - L[(j, j)]) + (L[(j, i)] - L[(i, i)]))

    def spread(ks: list[str]) -> float | None:
        ds = [d(a, b) for a, b in combinations(ks, 2)]
        return None if any(x is None for x in ds) else float(np.mean(ds))

    res: dict = {
        "voices": len(av["units"]),
        "voices_not_trained_yet": missing,
        "dose_tokens": av["dose"],
        "heldout_tokens": av["held"],
        "within_plays": {str(kk): len(v) for kk, v in av["within"].items()},
        "leads": len(av["leads"]),
    }
    if missing:
        res["note"] = "incomplete: run alm-train until every voice is trained"
    rng = np.random.default_rng(cfg["lab"]["voices_more"]["seed"] + 700)
    nf = cfg["lab"]["voices_more"]["alm_floor_voices"]

    def sets(genre, k):
        ok = {
            p: ks for p, ks in av["within"][k].items() if genre is None or av["genre"][p] == genre
        }
        floors = [[f"playall|{p}~{j}" for j in range(nf)][:k] for p in ok]
        authors = {
            a: [i for i in ids if i in av["leads"] and (genre is None or av["genre"][i] == genre)]
            for a, ids in av["authors"].items()
        }
        authors = {
            a: ids for a, ids in authors.items() if len(ids) >= max(t["min_author_plays"], k)
        }
        names = sorted(authors)
        same, diff = [], []
        for _ in range(t["draws"] if names else 0):
            ids = authors[names[int(rng.integers(len(names)))]]
            pick = rng.choice(len(ids), size=k, replace=False)
            same.append(spread([av["leads"][ids[int(j)]] for j in pick]))
        for _ in range(t["draws"] if len(names) >= k else 0):
            pick = rng.choice(len(names), size=k, replace=False)
            ks = []
            for j in pick:
                ids = authors[names[int(j)]]
                ks.append(av["leads"][ids[int(rng.integers(len(ids)))]])
            diff.append(spread(ks))
        sp = {
            "within_play": [spread(x) for x in ok.values()],
            "floor_play": [spread(x) for x in floors],
            "same_author": same,
            "different_authors": diff,
        }
        return {kk: [x for x in v if x is not None] for kk, v in sp.items()}

    res["by_k"] = {}
    for k in (t["k_voices"], 3):
        sp_all, sp_com = sets(None, k), sets("comedy", k)
        row: dict = {
            "spreads": {kk: _q(v) for kk, v in sp_all.items()},
            "known_answer": known(sp_all, sp_com, cfg),
        }
        b, bf = spread(av["book"][:k]), spread(av["book_floor"][:k])
        if b is not None and bf is not None:
            if row["known_answer"]["passed"] and sp_all["within_play"]:
                row["book"] = place_book([b], [bf], sp_all, cfg)
            else:
                row["book"] = {
                    "not_scored": "the known-answer check missed its bar, or no within-play set",
                    "described_only": {"book": round(b, 4), "random_stretches": round(bf, 4)},
                }
        res["by_k"][str(k)] = row
    keys = [tuple(c.split("|")[1:]) for c in av["cells"]]
    med = {}
    for x, y in combinations(sorted(keys), 2):
        v = d("cell|" + "|".join(x), "cell|" + "|".join(y))
        if v is not None:
            med[(x, y)] = v
    res["who_where"] = summarise_pairs(med, keys) if med else {}
    isa, n1, n2 = "cell|isaiah|2 Nephi", "cell|nephi|1 Nephi", "cell|nephi|2 Nephi"
    a1, a2 = d(isa, n2), d(n1, n2)
    res["who_where"]["known_answer_isaiah"] = (
        {"isaiah_to_nephi_2": round(a1, 4), "nephi_1_to_nephi_2": round(a2, 4), "passed": a1 > a2}
        if a1 is not None and a2 is not None
        else {"not_attempted": "a cell is short"}
    )
    mh, mm, sam = "cell|mormon|Helaman", "cell|mormon|Mormon", "cell|samuel the lamanite|Helaman"
    res["who_where"]["named"] = {
        "mormon | Helaman ~ mormon | Mormon": d(mh, mm),
        "mormon | Helaman ~ samuel the lamanite | Helaman": d(mh, sam),
    }
    for kk in cfg["lab"]["voices_more"]["letters_k"]:
        per = {n: spread(ks[:kk]) for n, ks in av["letters"].items() if len(ks) >= kk}
        leads = av["fams"]["letter_leads"]
        diff = [
            spread([leads[int(j)] for j in rng.choice(len(leads), size=kk, replace=False)])
            for _ in range(t["draws"] if len(leads) >= kk else 0)
        ]
        within = [v for v in per.values() if v is not None]
        diff = [v for v in diff if v is not None]
        ka = voices.auc(diff, within) if diff and within else None
        res[f"letters_k{kk}"] = {
            "per_novel": per,
            "different_authors_leads": _q(diff),
            "known_answer": {
                "auc": ka,
                "passed": ka is not None and ka >= cfg["lab"]["voices_more"]["letters_known_bar"],
            },
            "book": spread(av["book"][:kk]),
        }
    return res


# ------------------------------------------------------------------------------ second labelling


def kappa(a: list[str], b: list[str]) -> float:
    """Cohen's kappa of two label sequences."""
    n = len(a)
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb.get(k, 0) for k in ca) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def texts_of(words: list[str], size: int, n: int) -> list[list[str]]:
    """``n`` consecutive ``size``-word texts, evenly spaced through ``words``."""
    k = len(words) // size
    if k < n:
        return []
    picks = [round(j * (k - 1) / (n - 1)) for j in range(n)] if n > 1 else [0]
    return [words[p * size : (p + 1) * size] for p in picks]


def hilton(cells: dict, whole: dict, cfg: dict, ctx_h: voices.Ctx) -> dict:
    """Hilton (1990): three 5,000-word texts of Nephi and of Alma; Delta within each speaker and
    between them. Control: the same design on Mormon in the book of Alma against Mormon in the
    other books (one narrator, two parts)."""
    m = cfg["lab"]["voices_more"]
    size, n = m["hilton_words"], m["hilton_texts"]
    rng = np.random.default_rng(0)

    def z(w):
        return ctx_h.z(ctx_h.ids(w), rng)

    def design(a: list[str], b: list[str]) -> dict:
        ta, tb = texts_of(a, size, n), texts_of(b, size, n)
        if not ta or not tb:
            return {"not_attempted": f"fewer than {n} texts of {size} words"}
        za, zb = [z(x) for x in ta], [z(x) for x in tb]
        within = [ctx_h.spread([x, y])[0] for zs in (za, zb) for x, y in combinations(zs, 2)]
        between = [ctx_h.spread([x, y])[0] for x in za for y in zb]
        return {
            "within": [round(x, 4) for x in within],
            "between": [round(x, 4) for x in between],
            "share_between_above_within": voices.auc(between, within),
        }

    mor_alma = cells.get(("mormon", "Alma"), [])
    mor_rest = [w for (sp, bk), ws in cells.items() if sp == "mormon" and bk != "Alma" for w in ws]
    return {
        "nephi_vs_alma": design(whole.get("nephi", []), whole.get("alma", [])),
        "control_mormon_in_alma_vs_mormon_elsewhere": design(mor_alma, mor_rest),
        "words": {"nephi": len(whole.get("nephi", [])), "alma": len(whole.get("alma", []))},
    }


def second(cfg: dict) -> dict:
    t = cfg["lab"]["voices"]
    k, size, seed = t["k_voices"], t["sample_words"], t["seed"]
    l1, l2 = unit_labels(FIRST), unit_labels(SECOND)
    both = [c for c in l1 if c in l2 and len(l1[c]) == len(l2[c])]
    a = [x for c in both for x in l1[c]]
    b = [x for c in both for x in l2[c]]
    res: dict = {
        "chapters_first": len(l1),
        "chapters_second": len(l2),
        "chapters_both": len(both),
        "units": len(a),
        "agreement": round(sum(x == y for x, y in zip(a, b, strict=True)) / max(len(a), 1), 4),
        "kappa": round(kappa(a, b), 4) if a else None,
        "second_model": "opus (simulated labelling by an AI model); the first was sonnet",
    }
    from eval.speakers import LARSEN_COUNTS

    vocab, _ = twovoices.kjv_vocab_and_grams(t["kjv_ngram"])
    plays, _ = voices.load_plays(cfg)
    windows = voices.background_windows(cfg, vocab, None)
    main_ = voices.setting(plays, windows, None, None, vocab, cfg, k, size, seed, True)
    ctx = main_["_ctx"]
    allw = book_words()
    ctx_h = voices.Ctx(windows, cfg, cfg["lab"]["voices_more"]["hilton_words"])
    for tag, path in (("first", FIRST), ("second", SECOND)):
        cells, whole = by_cell(path)
        counts = {s_: len(w) for s_, w in sorted(whole.items(), key=lambda x: -len(x[1]))}
        total = sum(counts.values())
        row: dict = {
            "top_speakers": dict(list(counts.items())[:12]),
            "share_of_larsen": {
                s_: round(counts.get(s_, 0) / total * 267957 / v, 3)
                for s_, v in list(LARSEN_COUNTS.items())[:10]
            },
        }
        book = voices.score_book(whole, allw, ctx, k, cfg, seed + 10)
        if "not_attempted" not in book:
            row["spread"] = {kk: v for kk, v in book.items() if not kk.startswith("_")}
            row["verdict"] = voices.verdict(
                book, main_["_refs"], main_["known_answer"]["passed"], cfg
            )
        row["hilton_1990_design"] = hilton(cells, whole, cfg, ctx_h)
        res[tag] = row
    res["known_answer_plays"] = main_["known_answer"]
    res["hilton_note"] = (
        "Hilton chose didactic texts from the FARMS critical text's line headers "
        "(1984-87), which his paper does not print and which are not held; here "
        "the three texts are evenly spaced through each speaker's words"
    )
    return res


def relabel(model: str) -> int:
    """The study's labelling (``eval.speakers.label``: its prompt, units and parser, unchanged)
    written to the lab's own file; resumes, and re-asks anything not ``DONE``."""
    from eval import speakers

    speakers.OUT = out(SECOND)
    return speakers.label(model)


def _commit() -> str:
    return subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()


def _write(name: str, res: dict, cfg: dict, extra: dict | None = None) -> Path:
    res = {
        **res,
        **(extra or {}),
        "config_sha256": config.sha256_of_config(),
        "commit": _commit(),
        "card": "data/private/lab/owner/2026-12-04-voices-more/card.md",
        "labelling_note": "speaker labels are a model's labelling (simulated)",
    }
    p = out(OUT / name)
    p.write_text(json.dumps(res, indent=1) + "\n")
    return p


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument(
        "cmd",
        choices=[
            "who-where",
            "letters",
            "embed",
            "encoders",
            "alm-train",
            "alm",
            "relabel",
            "second",
        ],
    )
    ap.add_argument("--labels", choices=["first", "second"], default="first")
    ap.add_argument("--model", default="opus")
    ap.add_argument("--encoder", choices=ENCODERS)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--device", choices=["mps", "cpu"], help="embed: where (default: the GPU)")
    a = ap.parse_args(argv)
    if a.cmd == "relabel":
        return relabel(a.model)
    cfg = config.load()
    if a.cmd == "who-where":
        path = FIRST if a.labels == "first" else SECOND
        res = who_where(cfg, path)
        name = "who_where.json" if a.labels == "first" else "who_where_second.json"
        p = _write(name, res, cfg, {"labels": str(path)})
        print(p, json.dumps(res["known_answer"]), json.dumps(res["summary"], indent=1))
    elif a.cmd == "letters":
        res = letters(cfg)
        p = _write("letters.json", res, cfg)
        print(p)
    elif a.cmd == "embed":
        for e in [a.encoder] if a.encoder else ENCODERS:
            embed(cfg, e, a.device)
    elif a.cmd == "encoders":
        res = encoders(cfg)
        print(_write("encoders.json", res, cfg))
    elif a.cmd == "alm-train":
        return alm_train(cfg, a.limit)
    elif a.cmd == "alm":
        res = alm(cfg)
        print(_write("author_models.json", res, cfg))
    elif a.cmd == "second":
        res = second(cfg)
        print(_write("second_labelling.json", res, cfg))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
