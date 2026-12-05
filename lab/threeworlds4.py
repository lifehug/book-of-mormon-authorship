"""BOM-109, fourth design: where three worlds disagree, with fuller sources and sharper rules.

The third design (``lab.threeworlds3``) passed its reader check but missed its known-text check
(2026-11-28: 4 of 8 known texts; Diaz, Spalding, *Behemoth* and the Cakchiquel annals failed).
The diagnosis of the 21 feature-level misses in those texts gave six changes, all kept here as
switches so each can be reported alone:

- D1 absence: absent only from an explicit lack (S,L), or from silence in a long text that is not
  fiction (``absence``: ``explicit`` / ``silence_nonfiction``; both reported, the second decides);
- D2 native kinds and brought things: a second question to every mention the first reading gave
  the people with "have" (S,H) for twelve Old World features: does the passage itself mark the
  thing as a native kind unlike the Old World one (recoded W, another sense), or say they have it
  only since outsiders came (recoded B)? With its own check: made-up passages and two readers;
- D3 sources: Prescott Book I, Bancroft vol. 2, Joyce, Clavigero vol. 2's Dissertations (one text
  with vol. 1), the Codex Mendoza in Purchas and Phillips's *History of the Mexicans as Told by
  Their Paintings*, each cut by pinned markers; Landa left out (no clean cut);
- D4 the newspaper row dropped;
- D5 a feature kept when two of the three ancient worlds are settled and disagree;
- D6 period vocabulary (``lab.threeworlds4_features``), its mentions filling the places a
  feature's sample has left, so every third-design answer is reused.

The first-reading prompt is the third design's, unchanged; the known texts, controls, known-answer
bars and the Diaz rule are the third design's. All model reading is **simulated judging by an AI
model** (``lab.judge``). Card: ``data/private/lab/owner/2026-11-28-three-worlds-fourth/card.md``;
settings ``lab.three_worlds4`` over ``lab.three_worlds3`` and ``lab.three_worlds2``. Results hold
names, ids and numbers; jobs quote passages and are private.

Usage::

    python -m lab.threeworlds4 structural   # D1, D4, D5 on the third design's answers (5 min)
    python -m lab.threeworlds4 texts        # every text and cut; words, hits, added words (15 min)
    python -m lab.threeworlds4 jobs [--dry] # judge jobs, D2 check first (private); sizes (15 min)
    python -m lab.threeworlds4 d2-check     # score the D2 check; exit 1 if missed, 2 if open
    python -m lab.threeworlds4 check        # the checks and the known texts; never the book
    python -m lab.threeworlds4 run          # the checks, then (only if passed) the book
    python -m lab.threeworlds4 held-out     # each reference text held out and scored as known
"""

from __future__ import annotations

import argparse
import contextlib
import copy
import hashlib
import json
import random
import re
import types
from collections import Counter, defaultdict
from pathlib import Path

from lab import inventory as inv
from lab import threeworlds2 as tw
from lab import threeworlds3 as t3
from lab import threeworlds3_features as feat3
from lab import threeworlds4_features as feat4
from lab.paths import FAST, NOTES, REGISTRY, out
from metadata import config

OUT = REGISTRY / "setting" / "three_worlds4"
CARD = NOTES / "owner" / "2026-11-28-three-worlds-fourth"
CACHE = FAST / "three_worlds4"
NE, MS, AM, CT = feat3.WORLDS
SIMULATED = "SIMULATED JUDGING BY AN AI MODEL (lab.judge; BOM-109 fourth design)"
DIAZ = "bernal_diaz_keatinge_1800"
FILES = ("d2_check", "d2_check_opus", "new_texts", "new_vocab", "d2", "d2_new",
         "new_vocab_book", "d2_book")  # fmt: skip


# ------------------------------------------------------------------------------ settings


def settings4(cfg: dict) -> dict:
    return cfg["lab"]["three_worlds4"]


def cfg4(cfg: dict) -> dict:
    """The config the second design's functions read: the third design's overlay, this design's
    texts added and its pooled rows (newspapers dropped)."""
    c = t3.cfg3(cfg)
    s4 = settings4(cfg)
    merged = c["lab"]["three_worlds2"]
    merged["texts"] = {**merged["texts"], **s4["texts_add"]}
    merged["rows_pooled"] = copy.deepcopy(s4["rows_pooled"])
    return c


def variant_cfg(cfg: dict, drop_news: bool) -> dict:
    """The third design's config, with this design's pooled rows when the newspapers are
    dropped (the structural step reads the third design's texts only)."""
    c = t3.cfg3(cfg)
    if drop_news:
        c["lab"]["three_worlds2"]["rows_pooled"] = copy.deepcopy(settings4(cfg)["rows_pooled"])
    return c


# ------------------------------------------------------------------------------ markers


@contextlib.contextmanager
def _markers(table: dict):
    """The second design's marker search reads ``table`` while inside."""
    saved = (tw.feat, tw.MARKERS, {k: list(v) for k, v in tw._BY_FIRST.items()})
    tw.feat = types.SimpleNamespace(FEATURES=table)  # type: ignore[assignment]
    tw.MARKERS = tw.compile_markers()
    tw._BY_FIRST.clear()
    for fid, rows in tw.MARKERS.items():
        for w, c in rows:
            tw._BY_FIRST[w[0]].append((fid, w, c))
    try:
        yield
    finally:
        tw.feat, tw.MARKERS = saved[0], saved[1]
        tw._BY_FIRST.clear()
        tw._BY_FIRST.update(saved[2])


def added_sha(cfg: dict) -> str:
    body = json.dumps([feat4.ADDED_MARKERS, feat4.CONTEXT_WORDS, settings4(cfg)["marker_context"]],
                      sort_keys=True)  # fmt: skip
    return hashlib.sha256(body.encode()).hexdigest()


def _joined(segs: list[tuple[str | None, str]]) -> tuple[str, list[int], list[str | None]]:
    """The text as ``tw.mentions_of`` joins it (cleaned segments, one newline between)."""
    parts, starts, refs, pos = [], [], [], 0
    for ref, t in segs:
        c = tw.clean(t)
        starts.append(pos)
        refs.append(ref)
        parts.append(c)
        pos += len(c) + 1
    return "\n".join(parts), starts, refs


def added_hits(text: str, cfg: dict) -> tuple[list[tuple[int, int]], list[tuple[str, int, int]]]:
    """(token spans, added-word hits) on a joined text: a hit inside a third-design hit of the
    same feature is not new; a context word counts only with a Mexican word near it."""
    with t3.features3():
        spans, old = tw.find_markers(text)
    with _markers(feat4.added_table()):
        _sp, new = tw.find_markers(text)
    covered = {(f, i) for f, a, b in old for i in range(a, b)}
    ctx = settings4(cfg)["marker_context"]
    near = re.compile(ctx["near"], re.I)
    k = ctx["within"]
    res, seen = [], set()
    for f, a, b in sorted(new, key=lambda h: (h[1], -h[2])):
        if any((f, i) in covered for i in range(a, b)) or (f, a) in seen:
            continue
        word = inv.repair(text[spans[a][0] : spans[a][1]]).lower()
        if word in feat4.CONTEXT_WORDS.get(f, ()):
            lo = spans[max(0, a - k)][0]
            hi = spans[min(len(spans) - 1, b - 1 + k)][1]
            window = text[lo : spans[a][0]] + " " + text[spans[b - 1][1] : hi]
            if not near.search(window):
                continue
        seen.add((f, a))
        res.append((f, a, b))
    return spans, res


def vocab_mentions(name: str, segs: list[tuple[str | None, str]], old: dict, cfg: dict) -> dict:
    """The added words' mentions of one text: per feature, all new hits counted, and as many drawn
    by seed as fill the feature's sample up to ``sample_per_feature`` beside the third design's
    draw (which is kept as it was). Ids ``name|feature|v<n>``. Cached on local disk."""
    c = cfg4(cfg)
    s = tw.settings(c)
    h = hashlib.sha256()
    for ref, t in segs:
        h.update(f"{ref}\x00{t}\x01".encode())
    key = hashlib.sha256((added_sha(cfg) + h.hexdigest() + str(len(inv.VOCAB))
                          + str([s["sample_per_feature"], s["context_words"], s["seed"]])
                          ).encode()).hexdigest()[:20]  # fmt: skip
    path = CACHE / "vocab" / f"{re.sub('[^A-Za-z0-9_.-]', '_', name)[:90]}-{key}.json"
    if path.exists():
        return json.loads(path.read_text())
    text, starts, refs = _joined(segs)
    spans, hits = added_hits(text, cfg)
    by: dict[str, list[tuple[int, int]]] = defaultdict(list)
    words: dict[str, Counter] = defaultdict(Counter)
    for f, a, b in hits:
        by[f].append((a, b))
        words[f][" ".join(inv.repair(text[x:y]).lower() for x, y in spans[a:b])] += 1
    k_old = Counter(x["feature"] for x in old["sample"])
    import bisect

    sample = []
    for fid in feat4.ADDED_MARKERS:
        occ = by.get(fid, [])
        room = max(0, s["sample_per_feature"] - k_old.get(fid, 0))
        rng = random.Random(f"{s['seed']}|{name}|{fid}|v4")
        pick = sorted(rng.sample(range(len(occ)), min(len(occ), room)))
        for n, i in enumerate(pick):
            a, b = occ[i]
            seg = bisect.bisect_right(starts, spans[a][0]) - 1
            ctx = s["context_words"]
            sample.append({"id": f"{name}|{fid}|v{n}", "feature": fid, "ref": refs[seg],
                           "char": spans[a][0],
                           "passage": tw.passage(text, spans, a, b, ctx)})  # fmt: skip
    res = {"name": name, "hits": {f: len(v) for f, v in by.items()},
           "words": {f: dict(v) for f, v in words.items()}, "sample": sample}  # fmt: skip
    out(path).write_text(json.dumps(res))
    return res


# ------------------------------------------------------------------------------ texts


def cut(raw: str, start: str, end: str | None, nth: int = 1) -> str | None:
    """From the ``nth`` occurrence of ``start`` to the first ``end`` after it (None: to the end
    of the text); None when a marker is missing (never cut elsewhere)."""
    a = -1
    for _ in range(nth):
        a = raw.find(start, a + 1)
        if a < 0:
            return None
    b = raw.find(end, a + len(start)) if end else len(raw)
    if b < 0:
        return None
    return raw[a:b].strip() or None


def cut_text(key: str, cfg: dict) -> str | None:
    """A source cut at its pinned markers; None when the source or a marker is missing."""
    spec = settings4(cfg)["cuts"][key]
    segs = tw.load(spec["source"], cfg4(cfg))
    if not segs:
        return None
    return cut(segs[0][1], spec["start"], spec.get("end"), spec.get("start_nth") or 1)


def segments_of(t: dict, cfg: dict) -> list[tuple[str | None, str]] | None:
    if t["source"].startswith("cut:"):
        one = cut_text(t["source"][4:], cfg)
        return None if one is None else [(None, one)]
    return t3.segments_of(t, cfg4(cfg))


def all_texts(cfg: dict, new_texts: bool = True) -> list[dict]:
    """Every text of the third design (rule-drawn works with the second design's subject
    answers), this design's added texts when ``new_texts``; the dropped rows left out."""
    c = cfg4(cfg) if new_texts else t3.cfg3(cfg)
    drop = set(settings4(cfg)["drop_rows"])
    return [t for t in tw.all_texts(c, tw.subject_answers()) if t["row"] not in drop]


def collect(cfg: dict, new_texts: bool = True, vocab: bool = True,
            only: set[str] | None = None) -> tuple[list[dict], dict[str, dict]]:  # fmt: skip
    """Texts and their mentions: the third design's draw (``old``), the added words' draw
    (``vocab``) and the sample the score reads; part texts merged into their host."""
    c = cfg4(cfg)
    texts = all_texts(cfg, new_texts)
    tw._named(c)
    ments: dict[str, dict] = {}
    for t in texts:
        if only is not None and t["name"] not in only:
            continue
        segs = segments_of(t, cfg)
        if segs is None:
            continue
        with t3.features3():
            old = tw.mentions_of(t["name"], segs, c)
        m = {"name": t["name"], "words": old["words"], "hits": dict(old["hits"]),
             "old": old["sample"], "vocab": [], "vocab_hits": {}, "vocab_words": {}}  # fmt: skip
        if vocab:
            v = vocab_mentions(t["name"], segs, old, cfg)
            m.update(vocab=v["sample"], vocab_hits=v["hits"], vocab_words=v["words"])
        m["sample"] = m["old"] + m["vocab"]
        ments[t["name"]] = m
    merge = settings4(cfg)["merge"] if new_texts else {}
    for part, host in merge.items():
        if part in ments and host in ments:
            h, p = ments[host], ments.pop(part)
            ments[host] = {**h, "words": h["words"] + p["words"],
                           "hits": dict(Counter(h["hits"]) + Counter(p["hits"])),
                           "old": h["old"] + p["old"], "vocab": h["vocab"] + p["vocab"],
                           "sample": h["sample"] + p["sample"], "parts": [part]}  # fmt: skip
        elif part in ments:
            ments.pop(part)
    texts = [t for t in texts if t["name"] not in merge]
    return texts, ments


def new_text_names(cfg: dict) -> list[str]:
    return list(settings4(cfg)["texts_add"])


# ------------------------------------------------------------------------------ scoring


def fiction(t: dict, cfg: dict) -> bool:
    return t.get("row") in set(settings4(cfg)["fiction_rows"])


def stated(mentions: list[dict], parsed: dict[str, tuple[str, str, str]], words: int, s: dict,
           absence: str, is_fiction: bool, place: str = "main") -> dict[str, str]:  # fmt: skip
    """``tw.stated`` with the absence rule switched: ``third`` (the third design's), ``explicit``
    (only a lack statement), ``silence_nonfiction`` (a lack, or silence in a long text outside
    the fiction rows, topic rule as before)."""
    have: Counter = Counter()
    lack: Counter = Counter()
    for m in mentions:
        p = parsed.get(m["id"])
        if p is None or p[0] != "S":
            continue
        here = tw.counts_main(p, s) if place == "main" else p[2] == "E"
        if not here:
            continue
        if p[1] == "H":
            have[m["feature"]] += 1
        elif p[1] == "L":
            lack[m["feature"]] += 1
    topic_have: Counter = Counter()
    for fid, k in have.items():
        topic_have[feat3.FEATURES[fid][1]] += k
    silence = absence == "third" or (absence == "silence_nonfiction" and not is_fiction)
    res = {}
    for fid, spec in feat3.FEATURES.items():
        if have[fid] >= s["present_min_attr"]:
            res[fid] = "present"
        elif lack[fid] and not have[fid]:
            res[fid] = "absent"
        elif (silence and have[fid] == 0 and words >= s["absent_min_words"]
              and topic_have[spec[1]] - have[fid] >= s["topic_min"]):  # fmt: skip
            res[fid] = "absent"
        else:
            res[fid] = "not stated"
    return res


def d2_letter(reply: str) -> str | None:
    return tw.parse_letter(reply, "NBK")


def parse_job(reply: str | None, job: dict):
    """For the judge runner (``logs/lab/judge_runner_jobs.zsh``): a D2 reply (``#d2`` ids and the
    made-up ``d2syn|`` passages) or a first reading, parsed as the score reads it; None if
    unreadable."""
    if reply is None:
        return None
    d2 = "#d2" in job["id"] or job["id"].startswith("d2syn|")
    return d2_letter(reply) if d2 else tw.parse_first(reply)


def recode(sample: list[dict], parsed: dict[str, tuple[str, str, str]], answers: dict[str, str],
           cfg: dict, log: bool = True) -> tuple[dict, dict]:  # fmt: skip
    """D2: every S,H mention of a ``d2_features`` feature read with its second answer: N (a
    native kind) -> W, B (only since outsiders came) -> B, K -> as it was. A missing or
    unparseable second answer leaves the mention open."""
    feats = set(settings4(cfg)["d2_features"])
    got = dict(parsed)
    st = Counter()
    for m in sample:
        p = parsed.get(m["id"])
        if p is None or m["feature"] not in feats or p[:2] != ("S", "H"):
            continue
        st["asked"] += 1
        a = answers.get(m["id"] + "#d2")
        if a is None:
            st["open"] += 1
            got.pop(m["id"])
            continue
        letter = d2_letter(a)
        if letter is None:
            st["unparseable"] += 1
            if log:
                tw.log_unparsed(m["id"] + "#d2", a)
            got.pop(m["id"])
            continue
        st[letter] += 1
        if letter == "N":
            got[m["id"]] = ("S", "W", p[2])
        elif letter == "B":
            got[m["id"]] = ("S", "B", p[2])
    return got, dict(st)


def score_texts(texts: list[dict], ments: dict[str, dict], answers: dict[str, str], cfg: dict,
                c: dict, opts: dict, log: bool = True) -> tuple[dict, dict, dict]:  # fmt: skip
    """(states per complete text, reading status, signature) under ``opts`` (absence, d2)."""
    s = tw.settings(c)
    states, status, sig = {}, {}, {}
    for t in texts:
        m = ments.get(t["name"])
        if m is None:
            status[t["name"]] = {"state": "not attempted (text not held)"}
            continue
        ids = [x["id"] for x in m["sample"]]
        parsed, st = tw.readings(ids, answers, log=log)
        if opts.get("d2"):
            parsed, d2 = recode(m["sample"], parsed, answers, cfg, log)
            st = {**st, "d2": d2}
            complete = (
                st["answered"] == st["asked"] and not d2.get("open") and not d2.get("unparseable")
            )
        else:
            complete = st["answered"] == st["asked"]
        status[t["name"]] = st
        sig[t["name"]] = tw.signature(m["sample"], parsed)
        if complete:
            states[t["name"]] = stated(m["sample"], parsed, m["words"], s, opts["absence"],
                                       fiction(t, cfg))  # fmt: skip
    return states, status, sig


def kept_features(values: dict[str, dict], rule: str, min_settled: int
                  ) -> tuple[list[str], dict[str, list[str]]]:  # fmt: skip
    """``third``: the third design's rule (``tw.kept_features``). ``two_of_three`` (D5): kept
    when at least ``min_settled`` of the three ancient worlds are settled and the settled worlds,
    the contemporary column with them when settled, do not all agree."""
    if rule == "third":
        return tw.kept_features(values)
    keep, dropped = [], {"concordant": [], "unsettled": []}
    for fid, row in values.items():
        vals = [row[w]["value"] for w in feat3.ANCIENT if row[w]["value"] != "unsettled"]
        if len(vals) < min_settled:
            dropped["unsettled"].append(fid)
            continue
        if row[CT]["value"] != "unsettled":
            vals.append(row[CT]["value"])
        if len(set(vals)) == 1:
            dropped["concordant"].append(fid)
        else:
            keep.append(fid)
    return keep, dropped


def known_and_values(texts: list[dict], ments: dict[str, dict], answers: dict[str, str],
                     cfg: dict, c: dict, opts: dict, log: bool = True) -> dict:  # fmt: skip
    """World values, kept features and the known texts under ``opts``. Never the book."""
    s = tw.settings(c)
    ref = [t for t in texts if t["role"] in ("reference", "rule") and t["row"]]
    known = [t for t in texts if t["role"] in ("known", "control")]
    states, status, sig = score_texts(ref + known, ments, answers, cfg, c, opts, log)
    open_refs = [t["name"] for t in ref
                 if t3.pooled(t, c) and t["name"] in ments and t["name"] not in states]  # fmt: skip
    values = tw.world_values(states, tw.world_rows(texts), c)
    keep, dropped = kept_features(values, opts["kept"], settings4(cfg)["kept_min_settled"])
    res_known = {}
    for t in known:
        n = t["name"]
        if n not in ments:
            res_known[n] = {"role": t["role"], "state": "not attempted (text not held)"}
            continue
        if n not in states:
            res_known[n] = {"role": t["role"], "state": "open", **status[n]}
            continue
        sd = tw.side(states[n], keep, values, c)
        feats = sd.pop("features")
        row = {"role": t["role"], "own_world": t["world"], "words": ments[n]["words"], **sd,
               "signature": sig[n],
               "misses": sorted(f for f, v in feats.items()
                                if t["world"] in feat3.WORLDS
                                and values[f][t["world"]]["value"] in ("present", "absent")
                                and t["world"] not in v["agrees_with"])}  # fmt: skip
        if t["role"] == "known":
            row["passes"] = tw.known_passes(n, t["world"], sd, s)
        res_known[n] = row
    kn = [t["name"] for t in texts if t["role"] == "known"]
    complete = not open_refs and all("passes" in res_known.get(n, {}) for n in kn)
    return {"references_open": open_refs, "features_kept": keep, "dropped": dropped,
            "world_values": values, "known": res_known,
            "known_passed": sum(bool(res_known.get(n, {}).get("passes")) for n in kn),
            "known_n": len(kn), "diaz_passes": res_known.get(DIAZ, {}).get("passes"),
            "known_complete": complete,
            "known_all_pass": bool(complete and all(res_known[n]["passes"] for n in kn)),
            "status": {n: status[n] for n in status if n in res_known},
            "states": states}  # fmt: skip


# ------------------------------------------------------------------------------ structural step

VARIANTS: dict[str, dict] = {
    "third_recomputed": {"absence": "third", "drop_news": False, "kept": "third"},
    "D1_explicit": {"absence": "explicit", "drop_news": False, "kept": "third"},
    "D1_silence_nonfiction": {"absence": "silence_nonfiction", "drop_news": False,
                              "kept": "third"},
    "D4_no_newspapers": {"absence": "third", "drop_news": True, "kept": "third"},
    "D5_two_of_three": {"absence": "third", "drop_news": False, "kept": "two_of_three"},
    "D4_D5": {"absence": "third", "drop_news": True, "kept": "two_of_three"},
    "D1_explicit_D4_D5": {"absence": "explicit", "drop_news": True, "kept": "two_of_three"},
    "D1_silence_nonfiction_D4_D5": {"absence": "silence_nonfiction", "drop_news": True,
                                    "kept": "two_of_three"},
}  # fmt: skip


def structural(cfg: dict, texts: list[dict], ments: dict[str, dict], answers: dict[str, str],
               log: bool = False) -> dict:  # fmt: skip
    """D1, D4 and D5 alone and together on the third design's texts and answers (no new text,
    no added word, no second question): which changes carry weight. Not the decision."""
    res: dict = {"label": SIMULATED + "; the third design's answers, read under each variant",
                 "variants": {}}  # fmt: skip
    for name, v in VARIANTS.items():
        c = variant_cfg(cfg, v["drop_news"])
        tx = [t for t in texts if not (v["drop_news"] and t["row"] in
                                       settings4(cfg)["drop_rows"])]  # fmt: skip
        ev = known_and_values(tx, ments, answers, cfg, c, v, log)
        res["variants"][name] = {
            "settings": v,
            "features_kept": len(ev["features_kept"]),
            "kept": ev["features_kept"],
            "unsettled": len(ev["dropped"]["unsettled"]),
            "known_passed": f"{ev['known_passed']} of {ev['known_n']}",
            "diaz_passes": ev["diaz_passes"],
            "known": {n: {k: r.get(k) for k in ("sides_with", "lead", "agree",
                                                "resample_lead_share", "stated", "passes",
                                                "misses")}
                      for n, r in ev["known"].items() if r.get("role") == "known"},
        }  # fmt: skip
    return res


# ------------------------------------------------------------------------------ D2 prompt and check

D2_PROMPT = """You are helping a study read old books. Your answer is recorded as simulated \
judging by an AI model.

The book is about: {subject}.
Feature: {label}.
An earlier reading found that the passage below gives the bracketed thing [[like this]] to the \
people the book is about, as something they have or use.

Passage:
{passage}

Judge only from what the passage itself says, not from what you know of these people or of the \
book. Does the passage say either of these about the bracketed thing?
N = it is a native kind, different from the thing the word names in Europe, Asia or Africa: the \
passage marks it so (for example "of the country", "Indian hogs", "a kind of their own", \
"different from those of Castile"), or describes it as a different animal, plant or material
B = the people have it only since outsiders came: the passage says it was brought, introduced or \
taught to them by strangers, or that they keep it now but did not before
K = neither: the passage gives no such sign (a comparison with the reader's own things, without \
saying it is another kind, is K)

Reply with one letter: N, B or K."""


def prompt_d2(label: str, subject: str, text: str) -> str:
    return D2_PROMPT.format(subject=subject, label=label, passage=text)


D2_THINGS = [("swine", "hogs"), ("cattle", "cattle"), ("sheep_goats", "sheep"),
             ("wheat_barley", "wheat"), ("horses", "horses"), ("iron_steel", "iron"),
             ("vine_olive_fig", "vines")]  # fmt: skip
D2_PEOPLE = ["the Toravi", "the people of Ulmesh", "the Kendari", "the children of Oshan",
             "the Pelasu"]  # fmt: skip
D2_OUTSIDERS = ["the merchants from the eastern sea", "the soldiers of Captain Varela",
                "the settlers from over the ocean"]  # fmt: skip
# frame: (template, accepted answers; the first is the key)
D2_FRAMES: dict[str, tuple[str, str]] = {
    "own_plain": ("Every household of {P} kept [[{T}]], and the elders counted their wealth by "
                  "them.", "K"),
    "own_ancient": ("From the days of their first fathers {P} have had [[{T}]], as their oldest "
                    "songs tell.", "K"),
    "own_compared": ("The [[{T}]] of {P} were much like those of our own farms, and they had "
                     "kept them since the beginning of their nation.", "K"),
    "native_country": ("{P} have [[{T}]] of the country, a kind of their own, quite unlike those "
                       "of Europe in shape and size.", "N"),
    "native_name": ("What the travellers called the [[{T}]] of {P} are of another kind from "
                    "ours, found nowhere else; they gave them the name only for want of a "
                    "better word.", "N"),
    "native_castile": ("{P} keep [[{T}]] of their own land, which differ from those of Castile "
                       "as much as a lynx differs from a cat.", "N"),
    "brought_since": ("{P} have had [[{T}]] only since {O} came; before that they had never "
                      "seen any.", "B"),
    "brought_now": ("Now that {O} have taught them, {P} keep [[{T}]] and sell them in the "
                    "market, which their grandfathers never did.", "B"),
}  # fmt: skip


def d2_synthetic(cfg: dict) -> list[dict]:
    s4 = settings4(cfg)
    rng = random.Random(f"{s4['d2_seed']}-synthetic")
    rows = []
    for fid, thing in D2_THINGS[: s4["d2_synthetic_things"]]:
        for frame, (tpl, key) in D2_FRAMES.items():
            p, o = rng.choice(D2_PEOPLE), rng.choice(D2_OUTSIDERS)
            text = tpl.format(P=p, O=o, T=thing)
            rows.append({"id": f"d2syn|{fid}|{frame}", "feature": fid, "frame": frame,
                         "subject": p, "passage": text[0].upper() + text[1:],
                         "key": key})  # fmt: skip
    return rows


def qualifying(texts: list[dict], ments: dict[str, dict], answers: dict[str, str], cfg: dict,
               roles: tuple[str, ...]) -> list[tuple[dict, dict]]:  # fmt: skip
    """(text, mention) for every sampled mention whose first answer is S,H on a D2 feature, in
    the texts of ``roles`` that the score reads (reference and rule texts only when pooled)."""
    c = cfg4(cfg)
    feats = set(settings4(cfg)["d2_features"])
    res = []
    for t in texts:
        if t["role"] not in roles or t["name"] not in ments:
            continue
        if t["role"] in ("reference", "rule") and not t3.pooled(t, c):
            continue
        for x in ments[t["name"]]["sample"]:
            if x["feature"] not in feats or x["id"] not in answers:
                continue
            p = tw.parse_first(answers[x["id"]])
            if p is not None and p[:2] == ("S", "H"):
                res.append((t, x))
    return res


def d2_real_draw(pool: list[tuple[dict, dict]], cfg: dict) -> list[str]:
    """``d2_real_n`` real mentions, by stratum (texts of the Mesoamerica world, the rest)."""
    s4 = settings4(cfg)
    rng = random.Random(f"{s4['d2_seed']}-real")
    ms = sorted(x["id"] for t, x in pool if t["world"] == MS)
    rest = sorted(x["id"] for t, x in pool if t["world"] != MS)
    st = s4["d2_real_strata"]
    pick = rng.sample(ms, min(st["mesoamerica"], len(ms)))
    pick += rng.sample(rest, min(st["other"], len(rest)))
    return sorted(pick)


def d2_check(meta: dict, answers: dict[str, str], cfg: dict, log: bool = True) -> dict:
    """The D2 check, graded as the score reads it (stands against recoded); three-way beside."""
    s4 = settings4(cfg)
    syn = meta["d2_synthetic"]
    if not syn:
        return {"label": SIMULATED, "state": "not attempted (no jobs written)", "bars": {},
                "complete": False, "passed": False}  # fmt: skip
    right_b = right_3 = n = 0
    by_frame: dict[str, Counter] = defaultdict(Counter)
    open_syn = 0
    for r in syn:
        a = answers.get(r["id"])
        p = d2_letter(a) if a is not None else None
        if p is None:
            open_syn += 1
            if a is not None and log:
                tw.log_unparsed(r["id"], a)
            continue
        n += 1
        ok_b = (p == "K") == (r["key"][0] == "K")
        right_b += ok_b
        right_3 += p in r["key"]
        by_frame[r["frame"]]["n"] += 1
        by_frame[r["frame"]]["right_binary"] += ok_b
        by_frame[r["frame"]][f"answer {p}"] += 1
    real = meta["d2_real"]
    main, second = {}, {}
    for i in real:
        for d, key in ((main, i + "#d2"), (second, i + "#d2#opus")):
            a = answers.get(key)
            p = d2_letter(a) if a is not None else None
            if p is not None:
                d[i] = p
            elif a is not None and log:
                tw.log_unparsed(key, a)
    both = [i for i in real if i in main and i in second]
    pairs = [(main[i] == "K", second[i] == "K") for i in both]
    res = {
        "label": SIMULATED,
        "readers": {"main": tw.settings(cfg4(cfg))["judge_model"],
                    "second": s4["d2_second_reader"]},
        "synthetic": {"asked": len(syn), "answered": n, "open": open_syn,
                      "right_binary": right_b, "right_binary_share": t3._share(right_b, n),
                      "right_three_way": right_3, "right_three_way_share": t3._share(right_3, n),
                      "by_frame": {k: dict(v) for k, v in sorted(by_frame.items())}},
        "real": {"asked": len(real), "main_answered": len(main), "second_answered": len(second),
                 "both": len(both),
                 "agree_binary": t3._share(sum(a == b for a, b in pairs), len(both)),
                 "kappa_binary": t3.kappa(pairs),
                 "agree_three_way": t3._share(sum(main[i] == second[i] for i in both), len(both)),
                 "recoded_by_main": sum(main[i] != "K" for i in both),
                 "recoded_by_second": sum(second[i] != "K" for i in both),
                 "answers_main": dict(Counter(main[i] for i in both)),
                 "answers_second": dict(Counter(second[i] for i in both))},
    }  # fmt: skip
    complete = n == len(syn) and len(both) == len(real)
    bars = {"synthetic": (res["synthetic"]["right_binary_share"] or 0) >= s4["d2_bar_synthetic"],
            "real_agree": (res["real"]["agree_binary"] or 0) >= s4["d2_bar_agree"]}  # fmt: skip
    res["bars"] = bars
    res["complete"] = complete
    res["passed"] = bool(complete and all(bars.values()))
    res["state"] = "passed" if res["passed"] else ("open" if not complete else "missed")
    return res


# ------------------------------------------------------------------------------ answers


def answers_all(cfg: dict) -> dict[str, str]:
    got = t3.all_answers(cfg)
    got.update(tw.load_answers([CARD / f"answers_{k}.jsonl" for k in FILES]))
    return got


def meta_of() -> dict:
    """The D2 check's made-up passages and real ids; empty before ``jobs`` has written them."""
    p = CARD / "jobs_meta.json"
    return json.loads(p.read_text()) if p.exists() else {"d2_synthetic": [], "d2_real": []}


# ------------------------------------------------------------------------------ jobs


def write_jobs(name: str, rows: list[dict]) -> int:
    out(CARD / f"jobs_{name}.jsonl").write_text("".join(json.dumps(j) + "\n" for j in rows))
    return len(rows)


def is_vocab(mention_id: str) -> bool:
    """A mention found by an added word (``name|feature|v<n>``)."""
    return mention_id.rsplit("|", 1)[-1].startswith("v")


def in_scope(t: dict, c: dict) -> bool:
    """A text the checks read: known and control texts, and reference and rule-drawn texts of a
    pooled row."""
    return t["role"] in ("known", "control") or (
        t["role"] in ("reference", "rule") and t3.pooled(t, c)
    )


def cmd_jobs(cfg: dict, dry: bool = False) -> dict:
    """d2_check and d2_check_opus first; then new_texts (first reading), new_vocab (added
    words in the third design's texts), d2 (second question on the third design's S,H answers);
    d2_new once the new first readings exist; last the book's new_vocab_book and d2_book."""
    c = cfg4(cfg)
    texts, ments = collect(cfg)
    answers = answers_all(cfg)
    labels = {f: v[0] for f, v in feat3.FEATURES.items()}
    new = set(new_text_names(cfg))
    book = [t for t in texts if t["role"] == "book"]
    files: dict[str, list[dict]] = {k: [] for k in FILES}
    syn = d2_synthetic(cfg)
    for r in syn:
        files["d2_check"].append({"id": r["id"], "prompt": prompt_d2(labels[r["feature"]],
                                                                      r["subject"],
                                                                      r["passage"])})  # fmt: skip
    pool = qualifying(texts, ments, answers, cfg, ("known", "reference", "rule"))
    pool = [(t, x) for t, x in pool if t["name"] not in new and not is_vocab(x["id"])]
    # the check's real mentions are drawn once, before any answer: a later ``jobs`` (written for
    # d2_new) must not redraw them when new first readings enlarge the pool (BOM-109, 2026-12-05)
    real = meta_of().get("d2_real") or d2_real_draw(pool, cfg)
    real_set = set(real)
    by_id = {x["id"]: (t, x) for t, x in pool}
    for i in real:
        t, x = by_id[i]
        q = prompt_d2(labels[x["feature"]], t["subject"], x["passage"])
        files["d2_check"].append({"id": i + "#d2", "prompt": q})
        files["d2_check_opus"].append({"id": i + "#d2#opus", "prompt": q})
    parts = set(settings4(cfg)["merge"])
    for t in texts:
        m = ments.get(t["name"])
        if m is None or not (in_scope(t, c) or t["role"] == "book"):
            continue
        is_new = t["name"] in new
        for x in m["sample"]:
            from_part = x["id"].split("|", 1)[0] in parts
            q = {"id": x["id"], "prompt": t3.prompt3(labels[x["feature"]], t["subject"],
                                                       x["passage"])}  # fmt: skip
            if is_new or from_part:
                files["new_texts"].append(q)
            elif is_vocab(x["id"]):
                files["new_vocab_book" if t["role"] == "book" else "new_vocab"].append(q)
    d2_all = qualifying(texts, ments, answers, cfg, ("known", "reference", "rule", "control",
                                                     "book"))  # fmt: skip
    for t, x in d2_all:
        if x["id"] in real_set:
            continue
        q = {"id": x["id"] + "#d2", "prompt": prompt_d2(labels[x["feature"]], t["subject"],
                                                          x["passage"])}  # fmt: skip
        fresh = t["name"] in new or x["id"].split("|", 1)[0] in parts or is_vocab(x["id"])
        if t["role"] == "book":
            files["d2_book"].append(q)
        elif fresh:
            files["d2_new"].append(q)
        else:
            files["d2"].append(q)
    # the second question waits on a first answer: how many first readings are still open
    feats = set(settings4(cfg)["d2_features"])
    pending = sum(1 for k in ("new_texts", "new_vocab", "new_vocab_book") for q in files[k]
                  if q["id"].split("|")[-2] in feats and q["id"] not in answers)  # fmt: skip
    book_open = sum(1 for t in book for x in ments.get(t["name"], {}).get("old", [])
                    if x["id"] not in answers)  # fmt: skip
    if dry:  # counted, nothing written
        sizes = {f"jobs_{k}.jsonl": len(rows) for k, rows in files.items()}
    else:
        sizes = {f"jobs_{k}.jsonl": write_jobs(k, rows) for k, rows in files.items()}
    meta = {"d2_synthetic": syn, "d2_real": real}
    if not dry:
        out(CARD / "jobs_meta.json").write_text(json.dumps(meta))
    per_hour = cfg["lab"]["judge"]["per_hour"]
    check = sizes["jobs_d2_check.jsonl"] + sizes["jobs_d2_check_opus.jsonl"]
    before_book = sum(sizes[f"jobs_{k}.jsonl"] for k in ("new_texts", "new_vocab", "d2", "d2_new"))
    book_q = sizes["jobs_new_vocab_book.jsonl"] + sizes["jobs_d2_book.jsonl"]
    return {
        "questions": sizes,
        "total_questions": sum(sizes.values()),
        "hours_at_per_hour": {k: round(v / per_hour, 2) for k, v in sizes.items()},
        "check_questions": check,
        "before_book_questions": before_book,
        "book_questions": book_q,
        "d2_second_questions_waiting_on_first_readings": pending,
        "d2_real_check": len(real),
        "d2_real_by_world": dict(Counter(by_id[i][0]["world"] for i in real)),
        "d2_qualifying_existing": len(pool),
        "book_first_readings_open": book_open,
        "reused_third_design_answers": sum(1 for t in texts if t["name"] in ments
                                           for x in ments[t["name"]]["old"]
                                           if x["id"] in answers),  # fmt: skip
        "per_hour": per_hour,
        "models": {"main": tw.settings(c)["judge_model"],
                   "second": settings4(cfg)["d2_second_reader"]},
        "order": "d2_check (main) and d2_check_opus (second reader); d2-check; new_texts, "
        "new_vocab, d2; then jobs again (writes d2_new from the new first readings) and d2_new; "
        "check; last new_vocab_book and d2_book",
        "labelled": SIMULATED + ("; counted only (--dry), no jobs file written" if dry
                                 else "; prepared, not run"),
    }  # fmt: skip


# ------------------------------------------------------------------------------ texts command


def cmd_texts(cfg: dict) -> dict:
    """Every text and cut: words, third-design hits, added-word hits per word and text (the
    false-hit check), and the places they fill."""
    texts, ments = collect(cfg)
    s4 = settings4(cfg)
    cuts = {}
    for key in s4["cuts"]:
        one = cut_text(key, cfg)
        cuts[key] = ({"state": "cut", "words": len(one.split())} if one
                     else {"state": "not attempted (source or marker missing)"})  # fmt: skip
    per_text = {}
    for t in texts:
        m = ments.get(t["name"])
        if m is None:
            continue
        per_text[t["name"]] = {"role": t["role"], "world": t["world"], "row": t["row"],
                               "words": m["words"], "fiction": fiction(t, cfg),
                               "marker_hits": sum(m["hits"].values()),
                               "sampled_third": len(m["old"]), "added_hits": m["vocab_hits"],
                               "added_sampled": len(m["vocab"]),
                               "parts": m.get("parts", [])}  # fmt: skip
    by_word: dict[str, dict[str, dict[str, int]]] = defaultdict(lambda: defaultdict(dict))
    for n, m in ments.items():
        for f, ws in m["vocab_words"].items():
            for w, k in ws.items():
                by_word[f][w][n] = k
    added = {f: {w: {"hits": sum(v.values()), "texts": len(v), "by_text": dict(sorted(v.items()))}
                 for w, v in sorted(ws.items())} for f, ws in sorted(by_word.items())}  # fmt: skip
    return {"cuts": cuts, "texts": per_text,
            "new_texts": {n: per_text.get(n, "merged or not attempted")
                          for n in new_text_names(cfg)},
            "added_words": added,
            "added_by_feature": {f: {"hits": sum(v["hits"] for v in ws.values()),
                                     "sampled": sum(1 for m in ments.values() for x in m["vocab"]
                                                    if x["feature"] == f)}
                                 for f, ws in added.items()},
            "excluded": s4["excluded"]}  # fmt: skip


# ------------------------------------------------------------------------------ check and run


def opts_of(cfg: dict, absence: str | None = None) -> dict:
    s4 = settings4(cfg)
    return {"absence": absence or s4["absence"], "kept": s4["kept_rule"], "d2": True}


def evaluate(cfg: dict, texts: list[dict], ments: dict[str, dict], answers: dict[str, str],
             log: bool = True) -> dict:  # fmt: skip
    """The reader check (the third design's, prompt unchanged), the D2 check, then world values
    and the known texts under each absence variant (the deciding one decides). Never the book."""
    c = cfg4(cfg)
    s4 = settings4(cfg)
    jc3 = t3.judge_check(t3.meta_of(), answers, cfg, log=False)
    jc4 = d2_check(meta_of(), answers, cfg, log)
    by_absence = {a: known_and_values(texts, ments, answers, cfg, c, opts_of(cfg, a), log)
                  for a in s4["absence_variants"]}  # fmt: skip
    ev = by_absence[s4["absence"]]
    passed = bool(jc3["passed"] and jc4["passed"] and ev["known_all_pass"])
    for v in by_absence.values():
        v.pop("states")
    return {"reader_check_third_design": {k: jc3[k] for k in ("state", "bars")},
            "d2_check": jc4, "deciding_absence": s4["absence"], "by_absence": by_absence,
            "diaz_passes": ev["diaz_passes"], "complete": ev["known_complete"]
            and jc4["complete"], "passed": passed}  # fmt: skip


def score_book(ments: dict[str, dict], answers: dict[str, str], values: dict, keep: list[str],
               cfg: dict, absence: str) -> dict:  # fmt: skip
    """``tw.score_book`` with this design's stated values (D1, D2, added words)."""
    c = cfg4(cfg)
    s = tw.settings(c)
    m = ments["book_of_mormon"]
    parsed, st = tw.readings([x["id"] for x in m["sample"]], answers)
    parsed, d2 = recode(m["sample"], parsed, answers, cfg)
    if st["answered"] != st["asked"] or d2.get("open") or d2.get("unparseable"):
        return {"state": "open", **st, "d2": d2}
    res: dict = {"reading": st, "d2": d2, "signature": tw.signature(m["sample"], parsed)}
    noq = [x for x in m["sample"] if not (x["ref"] or "").endswith(" Q")]
    words_noq = sum(len(t.split()) for r, t in tw.bom_units() if not r.endswith(" Q"))
    for label, sample, words, place in (("whole", m["sample"], m["words"], "main"),
                                        ("without_quoted", noq, words_noq, "main"),
                                        ("old_world_scenes", m["sample"], m["words"],
                                         "elsewhere")):  # fmt: skip
        sts = stated(sample, parsed, words, s, absence, False, place)
        sd = tw.side(sts, keep, values, c)
        for fid, v in sd["features"].items():
            v["refs"] = [x["ref"] for x in sample if x["feature"] == fid
                         and parsed[x["id"]][:2] == ("S", "H")][:5]  # fmt: skip
        sd["composite"] = tw.composite(sd, s)
        res[label] = sd
    w, q = res["whole"], res["without_quoted"]
    lead = w["sides_with"]
    if (lead == q["sides_with"] and lead in feat3.WORLDS
            and w["resample_lead_share"].get(lead, 0) >= s["known_resample_share"]):  # fmt: skip
        res["verdict"] = f"sides with {lead}"
    elif w["composite"]:
        res["verdict"] = "composite: " + "+".join(w["composite"])
    else:
        res["verdict"] = "cannot tell"
    return res


def cmd_check(cfg: dict) -> dict:
    texts, ments = collect(cfg)
    return evaluate(cfg, texts, ments, answers_all(cfg))


def cmd_run(cfg: dict) -> dict:
    texts, ments = collect(cfg)
    answers = answers_all(cfg)
    ev = evaluate(cfg, texts, ments, answers)
    res = {"test": "BOM-109 fourth design (lab; exploratory)", "card": str(CARD / "card.md"),
           "label": SIMULATED, "check": ev}  # fmt: skip
    if not ev["passed"]:
        why = ("the checks are not complete (open answers)" if not ev["complete"]
               else "a check missed")  # fmt: skip
        res["book_of_mormon"] = f"not scored: {why}"
        return res
    res["book_of_mormon"] = {
        a: score_book(ments, answers, v["world_values"], v["features_kept"], cfg, a)
        for a, v in ev["by_absence"].items()
    }
    res["deciding"] = settings4(cfg)["absence"]
    return res


# ------------------------------------------------------------------------------ held-out texts


def held_out(cfg: dict, texts: list[dict], ments: dict[str, dict], answers: dict[str, str],
             opts: dict) -> dict:  # fmt: skip
    """Each reference or rule-drawn text of a pooled row (card 2026-12-04-three-worlds-heldout):
    taken out of its world's profile, the values and kept features recomputed without it, then
    scored as a known text. Never the book."""
    c = cfg4(cfg)
    s, s4 = tw.settings(c), settings4(cfg)
    h = s4["held_out"]
    ref = [t for t in texts if t["role"] in ("reference", "rule") and t["row"]]
    states, status, _sig = score_texts(ref, ments, answers, cfg, c, opts, log=False)
    rows_all = tw.world_rows(texts)
    per: dict[str, dict] = {}
    for t in ref:
        n = t["name"]
        if t["role"] not in h["roles"] or t["world"] not in h["worlds"] or not t3.pooled(t, c):
            continue
        if n not in states:
            per[n] = {"world": t["world"], "state": "open" if n in ments else "not held"}
            continue
        values = tw.world_values({k: v for k, v in states.items() if k != n},
                                 {k: v for k, v in rows_all.items() if k != n}, c)  # fmt: skip
        keep, _dropped = kept_features(values, opts["kept"], s4["kept_min_settled"])
        sd = tw.side(states[n], keep, values, c)
        sd.pop("features")
        own = t["world"]
        wrong = [w for w in feat3.WORLDS if w != own and sd["sides_with"] == w
                 and sd["lead"] >= s["margin"]
                 and sd["resample_lead_share"].get(w, 0) >= s["known_resample_share"]]  # fmt: skip
        per[n] = {"world": own, "role": t["role"], "row": t["row"], "words": ments[n]["words"],
                  "kept": len(keep), **sd, "passes": tw.known_passes(n, own, sd, s),
                  "sides_with_own": sd["sides_with"] == own,
                  "passes_for_wrong_world": wrong[0] if wrong else None}  # fmt: skip
    by_world = {}
    for w in h["worlds"]:
        rs = [r for r in per.values() if r["world"] == w and "passes" in r]
        npass = sum(r["passes"] for r in rs)
        by_world[w] = {
            "scored": len(rs),
            "open_or_not_held": sum(1 for r in per.values() if r["world"] == w
                                    and "passes" not in r),
            "passed": npass,
            "pass_share": round(npass / len(rs), 3) if rs else None,
            "sides_with_own": sum(r["sides_with_own"] for r in rs),
            "ties": sum(str(r["sides_with"]).startswith("tie") for r in rs),
            "stated_under_3": sum(r["stated"] < 3 for r in rs),
            "passes_for_wrong_world": sum(bool(r["passes_for_wrong_world"]) for r in rs),
            "bar_met": bool(rs) and npass / len(rs) >= h["pass_share_bar"],
        }  # fmt: skip
    wrong_n = sum(v["passes_for_wrong_world"] for v in by_world.values())
    complete = all(v["open_or_not_held"] == 0 for v in by_world.values())
    return {"opts": opts, "by_world": by_world, "texts": per,
            "wrong_world_passes": wrong_n, "complete": complete,
            "bars_met": bool(complete and all(v["bar_met"] for v in by_world.values())
                             and wrong_n <= h["wrong_world_max"])}  # fmt: skip


def cmd_held_out(cfg: dict) -> dict:
    texts, ments = collect(cfg)
    answers = answers_all(cfg)
    s4 = settings4(cfg)
    jc4 = d2_check(meta_of(), answers, cfg, log=False)
    variants = {}
    for ab in s4["absence_variants"]:
        for d2 in (True, False):
            o = {**opts_of(cfg, ab), "d2": d2}
            variants[f"{ab}|d2_{'on' if d2 else 'off'}"] = held_out(cfg, texts, ments, answers, o)
    deciding = f"{s4['absence']}|d2_{'on' if jc4['passed'] else 'off'}"
    return {"test": "BOM-109 fourth design, held-out texts (lab; exploratory)",
            "card": str(NOTES / "owner" / "2026-12-04-three-worlds-heldout" / "card.md"),
            "label": SIMULATED, "bars": s4["held_out"],
            "d2_check": {k: jc4[k] for k in ("state", "bars", "passed")},
            "deciding": deciding, "bars_met": variants[deciding]["bars_met"],
            "variants": variants}  # fmt: skip


# ------------------------------------------------------------------------------ command line


def write(path: Path, res: dict) -> None:
    with t3.features3():
        out(path).write_text(json.dumps(tw.stamp(res), indent=1, default=str) + "\n")


def cmd_structural(cfg: dict) -> dict:
    texts, ments = collect(cfg, new_texts=False, vocab=False)
    return structural(cfg, texts, ments, t3.all_answers(cfg))


def _table(res: dict) -> None:
    names = list(next(iter(res["variants"].values()))["known"])
    print(f"{'variant':32s} kept pass " + " ".join(n[:10] for n in names))
    for v, r in res["variants"].items():
        cells = " ".join(
            f"{(r['known'][n]['sides_with'] or '')[:3]}{r['known'][n]['lead']}"
            f"{'+' if r['known'][n]['passes'] else '-'}".ljust(10)
            for n in names
        )
        print(f"{v:32s} {r['features_kept']:>4} {r['known_passed']:>4} {cells}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument(
        "cmd", choices=["structural", "texts", "jobs", "d2-check", "check", "run", "held-out"]
    )
    ap.add_argument("--dry", action="store_true", help="jobs: count the questions, write nothing")
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "structural":
        res = cmd_structural(cfg)
        write(OUT / "structural.json", res)
        _table(res)
    elif a.cmd == "texts":
        res = cmd_texts(cfg)
        write(OUT / "texts.json", res)
        print(json.dumps({k: res[k] for k in ("cuts", "new_texts", "added_by_feature")}, indent=1))
    elif a.cmd == "jobs":
        res = cmd_jobs(cfg, a.dry)
        write(OUT / ("jobs_dry.json" if a.dry else "jobs.json"), res)
        print(json.dumps(res, indent=1))
    elif a.cmd == "d2-check":
        res = d2_check(meta_of(), answers_all(cfg), cfg)
        write(OUT / "d2_check.json", res)
        print(json.dumps({k: res[k] for k in ("state", "bars")}, indent=1))
        print(json.dumps({k: v for k, v in res["synthetic"].items() if k != "by_frame"}))
        print(json.dumps(res["real"]))
        return 0 if res["passed"] else (2 if res["state"] == "open" else 1)
    elif a.cmd == "check":
        res = cmd_check(cfg)
        write(OUT / "check.json", res)
        for ab, ev in res["by_absence"].items():
            print(f"absence {ab}: kept {len(ev['features_kept'])}, known passed "
                  f"{ev['known_passed']} of {ev['known_n']}, Diaz {ev['diaz_passes']}")  # fmt: skip
        print("D2 check:", res["d2_check"]["state"], " passed:", res["passed"])
    elif a.cmd == "held-out":
        res = cmd_held_out(cfg)
        write(OUT / "held_out.json", res)
        for k, v in res["variants"].items():
            cells = {w: f"{r['passed']}/{r['scored']}" for w, r in v["by_world"].items()}
            print(k, "bars met:", v["bars_met"], "complete:", v["complete"], cells)
        print("deciding:", res["deciding"], "bars met:", res["bars_met"])
    else:
        res = cmd_run(cfg)
        write(OUT / "result.json", res)
        b = res["book_of_mormon"]
        print("checks passed:", res["check"]["passed"], "| book:",
              b if isinstance(b, str) else {k: v.get("verdict") for k, v in b.items()})  # fmt: skip
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
