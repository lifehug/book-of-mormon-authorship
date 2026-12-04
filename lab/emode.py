"""BOM-119: Carmack's early modern syntax rates, measured by rule on every book in the library.

Carmack (Interpreter 2015, 2017, 2018; Skousen and Carmack 2018) reports that the Book of Mormon
uses affirmative periphrastic "did" ("they did go") in 20.2% of past-tense contexts, the King
James Bible in 1.7%, Bible-style books of the 1700s and 1800s in 2% or less, and lists other
features of 1500s-1600s English. This measures each feature by a stated rule (no parser), checks
the rules on known answers (the two published rates; early against late dated works; a hand
check of extracted hits), then places the Book of Mormon among every library work 1500-1830 and
among its controls (Bible-style books, marked translations, Joseph Smith's other texts). The
test card, written first, is ``data/private/lab/owner/2026-11-20-emode-syntax/card.md``;
settings are ``lab.emode`` in the config. Result files hold ids, years and numbers, no text.

The did-rate needs a count of simple past-tense verbs, which without a tagger is approximated:
strong past forms that are only past, past forms shared with the participle and -ed / -'d words
whose stem is a verb (a fixed lexicon of words seen after a modal), not after have, be or a
determiner. Forms identical to the present (put, set, cast) are not counted.

Usage::

    python -m lab.emode lexicon     # build the verb lexicon -> data/corpus/lab/emode/ (3 min)
    python -m lab.emode check       # known-answer checks (b) and (c); writes hits to read (5 min)
    python -m lab.emode pass        # every library work -> data/corpus/lab/emode/part_*.jsonl
    python -m lab.emode run         # -> data/lab/reruns/emode_syntax/result.json (2 min)
    python -m lab.emode did-kinds-jobs   # sampled "did" passages + questions -> private card folder
    python -m lab.emode did-kinds-score  # -> did_kinds.json (+ did_kinds_examples.json)
    python -m lab.emode carmack-features # -> carmack_features.json (+ _examples.json) (1 min)
    python -m lab.emode two-features-jobs   # agentive "of", -th plural candidates -> private card
    python -m lab.emode two-features-second-jobs  # blind second reading (opus) -> private card
    python -m lab.emode two-features-score  # -> two_features.json (+ two_features_examples.json)
"""

from __future__ import annotations

import argparse
import gzip
import json
import random
import re
import subprocess
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pyarrow.compute as pc

from lab import door, registry
from lab.paths import FAST, NOTES, REGISTRY, out
from lab.wherefore import EDITION, LABELS, QUOTED
from metadata import config

OUT = REGISTRY / "reruns" / "emode_syntax"
WORK = FAST / "emode"
LEXICON = WORK / "lexicon.json"
CARD = NOTES / "owner" / "2026-11-20-emode-syntax"
KJV = Path("data/kjv/kjv.jsonl")
CONTROLS = Path("data/controls/pseudo_biblical_primary.jsonl")
BIBLE_STYLE = FAST / "sources" / "bible_style"
MARC = FAST / "sources" / "translation_labels" / "hathitrust_marc.jsonl"
HT_CATALOG = Path("data/catalog/hathitrust.jsonl.gz")
JS = Path("data/private/candidates")
DICTATED = Path("data/private/lab/sources/dictated")

# ----------------------------------------------------------------------------- word lists

TOKEN = re.compile(r"[a-z]+(?:'[a-z]+)?|[.!?;:]")
STOPS = frozenset(".!?;:")
DID = frozenset("did didst dyd dyde didde dydde diddest didest".split())
NEG = frozenset("not never n't nought naught nat".split())
NEG_HEAD = frozenset("neither nor never not".split())
MODALS = frozenset(
    "shall will may might can could would should must shalt wilt canst mayest mayst mightest "
    "couldest wouldest shouldest".split()
)
PRONOUNS = frozenset("he she they we i ye thou it you".split())
WH = frozenset("why how what where when whom who whither whence".split())
DETS = frozenset(
    "the a an his her their my thy our your its this that these those every no some any whose "
    "such all many".split()
)
INV_TRIGGER = frozenset("so thus also then likewise therefore again now yea there here".split())
ADVERBS = frozenset(
    "also again then thus indeed verily likewise all both still yet even there therefore "
    "nevertheless now once ever oft often always first afterwards straightway forthwith "
    "immediately presently soon much greatly exceedingly truly surely really together "
    "thereby therein thereupon accordingly moreover further hereby".split()
)
HAVE_BE = frozenset(
    "have has had hath hast hadst having haue hath hauing be been being am is are art was were "
    "wast wert bin ben become became get got 's".split()
)
NON_VERBS = frozenset(
    "be have has had being been not never also all both the a an his her their my thy our your "
    "its this that these those every no some any he she they we i ye thou it you me him us them "
    "thee there here so then thus therefore yet still even now once ever always only well much "
    "more most very too again indeed surely truly verily certainly perhaps likewise rather soon "
    "first in on at by to of for from with without into unto upon up down out over under "
    "through before after about against among between and or but nor if as than when while "
    "whom who which what where why how whose one two three four five six seven ten hundred "
    "thousand none nothing something everything anything man men god lord however often next "
    "anon neuer sometimes always also do".split()
)
NOT_ED = frozenset(
    "seed speed deed creed steed weed reed bleed breed feed heed need indeed proceed exceed "
    "succeed red bed shed wed hundred kindred naked wicked sacred beloved shred sled fled led "
    "bred sped".split()
)
STRONG = frozenset(
    "came went saw spake spoke took gave knew began ran rose arose fell ate drank sang wrote "
    "smote slew drove rode grew threw flew drew chose forsook shook bare bore tare tore sware "
    "swore wore brake broke stole forgave became overcame blew strove strode sank sprang swam "
    "bade forbade gat clave crew awoke gaue tooke toke sawe wente knewe beganne ranne cam".split()
)
AMBIG = frozenset(
    "said made found heard brought sought taught thought told sold held stood understood "
    "withstood led fed fled felt kept slept wept left met sent spent built lost sat laid paid "
    "fought caught bought dwelt lent bent wrought beheld hid bound sayd sayde saide herd".split()
)
THOU = frozenset(
    {w + "est" for w in STRONG | AMBIG} | {w + "st" for w in STRONG | AMBIG if w.endswith("e")}
) | frozenset({"saidst", "madest", "camest", "wentest", "sawest", "gavest", "tookest"})
LEVELED = (
    "spake came went took gave ate bare brake began ran rose arose fell drank sang wrote smote "
    "slew drove rode grew knew saw chose forsook shook sware swore tore wore broke spoke stole "
    "forgave overcame did"
)

# "cause" / "command" as nouns: not counted after these words (checked on the token before).
DET_NOT = frozenset(
    "the a his her their our my thy your this that no good just its same own what which whose "
    "great first any every".split()
)
_FIN = r"(?P<fin>that)\s+(?:[a-z']+,?\s+){1,4}?(?:should|shall|might|may|would|will|could|can|"
_FIN += r"must|shouldst|shalt|mightest)\b"
_INF = r"(?P<inf>to)\s+(?!the\b|a\b|an\b|his\b|their\b|them\b|him\b|me\b|us\b)[a-z]+"
_GAP = r"(?:(?!that\b|to\b)[a-z']+,?\s+)"
CAUSE = re.compile(r"\bcaus(?:e|es|ed|eth|est|edst|ing)\b,?\s+")
COMMAND = re.compile(r"\bcommand(?:s|ed|eth|est|edst|ing)?\b,?\s+")
FIN_AT = re.compile(_GAP + r"{0,4}" + _FIN)
INF_AT = re.compile(_GAP + r"{1,4}" + _INF)
PATTERNS = {
    "more_part": re.compile(r"\b(?:the|a)\s+more\s+parts?\b"),
    "if_it_so_be": re.compile(r"\bif\s+it\s+so\s+be\b"),
    "impersonal": re.compile(
        r"\bit\s+(?:supposeth|sufficeth|repenteth|grieveth|pleaseth|irketh|behoveth|behooveth|"
        r"listeth|liketh|yearneth)\s+(?:me|him|us|them|thee|her|you)\b"
    ),
    "plural_was": re.compile(r"\b(?:they|we|ye)\s+was\b"),
    "leveled": re.compile(
        r"\b(?:have|has|had|hath|hast|hadst|having)\s+(?:not\s+|never\s+|also\s+|all\s+)?"
        r"(?:" + LEVELED.replace(" ", "|") + r")\b"
    ),
}
PERSONAL = re.compile(
    r"\b(?:man|men|people|those|person|persons|woman|women|child|children|brethren|brother|"
    r"brothers|king|kings|son|sons|daughter|daughters|father|fathers|servant|servants|prophet|"
    r"prophets|priest|priests|disciples|he|they|them|friends|friend|enemies|enemy|soldiers|wife|"
    r"wives|mother|mothers|angel|angels|people's)\s+(which|who|whom|that)\b"
)
# Feature name -> how it is read for "at or above the Book of Mormon" (all: higher = earlier).
FEATURES = ("did_rate", "did_per10k", "more_part", "cause_finite", "command_finite", "leveled",
            "plural_was", "personal_which", "if_it_so_be", "impersonal")  # fmt: skip


# ----------------------------------------------------------------------------- the extractors


def tokens(text: str) -> list[str]:
    return TOKEN.findall(text.lower().replace("’", "'").replace("ſ", "s"))


def _stems(w: str) -> list[str]:
    if w.endswith("edst"):
        w = w[:-2]
    if w.endswith("'d"):
        b = w[:-2]
        return [b, b + "e"]
    if not w.endswith("ed") or len(w) < 5:
        return []
    got = [w[:-1], w[:-2]]
    if w.endswith("ied"):
        got.append(w[:-3] + "y")
    if len(w) > 5 and w[-3] == w[-4]:
        got.append(w[:-3])
    return got


def _back(toks: list[str], i: int) -> str:
    """The word before position ``i``, skipping up to two adverbs or negatives."""
    j, skipped = i - 1, 0
    while j >= 0 and skipped < 2 and (toks[j] in ADVERBS or toks[j] in NEG):
        j, skipped = j - 1, skipped + 1
    return toks[j] if j >= 0 else "."


def _question(toks: list[str], i: int) -> bool:
    for t in toks[i : i + 80]:
        if t in STOPS:
            return t == "?"
    return False


def did_hits(toks: list[str], lex: frozenset, window: int) -> list[tuple[int, str]]:
    """(position, kind) of every periphrastic did; kind adjacent / adverbial / subject /
    neither (did after neither, nor, never, not: counted apart, not in the rate)."""
    hits = []
    n = len(toks)
    for i in [k for k, t in enumerate(toks) if t in DID]:
        nxt = toks[i + 1] if i + 1 < n else "."
        prev = toks[i - 1] if i else "."
        if nxt in NEG:
            continue
        j, kind = i + 1, "adjacent"
        if nxt in PRONOUNS:
            if prev in STOPS or prev in WH:
                continue
            j, kind = i + 2, "subject"
        elif nxt in DETS and nxt not in ("all",) and prev in INV_TRIGGER:
            k = i + 2
            while k < min(n, i + 4) and toks[k] not in lex and toks[k] not in STOPS:
                k += 1
            if k < n and toks[k] in lex and k > i + 2:
                j, kind = k, "subject"
        stop = i + 1 + window
        while j < min(n, stop) and (toks[j] in ADVERBS or toks[j].endswith("ly")):
            if toks[j] not in lex:
                kind = "adverbial" if kind == "adjacent" else kind
            j += 1
        if j >= n or j > stop or toks[j] in NEG or toks[j] not in lex:
            continue
        if _question(toks, i):
            continue
        hits.append((i, "neither" if prev in NEG_HEAD else kind))
    return hits


def past_count(toks: list[str], lex: frozenset) -> tuple[int, int]:
    """(simple past tokens, of which "came to pass")."""
    past = ctp = 0
    cand = STRONG | THOU | AMBIG
    for i in [k for k, t in enumerate(toks) if t in cand or t.endswith(("ed", "'d", "edst"))]:
        t = toks[i]
        if t in STRONG or t in THOU:
            pass
        elif t in AMBIG:
            pass
        elif (t.endswith("ed") or t.endswith("'d") or t.endswith("edst")) and t not in NOT_ED:
            if t in lex or not any(s in lex for s in _stems(t)):
                continue
        else:
            continue
        b = _back(toks, i)
        if b in HAVE_BE or b in DETS or b in MODALS:
            continue
        past += 1
        if t == "came" and toks[i + 1 : i + 3] == ["to", "pass"]:
            ctp += 1
    return past, ctp


def _choice(rx: re.Pattern, text: str) -> tuple[int, int]:
    fin = inf = 0
    for m in rx.finditer(text):
        before = text[max(0, m.start() - 12) : m.start()]
        if before.endswith(" ") and before[:-1].rsplit(" ", 1)[-1] in DET_NOT:
            continue
        f, g = FIN_AT.match(text, m.end()), INF_AT.match(text, m.end())
        if f and (not g or f.start("fin") < g.start("inf")):
            fin += 1
        elif g:
            inf += 1
    return fin, inf


def measure(text: str, lex: frozenset, window: int) -> dict:
    """Raw counts of every feature for one text (no rates, no text)."""
    toks = tokens(text)
    words = sum(1 for t in toks if t not in STOPS)
    kinds = Counter(k for _, k in did_hits(toks, lex, window))
    past, ctp = past_count(toks, lex)
    flat = " ".join(t for t in toks if t not in STOPS)
    flat_punct = " ".join(toks)
    res = {"words": words, "past": past, "came_to_pass": ctp}
    for k in ("adjacent", "adverbial", "subject", "neither"):
        res["did_" + k] = kinds.get(k, 0)
    for name, rx in PATTERNS.items():
        res[name] = len(rx.findall(flat))
    res["cause_fin"], res["cause_inf"] = _choice(CAUSE, flat_punct)
    res["cmd_fin"], res["cmd_inf"] = _choice(COMMAND, flat_punct)
    rel = Counter(m.group(1) for m in PERSONAL.finditer(flat_punct))
    res["rel_which"], res["rel_other"] = rel["which"], rel["who"] + rel["whom"] + rel["that"]
    return res


def did_n(c: dict) -> int:
    return c["did_adjacent"] + c["did_adverbial"] + c["did_subject"]


def rates(c: dict, min_past: int = 0, drop_ctp: bool = False) -> dict:
    """Rates from raw counts; None where a share has no frame or too few past contexts."""
    w = max(c["words"], 1)
    d = did_n(c)
    past = c["past"] - (c["came_to_pass"] if drop_ctp else 0)

    def share(a: int, b: int) -> float | None:
        return round(a / (a + b), 4) if a + b else None

    return {
        "did_rate": round(d / (d + past), 4) if d + past >= max(min_past, 1) else None,
        "did_per10k": round(1e4 * d / w, 3),
        "more_part": round(1e4 * c["more_part"] / w, 3),
        "cause_finite": share(c["cause_fin"], c["cause_inf"]),
        "command_finite": share(c["cmd_fin"], c["cmd_inf"]),
        "leveled": round(1e4 * c["leveled"] / w, 3),
        "plural_was": round(1e4 * c["plural_was"] / w, 3),
        "personal_which": share(c["rel_which"], c["rel_other"]),
        "if_it_so_be": round(1e4 * c["if_it_so_be"] / w, 3),
        "impersonal": round(1e4 * c["impersonal"] / w, 3),
    }


# ----------------------------------------------------------------------------- texts


def kjv_text() -> str:
    return "\n".join(json.loads(line)["text"] for line in KJV.read_text().splitlines())


def bom_rows(drop_quotes: bool = False) -> list[dict]:
    """Body paragraphs of the 1830 text (book, chapter, 1830 page, text), in order."""
    labels = {
        r["seq"]: r for r in map(json.loads, LABELS.read_text().splitlines()) if r["kind"] == "body"
    }
    keep = []
    for r in map(json.loads, EDITION.read_text().splitlines()):
        lab = labels.get(r["seq"])
        if lab is None or r.get("kind") != "body":
            continue
        if drop_quotes and (r["book"], lab["chapter_1830"]) in QUOTED:
            continue
        keep.append(r)
    return keep


def bom_text(drop_quotes: bool = False) -> str:
    return "\n".join(r["text"] for r in bom_rows(drop_quotes))


def _jsonl_text(path: Path) -> str:
    return "\n".join(json.loads(line).get("text") or "" for line in path.read_text().splitlines())


def library_rows(cfg: dict) -> list[dict]:
    e = cfg["lab"]["emode"]
    t = registry.load()
    keep = pc.and_(
        pc.and_(pc.equal(t["kind"], "work"), pc.equal(t["has_text"], True)),
        pc.equal(t["dup_keeper"], True),
    )
    cols = ["work_id", "source", "year", "words", "genre", "sealed", "ocr_excluded"]
    return [
        r
        for r in t.filter(keep).select(cols).to_pylist()
        if not r["sealed"]
        and not r["ocr_excluded"]
        and r["year"]
        and e["year_min"] <= r["year"] <= e["year_max"]
        and (r["words"] or 0) >= e["min_words"]
    ]


def load_lexicon() -> frozenset:
    return frozenset(json.loads(LEXICON.read_text())["verbs"])


def _inflected(w: str, after: Counter, n: int) -> bool:
    """An -ing, -ed, -'d or -ly form of a word that is itself seen as a verb (going, called),
    or an -ly adverb; "bring", "exceed", "multiply" are kept (first version dropped them)."""
    if w.endswith("'d"):
        return True
    if w.endswith("ing"):
        stems = (w[:-3], w[:-3] + "e", w[:-4])
    elif w.endswith("ed"):
        stems = (w[:-2], w[:-1], w[:-3])
    else:
        return w.endswith("ly") and w not in LY_VERBS
    return any(after[s] >= n for s in stems if len(s) > 2 or s in ("go", "do", "be"))


LY_VERBS = frozenset(
    "multiply reply apply supply fly rely ally comply imply sally rally dally tally bully".split()
)


def build_lexicon(cfg: dict) -> dict:
    """Words seen after a modal at least ``lexicon_min`` times and in at least
    ``lexicon_share`` of all their uses (King James + a library sample; no Book of Mormon)."""
    e = cfg["lab"]["emode"]
    rows = library_rows(cfg)
    random.Random(e["seed"]).shuffle(rows)
    rows = rows[: e["lexicon_sample"]]
    cat = door.catalog({r["work_id"] for r in rows})
    after: Counter = Counter()
    total: Counter = Counter()
    read = 0

    def add(text: str) -> None:
        toks = tokens(text)
        total.update(toks)
        after.update(b for a, b in zip(toks, toks[1:], strict=False) if a in MODALS)

    add(kjv_text())
    for r in rows:
        try:
            add(door.text_of({**cat[r["work_id"]], **r}))
            read += 1
        except (OSError, KeyError):
            continue
    verbs = sorted(
        w
        for w, n in after.items()
        if n >= e["lexicon_min"]
        and n >= e["lexicon_share"] * total[w]
        and (len(w) > 2 or w == "go")
        and w not in NON_VERBS
        and w not in MODALS
        and w not in DID
        and not _inflected(w, after, e["lexicon_min"])
    )
    res = {"works_read": read, "verbs": verbs, "seed": e["seed"], "min": e["lexicon_min"]}
    out(LEXICON).write_text(json.dumps(res) + "\n")
    return res


# ----------------------------------------------------------------------------- the library pass


def _one(job: tuple[dict, frozenset, int]) -> dict:
    row, lex, window = job
    base = {"work_id": row["work_id"], "year": row["year"], "source": row["source"]}
    try:
        text = door.text_of(row)
    except (OSError, KeyError) as exc:
        return {**base, "status": "not_attempted", "reason": type(exc).__name__}
    return {**base, "status": "ok", **measure(text, lex, window)}


def _part(job: tuple[int, list[dict], int]) -> int:
    idx, rows, window = job
    lex = load_lexicon()
    final = WORK / f"part_{idx:04d}.jsonl"
    if final.exists():
        return 0
    lines = [json.dumps(_one((r, lex, window))) for r in rows]
    tmp = WORK / f"part_{idx:04d}.tmp"
    out(tmp).write_text("\n".join(lines) + "\n")
    tmp.rename(final)
    return len(rows)


def library_pass(cfg: dict) -> int:
    e = cfg["lab"]["emode"]
    rows = sorted(library_rows(cfg), key=lambda r: r["work_id"])
    # Shuffled by seed, so that the parts finished at any moment are a random sample.
    random.Random(e["seed"]).shuffle(rows)
    cat = door.catalog({r["work_id"] for r in rows})
    rows = [{**cat[r["work_id"]], **r} for r in rows if r["work_id"] in cat]
    size = e["part_size"]
    jobs = [
        (i // size, rows[i : i + size], e["did_window"])
        for i in range(0, len(rows), size)
        if not (WORK / f"part_{i // size:04d}.jsonl").exists()
    ]
    print(f"{len(rows):,} works in {-(-len(rows) // size)} parts; {len(jobs)} to do", flush=True)
    t0, done = time.time(), 0
    with ProcessPoolExecutor(e["workers"]) as ex:
        for n in ex.map(_part, jobs):
            done += 1
            print(f"  part {done}/{len(jobs)} ({n} works) {time.time() - t0:.0f}s", flush=True)
    return 0


def read_parts() -> list[dict]:
    got = []
    for p in sorted(WORK.glob("part_*.jsonl")):
        got += [json.loads(line) for line in p.read_text().splitlines() if line]
    return got


# ----------------------------------------------------------------------------- known answers


def auc(pos: list[float], neg: list[float]) -> float | None:
    if not pos or not neg:
        return None
    wins = sum((p > q) + 0.5 * (p == q) for p in pos for q in neg)
    return round(wins / (len(pos) * len(neg)), 4)


def pct_ranks(values: list[float | None]) -> list[float | None]:
    have = sorted(v for v in values if v is not None)
    if not have:
        return [None] * len(values)
    import bisect

    return [
        None
        if v is None
        else (bisect.bisect_left(have, v) + bisect.bisect_right(have, v)) / (2 * len(have))
        for v in values
    ]


def profile(rate_rows: list[dict]) -> list[float | None]:
    cols = {f: pct_ranks([r[f] for r in rate_rows]) for f in FEATURES}
    got = []
    for i in range(len(rate_rows)):
        xs = [cols[f][i] for f in FEATURES if cols[f][i] is not None]
        got.append(sum(xs) / len(xs) if xs else None)
    return got


def dated_sample(cfg: dict) -> tuple[list[dict], list[dict]]:
    e = cfg["lab"]["emode"]
    rows = library_rows(cfg)
    lo, hi = e["early_years"]
    early = [r for r in rows if r["source"] == "tcp" and lo <= r["year"] <= hi]
    lo, hi = e["late_years"]
    late = [r for r in rows if lo <= r["year"] <= hi]
    rng = random.Random(e["seed"])
    early, late = rng.sample(early, e["auc_sample"]), rng.sample(late, e["auc_sample"])
    cat = door.catalog({r["work_id"] for r in early + late})
    return [{**cat[r["work_id"]], **r} for r in early], [{**cat[r["work_id"]], **r} for r in late]


def check(cfg: dict) -> dict:
    """Known answers (b) and (c, drawing the hits). (a) needs the Book of Mormon: see ``run``."""
    e = cfg["lab"]["emode"]
    lex = load_lexicon()
    early, late = dated_sample(cfg)
    with ProcessPoolExecutor(e["workers"]) as ex:
        got = list(ex.map(_one, [(r, lex, e["did_window"]) for r in early + late], chunksize=4))
    ok = [g for g in got if g["status"] == "ok"]
    lo = e["early_years"][1]
    rr = [{**rates(g, e["min_past"]), "early": g["year"] <= lo} for g in ok]
    prof = profile(rr)
    res = {"not_attempted": len(got) - len(ok), "early": sum(r["early"] for r in rr)}
    res["late"] = len(rr) - res["early"]
    for f in FEATURES:
        res[f"auc_{f}"] = auc(
            [r[f] for r in rr if r["early"] and r[f] is not None],
            [r[f] for r in rr if not r["early"] and r[f] is not None],
        )
    res["auc_profile"] = auc(
        [p for p, r in zip(prof, rr, strict=True) if r["early"] and p is not None],
        [p for p, r in zip(prof, rr, strict=True) if not r["early"] and p is not None],
    )
    res["passed_b"] = (res["auc_did_rate"] or 0) >= e["auc_bar"] and (res["auc_profile"] or 0) >= e[
        "profile_auc_bar"
    ]
    res["median_did_rate"] = {
        side: _median(
            [r["did_rate"] for r in rr if r["early"] == flag and r["did_rate"] is not None]
        )
        for side, flag in (("early", True), ("late", False))
    }
    res["handcheck_drawn"] = draw_hits(cfg, early + late, lex)
    return res


def _median(xs: list[float]) -> float | None:
    xs = sorted(xs)
    return xs[len(xs) // 2] if xs else None


def draw_hits(cfg: dict, rows: list[dict], lex: frozenset) -> int:
    """60 periphrastic hits from the King James Bible and the dated sample -> private file."""
    e = cfg["lab"]["emode"]
    pool = []
    sources = [("kjv", kjv_text())]
    for r in rows:
        try:
            sources.append((r["work_id"], door.text_of(r)))
        except (OSError, KeyError):
            continue
    for wid, text in sources:
        toks = tokens(text)
        pool += [(wid, toks, i, k) for i, k in did_hits(toks, lex, e["did_window"])]
    picked = random.Random(e["seed"]).sample(pool, min(e["handcheck"], len(pool)))
    lines = ["# Periphrastic did hits drawn for the hand check (private: quotes text)", ""]
    for n, (wid, toks, i, k) in enumerate(picked, 1):
        ctx = (
            " ".join(toks[max(0, i - 12) : i])
            + " ["
            + toks[i]
            + "] "
            + " ".join(toks[i + 1 : i + 10])
        )
        lines.append(f"{n}. `{wid}` ({k}): {ctx}")
    out(CARD / "handcheck_hits.md").write_text("\n".join(lines) + "\n")
    return len(picked)


def precision() -> dict | None:
    """The hand judgments (``handcheck.json`` in the card folder: number -> true/false)."""
    p = CARD / "handcheck.json"
    if not p.exists():
        return None
    marks = json.loads(p.read_text())
    good = sum(1 for v in marks.values() if v)
    return {"read": len(marks), "correct": good, "precision": round(good / max(len(marks), 1), 4)}


# ----------------------------------------------------------------------------- named texts


def js_texts() -> dict[str, str]:
    """Joseph Smith's other texts, by name (private sources; names only leave this function)."""
    got = {}
    for p in sorted(JS.glob("js-*.jsonl")):
        got[p.stem] = _jsonl_text(p)
    by_year: dict[str, list[str]] = {}
    for p in sorted((JS / "later").glob("*.txt")):
        text = p.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"\b(18[23]\d)\b", text[:200])
        by_year.setdefault(m.group(1) if m else "undated", []).append(text)
    for y, parts in by_year.items():
        got[f"revelations-later-{y}"] = "\n".join(parts)
    for d in sorted(DICTATED.iterdir()):
        if (d / "pages.jsonl").exists():
            got[f"dictated-{d.name}"] = _jsonl_text(d / "pages.jsonl")
    letters = [k for k in got if "letter" in k]
    got["js-letters-1829-1833-all"] = "\n".join(got[k] for k in letters)
    return got


def bible_style_texts() -> dict[str, str]:
    got = {}
    for d in sorted(BIBLE_STYLE.iterdir()):
        if (d / "text.txt").exists():
            got[f"bible_style/{d.name}"] = (d / "text.txt").read_text(errors="replace")
    for p in sorted((BIBLE_STYLE / "wordtree_books" / "pseudo_biblical").glob("*.md")):
        if "Book of Mormon" in p.name:
            continue  # the target itself, in another copy
        got[f"wordtree/{p.stem}"] = p.read_text(errors="replace")
    cat = door.catalog(set(ERI))
    for wid in ERI:  # every library copy of Chronicles of Eri (1822) with text
        try:
            got[f"eri/{wid}"] = door.text_of(cat[wid])
        except (OSError, KeyError):
            continue  # not attempted: left out, never a zero
    return got


# Chronicles of Eri (O'Connor 1822), the Bible-style book Carmack grants may exceed the rate: the
# library copies with text (catalog title search, 2026-11-20).
ERI = (
    "institutional_books:32044086799061",
    "institutional_books:32044090306911",
    "internet_archive:chronicleseri00ocogoog",
    "internet_archive:chronicleserior01ocogoog",
)


def translations() -> set[str]:
    """HathiTrust work ids whose catalogue record marks a translation (MARC 041 ind1 = 1)."""
    keys = set()
    for line in MARC.read_text().splitlines():
        r = json.loads(line)
        if any(f["tag"] == "041" and f["ind1"] == "1" for f in r["fields"]):
            keys.add(r["ht_bib_key"])
    ids = set()
    for line in gzip.open(HT_CATALOG, "rt"):
        r = json.loads(line)
        if r["ht_bib_key"] in keys:
            ids.add("hathitrust:" + r["htid"])
    return ids


AUTHOR_YEARS = re.compile(r"\b(1[0-9]{3})\??\s*-\s*(1[0-9]{3})?")
DIED = re.compile(r"\b(?:d\.|died)\s*(1[0-9]{3})")


def pre1700_author(author: str | None, cfg: dict) -> bool:
    """A reprint of an older text, as far as the author string tells (death or birth year)."""
    e = cfg["lab"]["emode"]
    if not author:
        return False
    m = AUTHOR_YEARS.search(author)
    if m:
        born, died = int(m.group(1)), int(m.group(2)) if m.group(2) else None
        if died and died < e["reprint_death_before"]:
            return True
        if born < e["reprint_birth_before"]:
            return True
    d = DIED.search(author)
    return bool(d and int(d.group(1)) < e["reprint_death_before"])


def reprint_judgments() -> dict:
    """My reading of the catalog title and author (not the text) of each work 1700-1830 that
    reaches the Book of Mormon's rate: work id -> {"reprint": bool, "kind": short label}. Kept in
    the card folder; a work not in it is reported as "not judged" and counted as a later text."""
    p = CARD / "reprints.json"
    return json.loads(p.read_text()) if p.exists() else {}


# ----------------------------------------------------------------------------- the run


def run(cfg: dict) -> dict:
    e = cfg["lab"]["emode"]
    lex = load_lexicon()
    w = e["did_window"]
    res: dict = {"settings": e, "lexicon_verbs": len(lex)}
    chk_path = WORK / "check.json"
    chk = json.loads(chk_path.read_text()) if chk_path.exists() else None
    res["known_answer_b"] = chk
    res["known_answer_c"] = precision()
    if not chk or not chk.get("passed_b") or not res["known_answer_c"]:
        res["stopped"] = "known-answer checks (b) or (c) missing or failed; not scored"
        return res
    if res["known_answer_c"]["precision"] < e["precision_bar"]:
        res["stopped"] = "hand-check precision below its bar; the Book of Mormon was not scored"
        return res
    named = {"kjv": measure(kjv_text(), lex, w)}
    named["book_of_mormon"] = measure(bom_text(), lex, w)
    named["book_of_mormon_without_quoted_chapters"] = measure(bom_text(True), lex, w)
    kj, bm = rates(named["kjv"]), rates(named["book_of_mormon"])
    pub = e["published"]
    res["known_answer_a"] = {
        "kjv_did_rate": kj["did_rate"],
        "kjv_published": pub["kjv"],
        "bom_did_rate": bm["did_rate"],
        "bom_published": pub["bom"],
        "kjv_ok": abs(kj["did_rate"] - pub["kjv"]) <= e["kjv_tolerance"],
        "bom_ok": abs(bm["did_rate"] - pub["bom"]) <= e["bom_tolerance"],
        "bom_did_count": did_n(named["book_of_mormon"]),
        "kjv_did_count": did_n(named["kjv"]),
        "without_came_to_pass": {
            "kjv": rates(named["kjv"], drop_ctp=True)["did_rate"],
            "bom": rates(named["book_of_mormon"], drop_ctp=True)["did_rate"],
        },
    }
    a_ok = res["known_answer_a"]["kjv_ok"] and res["known_answer_a"]["bom_ok"]
    res["did_rate_reproduced"] = a_ok
    key = "did_rate" if a_ok else "did_per10k"
    res["verdict_measure"] = key
    for name, text in {**js_texts(), **bible_style_texts()}.items():
        named[name] = measure(text, lex, w)
    res["named"] = {k: {"counts": c, "rates": rates(c, e["min_past"])} for k, c in named.items()}
    res["library"] = library(cfg, rates(named["book_of_mormon"]), key)
    return res


def library(cfg: dict, bom: dict, key: str) -> dict:
    e = cfg["lab"]["emode"]
    rows = read_parts()
    total = len(library_rows(cfg))
    ok = [r for r in rows if r.get("status") == "ok"]
    reg = {r["work_id"]: r for r in library_rows(cfg)}
    cat = door.catalog({r["work_id"] for r in ok})
    trans = translations()
    controls = {json.loads(x)["work_id"] for x in CONTROLS.read_text().splitlines()}
    for r in ok:
        r["rates"] = rates(r, e["min_past"])
        r["genre"] = (reg.get(r["work_id"]) or {}).get("genre")
    res = {
        "works_in_rule_set": total,
        "works_counted": len(ok),
        "not_attempted": len(rows) - len(ok),
        "not_yet_reached": total - len(rows),
        "coverage_by_decade": dict(sorted(Counter(r["year"] // 10 * 10 for r in ok).items())),
    }
    # Where the Book of Mormon falls in each half-century.
    halves = {}
    for lo in range(e["year_min"], e["year_max"] + 1, 50):
        grp = [r for r in ok if lo <= r["year"] < lo + 50]
        halves[f"{lo}-{min(lo + 49, e['year_max'])}"] = {
            f: _place(bom[f], [r["rates"][f] for r in grp]) for f in FEATURES
        }
    res["by_half_century"] = halves
    lo, hi = e["match_years"]
    late = [r for r in ok if lo <= r["year"] <= hi]
    res["match_1780_1830"] = {f: _at_or_above(bom, late, f) for f in FEATURES}
    every = [
        r
        for r in late
        if all(
            r["rates"][f] is not None and r["rates"][f] >= bom[f]
            for f in FEATURES
            if bom[f] is not None and bom[f] > 0
        )
    ]
    res["match_1780_1830"]["all_features"] = {"n": len(every), "ids": [r["work_id"] for r in every]}
    res["match_1780_1830"]["features_at_or_above_histogram"] = dict(
        sorted(
            Counter(
                sum(
                    1
                    for f in FEATURES
                    if bom[f] is not None and r["rates"][f] is not None and r["rates"][f] >= bom[f]
                )
                for r in late
            ).items()
        )
    )
    top = sorted(
        (r for r in late if r["rates"]["did_rate"] is not None),
        key=lambda r: -r["rates"]["did_rate"],
    )[:20]
    res["top20_1780_1830_did_rate"] = [
        {"work_id": r["work_id"], "year": r["year"], "did_rate": r["rates"]["did_rate"],
         "did_per10k": r["rates"]["did_per10k"], "did": did_n(r), "past": r["past"]}
        for r in top
    ]  # fmt: skip
    # Outside everything after 1700?
    lo, hi = e["after_years"]
    after = [r for r in ok if lo <= r["year"] <= hi and r["rates"][key] is not None]
    reach = [r for r in after if r["rates"][key] >= bom[key]]
    rows_out = []
    judged = reprint_judgments()
    for r in sorted(reach, key=lambda r: -r["rates"][key]):
        a = (cat.get(r["work_id"]) or {}).get("author")
        rows_out.append(
            {
                "work_id": r["work_id"],
                "year": r["year"],
                key: r["rates"][key],
                "did": did_n(r),
                "past": r["past"],
                "words": r["words"],
                "genre": r["genre"],
                "pre1700_author": pre1700_author(a, cfg),
                "title_judgment": judged.get(r["work_id"], {}).get("kind", "not judged"),
                "bible_style_list": r["work_id"] in controls,
                "translation_mark": r["work_id"] in trans,
            }  # fmt: skip
        )
    later = [
        x
        for x in rows_out
        if not x["pre1700_author"] and judged.get(x["work_id"], {}).get("reprint") is not True
    ]
    res["after_1700"] = {
        "measure": key,
        "works": len(after),
        "reach_bom": len(rows_out),
        "reach_bom_not_reprint": len(later),
        "by_genre": dict(Counter(x["genre"] for x in later).most_common()),
        "translation_marked": sum(x["translation_mark"] for x in later),
        "works_reaching": rows_out[:200],
    }
    res["after_1700"]["outside_everything_after_1700"] = len(later) == 0
    if key == "did_rate":  # the per-10,000 count beside it
        p10 = [
            r for r in ok if lo <= r["year"] <= hi and r["rates"]["did_per10k"] >= bom["did_per10k"]
        ]
        res["after_1700"]["reach_bom_per10k"] = len(p10)
    # Controls inside the library: the study's Bible-style list, translations, sermons.
    groups = {
        "bible_style_list": [r for r in ok if r["work_id"] in controls],
        "translation_marked_1780_1830": [r for r in late if r["work_id"] in trans],
        "sermons_1780_1830": [r for r in late if (r["genre"] or "").startswith("sermon")],
    }
    res["groups"] = {
        g: {
            "n": len(rs),
            **{f: _place(bom[f], [r["rates"][f] for r in rs]) for f in FEATURES},
            "at_or_above_did_rate": [
                r["work_id"] for r in rs if (r["rates"]["did_rate"] or 0) >= (bom["did_rate"] or 9)
            ],
        }
        for g, rs in groups.items()
    }  # fmt: skip
    res["groups"]["bible_style_list"]["works"] = [
        {"work_id": r["work_id"], "year": r["year"], **{f: r["rates"][f] for f in FEATURES[:2]}}
        for r in groups["bible_style_list"]
    ]
    return res


def _place(target: float | None, values: list[float | None]) -> dict:
    vs = [v for v in values if v is not None]
    if target is None or not vs:
        return {"n": len(vs), "at_or_above": None, "percentile": None}
    above = sum(1 for v in vs if v >= target)
    return {
        "n": len(vs),
        "at_or_above": above,
        "percentile": round(100 * sum(1 for v in vs if v < target) / len(vs), 2),
        "median": _median(vs),
    }


def _at_or_above(bom: dict, rows: list[dict], f: str) -> dict:
    vs = [r for r in rows if r["rates"][f] is not None]
    if bom[f] is None:
        return {"with_data": len(vs), "at_or_above": None}
    hit = [r for r in vs if r["rates"][f] >= bom[f]]
    return {"bom": bom[f], "with_data": len(vs), "at_or_above": len(hit)}


# ----------------------------------------------------------------------------- kinds of "did"
# BOM-119 follow-up (2026-12-04). A word count cannot tell kinds of "did" apart; this asks a model
# which kind each counted "did" is (simulated judging, lab.judge), after a known-answer check. The
# card is data/private/lab/owner/2026-12-04-did-kinds/card.md; settings lab.emode.did_kinds.

KINDS_CARD = NOTES / "owner" / "2026-12-04-did-kinds"
KINDS = {
    1: "narrative",
    2: "emphatic",
    3: "legal",
    4: "verse",
    5: "question_negation",
    6: "not_did_verb",
}
KIND_PROMPT = """You are classifying uses of the word "did" in English texts printed between 1500 \
and 1830. Each passage below has one "did" marked like this: ⟦did⟧. Decide which kind that marked \
"did" is. Use these kinds. When more than one could apply, take the FIRST that fits in this order: \
6, 5, 3, 4, 2, 1.

6 = NOT A "DID + VERB" PAST TENSE. The marked "did" is a main verb ("did evil", "did honour to \
them", "did as he pleased", "did it"), or the passage is too garbled to tell.
5 = QUESTION OR NEGATION. The marked "did" is in a question ("did he go?", "why did they come?") \
or goes with a negative ("did not go", "nor did they go", "neither did he", "never did she speak").
3 = LEGAL OR FORMULAIC. The fixed "did" of a formal charge, indictment, deposition, deed, \
resolution or proclamation: "that the said Warren Hastings did corruptly receive", "did then and \
there assault".
4 = VERSE. The passage is verse (a poem, hymn, psalm or ballad, with metre and usually rhyme), \
and "did" fills out the metre or puts the verb at the rhyme: "the angels did sing". Line breaks \
alone do not make verse: these are scans of printed pages, and prose is broken into lines too. \
Judge by metre and rhyme.
2 = EMPHATIC OR CONTRASTIVE. "Did" carries stress: it insists that something really happened, \
against a doubt, a denial or an expectation, or sets it against what came before: "I did tell him \
(whatever you say)", "though they warned him, he did go". A modern writer would keep "did" here \
and stress it.
1 = PLAIN NARRATIVE. "Did" + verb simply tells what happened, as "went" or "preached" would, \
with no stress on "did": "and they did go forth", "he did preach unto them", "then did the elders \
assemble". A modern writer would use the simple past ("went", "preached").

Answer with one line per passage and nothing else, in the form
<passage number>: <kind number>

Passages:
"""
_KIND_LINE = re.compile(r"^\s*\[?(\d{1,2})\]?\s*[:.)=-]\s*\[?([1-6])\b", re.M)


def load_named(spec: str) -> str:
    """A text by its config name: bom, kjv, bible_style/<dir>, wordtree/<stem>, library/<work
    id>, js/<stem>."""
    if spec == "bom":
        return bom_text()
    if spec == "kjv":
        return kjv_text()
    kind, _, name = spec.partition("/")
    if kind == "bible_style":
        return (BIBLE_STYLE / name / "text.txt").read_text(errors="replace")
    if kind == "wordtree":
        return (BIBLE_STYLE / "wordtree_books" / "pseudo_biblical" / f"{name}.md").read_text(
            errors="replace"
        )
    if kind == "library":
        return door.text_of(door.catalog({name})[name])
    if kind == "js":
        return _jsonl_text(JS / f"{name}.jsonl")
    raise ValueError(spec)


def did_passages(text: str, lex: frozenset, window: int, before: int, after: int) -> list[dict]:
    """Every counted "did" (not the "neither" kind, which is not in the rate): its character
    offset, rule kind, and the passage around it as scanned, the "did" marked ⟦did⟧."""
    norm = text.lower().replace("’", "'").replace("ſ", "s")
    shown = text if len(norm) == len(text) else norm
    spans = [m.span() for m in TOKEN.finditer(norm)]
    toks = [norm[a:b] for a, b in spans]
    got = []
    for i, kind in did_hits(toks, lex, window):
        if kind == "neither":
            continue
        a, b = spans[max(0, i - before)][0], spans[min(len(spans) - 1, i + after)][1]
        s, e = spans[i]
        ctx = shown[a:s] + "⟦" + shown[s:e] + "⟧" + shown[e:b]
        ctx = re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", ctx)).strip()
        got.append({"offset": s, "rule_kind": kind, "ctx": ctx})
    return got


def kinds_texts(cfg: dict) -> dict[str, str]:
    """Text key -> source spec: the named texts and the later works of result.json."""
    k = cfg["lab"]["emode"]["did_kinds"]
    res = json.loads((OUT / "result.json").read_text())
    got = dict(k["texts"])
    for w in res["library"]["after_1700"]["works_reaching"]:
        if w["title_judgment"].startswith(k["later_prefix"]):
            got[w["work_id"]] = f"library/{w['work_id']}"
    return got


def _batches(items: list[dict], size: int, prefix: str, seed: str) -> list[dict]:
    items = list(items)
    random.Random(seed).shuffle(items)
    jobs = []
    for n in range(0, len(items), size):
        chunk = items[n : n + size]
        body = "\n\n".join(f"[{j}]\n{it['ctx']}" for j, it in enumerate(chunk, 1))
        jobs.append(
            {
                "id": f"{prefix}-b{n // size + 1:03d}",
                "prompt": KIND_PROMPT + body,
                "items": [it["item"] for it in chunk],
            }
        )
    return jobs


def kinds_items(cfg: dict) -> list[dict]:
    """The seeded sample of counted "did" passages (private: quotes text)."""
    e = cfg["lab"]["emode"]
    k = e["did_kinds"]
    lex = load_lexicon()
    items = []
    for key, spec in kinds_texts(cfg).items():
        ps = did_passages(load_named(spec), lex, e["did_window"], k["before"], k["after"])
        n = k["per_text_more"] if key in k["more"] else k["per_text"]
        pick = sorted(random.Random(f"{k['seed']}:{key}").sample(range(len(ps)), min(n, len(ps))))
        items += [
            {"item": f"{key}@{ps[j]['offset']}", "text": key, "hits": len(ps), **ps[j]}
            for j in pick
        ]
    return items


def parse_kinds(reply: str, n: int) -> dict[int, int]:
    """Passage number -> kind, for the lines that give exactly one kind 1-6; a number given two
    different kinds, or out of range, is left out (unreadable)."""
    seen: dict[int, set[int]] = {}
    for num, kind in _KIND_LINE.findall(reply):
        if 1 <= int(num) <= n:
            seen.setdefault(int(num), set()).add(int(kind))
    return {num: next(iter(ks)) for num, ks in seen.items() if len(ks) == 1}


def kinds_labels(jobs_path: Path, answers_path: Path) -> tuple[dict[str, int], int]:
    """Item -> kind from every answered batch (first readable answer wins); and the number of
    passage answers that were unreadable (each logged to logs/lab)."""
    if not answers_path.exists():
        return {}, 0
    jobs = {j["id"]: j for j in map(json.loads, jobs_path.read_text().splitlines()) if j}
    labels: dict[str, int] = {}
    bad = 0
    for line in answers_path.read_text().splitlines():
        if not line.strip():
            continue
        a = json.loads(line)
        items = jobs[a["id"]]["items"]
        got = parse_kinds(a["reply"], len(items))
        for j, item in enumerate(items, 1):
            if j in got:
                labels.setdefault(item, got[j])
            else:
                bad += 1
        if len(got) < len(items):
            with out(Path("logs/lab/did_kinds_unreadable.jsonl")).open("a") as fh:
                fh.write(json.dumps({"id": a["id"], "reply": a["reply"]}) + "\n")
    return labels, bad


def did_kinds_jobs(cfg: dict) -> dict:
    """Known-answer and main questions; on a rerun, re-ask questions for passages whose answer
    was unreadable (new batch ids, so lab.judge asks them)."""
    k = cfg["lab"]["emode"]["did_kinds"]
    items_path = KINDS_CARD / "items.jsonl"
    known = [
        {**r, "item": r["id"], "ctx": r["text"]}
        for r in map(json.loads, (KINDS_CARD / "known.jsonl").read_text().splitlines())
    ]
    if not items_path.exists():
        items = kinds_items(cfg)
        out(items_path).write_text("".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items))
    items = [json.loads(x) for x in items_path.read_text().splitlines() if x]
    res = {"known": len(known), "items": len(items)}
    for part, pool in (("known", known), ("main", items)):
        jp, ap = KINDS_CARD / f"jobs_{part}.jsonl", KINDS_CARD / f"answers_{part}.jsonl"
        if not jp.exists():
            jobs = _batches(pool, k["batch"], part, f"{k['seed']}:{part}")
            out(jp).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in jobs))
            res[f"{part}_jobs"] = len(jobs)
            continue
        labels, _ = kinds_labels(jp, ap)
        jobs = [json.loads(x) for x in jp.read_text().splitlines() if x]
        done = (
            {json.loads(x)["id"] for x in ap.read_text().splitlines() if x}
            if ap.exists()
            else set()
        )
        asked = {j["id"] for j in jobs}
        if not asked <= done:
            res[f"{part}_open"] = len(asked - done)
            continue  # answer what is open first
        rounds = sum(1 for j in jobs if j["id"].endswith("-b001")) - 1
        left = [it for it in pool if it["item"] not in labels]
        if left and rounds < k["reask_rounds"]:
            new = _batches(
                left, k["batch"], f"{part}-reask{rounds + 1}", f"{k['seed']}:{part}:{rounds}"
            )
            with out(jp).open("a") as fh:
                fh.writelines(json.dumps(j, ensure_ascii=False) + "\n" for j in new)
            res[f"{part}_reask"] = len(left)
    return res


def wilson(k: int, n: int, z: float) -> list[float] | None:
    if n == 0:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5 / d
    return [round(max(0.0, c - h), 4), round(min(1.0, c + h), 4)]


def known_check(cfg: dict) -> dict:
    k = cfg["lab"]["emode"]["did_kinds"]
    want = {
        r["id"]: r["kind"]
        for r in map(json.loads, (KINDS_CARD / "known.jsonl").read_text().splitlines())
    }
    labels, bad = kinds_labels(KINDS_CARD / "jobs_known.jsonl", KINDS_CARD / "answers_known.jsonl")
    per = {}
    for kind in KINDS:
        ids = [i for i, w in want.items() if w == kind]
        right = sum(labels.get(i) == kind for i in ids)
        per[KINDS[kind]] = {
            "n": len(ids),
            "right": right,
            "answered": sum(i in labels for i in ids),
            "passed": right >= k["known_kind_bar"] * len(ids) - 1e-9,
        }
    right = sum(labels.get(i) == w for i, w in want.items())
    confusion = Counter(
        f"{KINDS[w]}->{KINDS.get(labels.get(i), 'unread')}"
        for i, w in want.items()
        if labels.get(i) != w
    )
    return {
        "n": len(want),
        "answered": len(labels),
        "unreadable_answers": bad,
        "right": right,
        "share": round(right / len(want), 4),
        "per_kind": per,
        "errors": dict(confusion),
        "passed": right >= k["known_bar"] * len(want) and all(p["passed"] for p in per.values()),
    }


def did_kinds_score(cfg: dict) -> dict:
    e = cfg["lab"]["emode"]
    k = e["did_kinds"]
    z = k["ci_z"]
    res: dict = {
        "settings": k,
        "judging": "simulated judging by an AI model (lab.judge)",
        "model": k["model"],
        "known_answer": known_check(cfg),
    }
    if not res["known_answer"]["passed"]:
        res["stopped"] = "known-answer check not passed; nothing scored"
        return res
    items = [json.loads(x) for x in (KINDS_CARD / "items.jsonl").read_text().splitlines() if x]
    labels, bad = kinds_labels(KINDS_CARD / "jobs_main.jsonl", KINDS_CARD / "answers_main.jsonl")
    res["unreadable_answers_reasked"] = bad
    result = json.loads((OUT / "result.json").read_text())
    named = result["named"]
    later = {w["work_id"]: w for w in result["library"]["after_1700"]["works_reaching"]}
    lex = load_lexicon()
    texts = {}
    for key, spec in kinds_texts(cfg).items():
        c = measure(load_named(spec), lex, e["did_window"])
        did, past = did_n(c), c["past"]
        if key in later:
            ref = {"did": later[key]["did"], "past": later[key]["past"]}
            what = later[key]["title_judgment"]
        else:
            ref_key = {"book_of_mormon": "book_of_mormon", "kjv": "kjv"}.get(key, spec)
            ref_key = ref_key if ref_key in named else spec.replace("library/", "eri/")
            rc = (named.get(ref_key) or {}).get("counts")
            ref = {"did": did_n(rc), "past": rc["past"]} if rc else None
            what = key
        mine = [it for it in items if it["text"] == key]
        got = [labels[it["item"]] for it in mine if it["item"] in labels]
        counts = Counter(got)
        n = len(got)
        rate = did / (did + past) if did + past else None
        share = counts[1] / n if n else None
        ci = wilson(counts[1], n, z)
        texts[key] = {
            "what": what,
            "year": later[key]["year"] if key in later else None,
            "did": did,
            "past": past,
            "did_rate": round(rate, 4) if rate is not None else None,
            "counts_match_result": ref == {"did": did, "past": past} if ref else None,
            "drawn": len(mine),
            "labelled": n,
            "unreadable_left": len(mine) - n,
            "kinds": {KINDS[i]: counts[i] for i in KINDS},
            "share_narrative": round(share, 4) if share is not None else None,
            "share_narrative_ci": ci,
            "narrative_rate": round(share * rate, 4) if share is not None and rate else None,
            "narrative_rate_ci": [round(x * rate, 4) for x in ci] if ci and rate else None,
        }
    res["texts"] = texts
    b, r = texts["book_of_mormon"], texts["eri_vol2"]
    pb, nb, pr, nr = b["share_narrative"], b["labelled"], r["share_narrative"], r["labelled"]
    se = (pb * (1 - pb) / nb + pr * (1 - pr) / nr) ** 0.5
    d = pr - pb
    res["eri_vol2_vs_book"] = {
        "share_narrative_difference": round(d, 4),
        "ci": [round(d - z * se, 4), round(d + z * se, 4)],
        "eri_inside_book_ci": b["share_narrative_ci"][0] <= pr <= b["share_narrative_ci"][1],
        "match_in_kind": b["share_narrative_ci"][0] <= pr <= b["share_narrative_ci"][1]
        and d - z * se <= 0 <= d + z * se,
    }
    res["examples"] = kinds_examples(cfg, items, labels)
    return res


EXAMPLE_TEXTS = {  # open copies only (no Harvard text): text key -> column label
    "book_of_mormon": "Book of Mormon (1830)",
    "eri_vol2": "Chronicles of Eri, vol. 2 (1822)",
    "internet_archive:bim_eighteenth-century_articles-of-charge-of-hi_great-britain-parliamen"
    "_1786_0": "Hastings articles of charge (1786)",
    "internet_archive:divinesongsonmug00fros": "Divine Songs, Muggletonian hymns (1829)",
    "internet_archive:bib_fict_4103226": "Ireland, Ballads in imitation of the antient (1801)",
}


def _quote(ctx: str, words: int) -> str:
    """At most ``words`` words around the marked did, one line."""
    toks = ctx.replace("\n", " / ").split()
    at = next(i for i, t in enumerate(toks) if "⟦" in t)
    lo = max(0, at - words // 2)
    got = toks[lo : lo + words]
    return (
        ("... " if lo else "")
        + " ".join(got).replace("⟦", "**").replace("⟧", "**")
        + (" ..." if lo + words < len(toks) else "")
    )


def _bom_ref(offset: int) -> str:
    pos = 0
    for r in bom_rows():
        if pos + len(r["text"]) >= offset:
            return f"{r['book']}, 1830 p. {r['page_start']}"
        pos += len(r["text"]) + 1
    return "?"


def kinds_examples(cfg: dict, items: list[dict], labels: dict[str, int]) -> list[dict]:
    """Up to three short quotes per kind per example text (in sample order), public-domain open
    copies only, each with the kind the model gave it; a separate examples file, never the
    result. "none found" is a cell with no candidates."""
    w = cfg["lab"]["emode"]["carmack_features"]["example_words"]
    got = []
    for key, label in EXAMPLE_TEXTS.items():
        for kind in (1, 2, 3, 4):
            hits = [it for it in items if it["text"] == key and labels.get(it["item"]) == kind]
            got.append(
                {
                    "text": key,
                    "column": label,
                    "kind": KINDS[kind],
                    "found_in_sample": len(hits),
                    "candidates": [
                        {
                            "quote": _quote(h["ctx"], w),
                            "ref": _bom_ref(h["offset"])
                            if key == "book_of_mormon"
                            else f"{key} @{h['offset']}",
                        }
                        for h in hits[:3]
                    ],
                }
            )
    return got


# ----------------------------------------------------------------------------- Carmack's features
# BOM-119 follow-up (2026-12-04): his published counts beside ours, feature by feature. Figures
# from Carmack, "Is the Book of Mormon a Pseudo-Archaic Text?", Interpreter 28 (2018), page given;
# the did-rate and "if it so be" from Carmack, Interpreter 14 (2015); the 1832 History from
# Interpreter 25 (2017). "pseudo_biblical" is his four texts pooled. A value is a share (0-1) or a
# count; n is his total where he gives one. His Book of Mormon is Skousen's Earliest Text (2009),
# ours the 1830 edition; his King James counts for "lest" include the Apocrypha, ours do not.

CARMACK_2018 = {
    "did_rate": {
        "kjv": (0.017, 30295, "2015 p. 123"),
        "book_of_mormon": (0.202, None, "NOL 566"),
        "js_1832_history": (0.0, 88, "2017"),
    },
    "did_adjacent_rate": {
        "kjv": (0.012, None, 201),
        "book_of_mormon": (0.24, None, 201),
        "leacock": (0.008, None, 201),
        "linning": (0.0, None, 201),
        "snowden_hunt": (0.001, None, 201),
    },
    "did_count": {"snowden": (11, None, 200), "linning": (1, None, 201)},
    "personal_which_his": {
        "kjv": (0.126, None, 196),
        "book_of_mormon": (0.52, None, 196),
        "leacock": (0.078, 77, 196),
        "snowden": (0.0, 200, 196),
        "linning": (0.049, 41, 196),
        "hunt": (0.011, 94, 196),
        "js_1832_history": (0.0, 12, 196),
    },
    "more_part": {
        "kjv": (2, None, 202),
        "book_of_mormon": (26, None, 202),
        "leacock": (0, None, 202),
        "snowden": (0, None, 202),
        "linning": (0, None, 202),
        "hunt": (0, None, 202),
    },
    "had_spake": {
        "kjv": (0, None, 203),
        "book_of_mormon": (12, None, 203),
        "leacock": (0, None, 203),
        "snowden": (0, None, 203),
        "linning": (0, None, 203),
        "hunt": (0, None, 203),
    },
    "th_after_pronoun": {
        "book_of_mormon": (13, None, 206),
        "leacock": (0, None, 206),
        "snowden": (0, None, 206),
        "linning": (0, None, 206),
        "hunt": (0, None, 206),
    },
    "lest_shall": {
        "kjv": (3, None, 191),
        "book_of_mormon": (14, None, 192),
        "leacock": (0, None, 191),
        "snowden": (0, None, 191),
        "linning": (0, None, 191),
        "hunt": (0, None, 191),
    },
    "lest_should": {
        "kjv": (63, None, 190),
        "book_of_mormon": (44, None, 190),
        "leacock": (0, None, 190),
        "snowden": (14, None, 190),
        "linning": (0, None, 190),
        "hunt": (3, None, 191),
    },
    "cause_finite": {
        "kjv": (0.01, 303, 209),
        "book_of_mormon": (0.576, 236, 209),
        "pseudo_biblical": (0.0, 37, 209),
    },
    "command_finite": {
        "kjv": (0.255, 167, 214),
        "book_of_mormon": (0.772, 165, 214),
        "pseudo_biblical": (0.257, 35, 214),
    },
    "desire_finite": {
        "kjv": (0.667, 18, 216),
        "book_of_mormon": (0.931, 58, 216),
        "pseudo_biblical": (0.5, 2, 216),
    },
    "make_finite": {
        "kjv": (0.003, 291, 218),
        "book_of_mormon": (0.556, 9, 218),
        "pseudo_biblical": (0.0, 11, 218),
    },
    "suffer_finite": {
        "kjv": (0.046, 65, 220),
        "book_of_mormon": (0.626, 99, 220),
        "pseudo_biblical": (0.069, 29, 220),
    },
    "desirous_finite": {
        "kjv": (0.0, 3, 224),
        "book_of_mormon": (0.431, 58, 224),
        "pseudo_biblical": (0.0, 3, 224),
    },
    "if_it_so_be": {"book_of_mormon": (39, None, "2015 p. 179")},
    "agentive_of": {
        "kjv": (0.72, None, 188),
        "book_of_mormon": (0.46, None, 188),
        "leacock": (0.0, 10, 189),
        "snowden": (0.07, 43, 189),
        "linning": (0.15, 27, 189),
        "hunt": (0.025, 40, 189),
    },
    "th_plural": {
        "book_of_mormon": (150, None, 206),
        "leacock": (5, None, 205),
        "snowden": (2, None, 205),
        "linning": (0, None, 206),
    },
}
NOT_COUNTED = {
    "agentive_of": "needs the agent judged animate by reading; no rule here",
    "th_plural": "needs the subject of each -th verb found; only the after-pronoun part is counted",
}
HIS_PERSONAL = re.compile(r"\b(?:those|they|them|he|him|man|men|people)\s+(which|who|whom|that)\b")
NARROW = {
    "had_spake": re.compile(r"\bhad\s+spake\b"),
    "th_after_pronoun": re.compile(r"\b(?:they|we|ye|you|i)\s+(?:[a-z]+eth|doth|hath)\b"),
    "more_part_of": re.compile(r"\b(?:the|a)\s+more\s+parts?\s+of\b"),
}
VERB_RX = {
    "desire": re.compile(r"\bdesir(?:e|es|ed|eth|est|edst|ing)\b,?\s+"),
    "suffer": re.compile(r"\bsuffer(?:s|ed|eth|est|edst|ing)?\b,?\s+"),
    "make": re.compile(r"\b(?:make|makes|made|maketh|makest|madest|making)\b,?\s+"),
}
DESIROUS = re.compile(r"\bdesirous\s+(that|to)\b")


def narrow_counts(text: str, cfg: dict) -> dict:
    """Counts by Carmack's narrower definitions where a rule can follow them."""
    w = cfg["lab"]["emode"]["carmack_features"]["lest_window"]
    toks = tokens(text)
    flat = " ".join(t for t in toks if t not in STOPS)
    flat_punct = " ".join(toks)
    res = {name: len(rx.findall(flat)) for name, rx in NARROW.items()}
    lest = Counter(re.findall(rf"\blest\s+(?:[a-z']+\s+){{0,{w}}}?(shall|should)\b", flat))
    res["lest_shall"], res["lest_should"] = lest["shall"], lest["should"]
    rel = Counter(m.group(1) for m in HIS_PERSONAL.finditer(flat_punct))
    res["his_which"], res["his_that"] = rel["which"], rel["that"]
    res["his_who"] = rel["who"] + rel["whom"]
    for verb, rx in VERB_RX.items():
        res[f"{verb}_fin"], res[f"{verb}_inf"] = _choice(rx, flat_punct)
    d = Counter(DESIROUS.findall(flat))
    res["desirous_fin"], res["desirous_inf"] = d["that"], d["to"]
    return res


def _ours(c: dict, nc: dict) -> dict:
    """Our value for each of Carmack's features, as (value, n) from raw counts."""

    def share(a: int, b: int) -> tuple[float | None, int]:
        return (round(a / (a + b), 4) if a + b else None, a + b)

    d = did_n(c)
    past_no_ctp = c["past"] - c["came_to_pass"]
    return {
        "did_rate": share(d, c["past"]),
        "did_rate_without_came_to_pass": share(d, past_no_ctp),
        "did_adjacent_rate": (  # his Table 2 uses his 2015 base: "came to pass" left out
            round(c["did_adjacent"] / (d + past_no_ctp), 4) if d + past_no_ctp else None,
            d + past_no_ctp,
        ),
        "did_adjacent_rate_with_came_to_pass": (
            round(c["did_adjacent"] / (d + c["past"]), 4) if d + c["past"] else None,
            d + c["past"],
        ),
        "did_count": (d, None),
        "personal_which_ours": share(c["rel_which"], c["rel_other"]),
        "personal_which_his": share(nc["his_which"], nc["his_that"] + nc["his_who"]),
        "more_part": (c["more_part"], None),
        "more_part_of": (nc["more_part_of"], None),
        "had_spake": (nc["had_spake"], None),
        "leveled": (c["leveled"], None),
        "th_after_pronoun": (nc["th_after_pronoun"], None),
        "lest_shall": (nc["lest_shall"], None),
        "lest_should": (nc["lest_should"], None),
        "cause_finite": share(c["cause_fin"], c["cause_inf"]),
        "command_finite": share(c["cmd_fin"], c["cmd_inf"]),
        "desire_finite": share(nc["desire_fin"], nc["desire_inf"]),
        "make_finite": share(nc["make_fin"], nc["make_inf"]),
        "suffer_finite": share(nc["suffer_fin"], nc["suffer_inf"]),
        "desirous_finite": share(nc["desirous_fin"], nc["desirous_inf"]),
        "if_it_so_be": (c["if_it_so_be"], None),
        "plural_was": (c["plural_was"], None),
        "impersonal": (c["impersonal"], None),
    }


def _reproduced(pub: float, ours: float | None, kind: str, cfg: dict) -> bool | None:
    f = cfg["lab"]["emode"]["carmack_features"]
    if ours is None:
        return None
    if kind == "share":
        return abs(pub - ours) <= f["share_tolerance"]
    return abs(pub - ours) <= max(f["count_floor"], f["count_tolerance"] * pub)


def carmack_features(cfg: dict) -> dict:
    e = cfg["lab"]["emode"]
    f = e["carmack_features"]
    lex = load_lexicon()
    raw, narrow = {}, {}
    for key, spec in f["texts"].items():
        text = load_named(spec)
        raw[key], narrow[key] = measure(text, lex, e["did_window"]), narrow_counts(text, cfg)
    pb = ("leacock", "snowden", "linning", "hunt")
    for name, keys in (("pseudo_biblical", pb), ("snowden_hunt", ("snowden", "hunt"))):
        raw[name] = {k: sum(raw[t][k] for t in keys) for k in raw["kjv"]}
        narrow[name] = {k: sum(narrow[t][k] for t in keys) for k in narrow["kjv"]}
    ours = {k: _ours(raw[k], narrow[k]) for k in raw}
    result = json.loads((OUT / "result.json").read_text())["named"]
    check = {}
    for key, spec in f["texts"].items():
        ref = result.get(
            {"bom": "book_of_mormon", "kjv": "kjv"}.get(
                spec, spec.split("/", 1)[-1] if spec.startswith("js/") else spec
            )
        )
        check[key] = ref is not None and ref["counts"] == raw[key]
    rows = []
    for feat, pubs in CARMACK_2018.items():
        for text, (value, n, page) in pubs.items():
            kind = (
                "share"
                if isinstance(value, float)
                and (
                    n
                    or "rate" in feat
                    or "finite" in feat
                    or "which" in feat
                    or feat == "agentive_of"
                )
                else "count"
            )
            mine = ours[text].get(feat) if feat not in NOT_COUNTED else None
            row = {
                "feature": feat,
                "text": text,
                "published": value,
                "published_n": n,
                "page": page,
                "kind": kind,
                "ours": mine[0] if mine else None,
                "ours_n": mine[1] if mine else None,
                "reproduced": _reproduced(value, mine[0], kind, cfg) if mine else None,
            }
            if feat in NOT_COUNTED:
                row["not_counted"] = NOT_COUNTED[feat]
            rows.append(row)
    return {
        "settings": f,
        "sources": "Carmack, Interpreter 28 (2018) unless the page says otherwise",
        "counts_match_result_json": check,
        "raw": {k: {**raw[k], **narrow[k]} for k in raw},
        "rows": rows,
        "ours": ours,
        "reproduced": sum(r["reproduced"] is True for r in rows),
        "not_reproduced": sum(r["reproduced"] is False for r in rows),
        "not_counted": sum(r["reproduced"] is None for r in rows),
    }


_THAT_MODAL = r"(?:[a-z']+\s+){0,4}?that\s+(?:[a-z']+\s+){1,4}?(?:should|shall|might|may)\b"
FEATURE_EXAMPLE_RX = {
    "periphrastic did": re.compile(r"\b(?:did|didst)\s+(?!not\b)[a-z]+"),
    "the more part": NARROW["more_part_of"],
    "if it so be": PATTERNS["if_it_so_be"],
    "had spake": NARROW["had_spake"],
    "-th after a pronoun": NARROW["th_after_pronoun"],
    "lest ... shall": re.compile(r"\blest\s+(?:[a-z']+\s+){0,3}?shall\b"),
    "finite after cause": re.compile(r"\bcaus(?:e|ed|eth|ing)\s+" + _THAT_MODAL),
    "finite after command": re.compile(r"\bcommand(?:ed|eth|s)?\s+" + _THAT_MODAL),
    "plural was": PATTERNS["plural_was"],
    "impersonal (it ... me)": PATTERNS["impersonal"],
    "personal which": re.compile(
        r"\b(?:man|men|people|brethren|persons?|women|children|servants|prophets|priests)\s+which\b"
    ),
}


def feature_examples(cfg: dict) -> list[dict]:
    """For each feature, the first case in the Book of Mormon and in each of Carmack's four
    Bible-style books (public-domain texts; short quotes for the write-up, never the result)."""
    f = cfg["lab"]["emode"]["carmack_features"]
    w = f["example_words"]
    lex = load_lexicon()
    got = []
    srcs = {
        "book_of_mormon": None,
        **{k: f["texts"][k] for k in ("leacock", "snowden", "linning", "hunt")},
        "eri_vol2": cfg["lab"]["emode"]["did_kinds"]["texts"]["eri_vol2"],
    }
    for key, spec in srcs.items():
        if key == "book_of_mormon":
            paras = [(f"{r['book']}, 1830 p. {r['page_start']}", r["text"]) for r in bom_rows()]
        else:
            paras = [(f"{spec}", load_named(spec))]
        for feat, rx in FEATURE_EXAMPLE_RX.items():
            hit = None
            for ref, text in paras:
                flat = re.sub(r"\s+", " ", text.replace("’", "'"))
                if feat == "periphrastic did":  # the counter itself, not a looser pattern
                    ps = did_passages(flat, lex, cfg["lab"]["emode"]["did_window"], w // 3, w)
                    if ps:
                        hit = {"ref": ref, "quote": _quote(ps[0]["ctx"], w).replace("**", "")}
                        break
                    continue
                m = rx.search(flat.lower())
                if m:
                    toks = flat.split(" ")
                    at = len(flat[: m.start()].split(" ")) - 1
                    lo = max(0, at - w // 3)
                    quote = " ".join(toks[lo : lo + w])
                    hit = {"ref": ref, "quote": ("... " if lo else "") + quote + " ..."}
                    break
            got.append({"feature": feat, "text": key, **(hit or {"ref": None, "quote": None})})
    return got


# ----------------------------------------------------------------------------- two features read
# BOM-119 follow-up (2026-12-04). Agentive "of" and the "-th" plural cannot be counted by rule:
# candidates are found by rule and a model reads every one (simulated judging, lab.judge), after a
# known-answer check. Card: data/private/lab/owner/2026-12-04-emode-two-features/card.md; settings
# lab.emode.two_features.

TWO_CARD = NOTES / "owner" / "2026-12-04-emode-two-features"
TWO_KINDS = {
    "agent": {1: "agent_animate", 2: "agent_inanimate", 3: "not_agent"},
    "th": {
        1: "plural_noun",
        2: "plural_relative",
        3: "plural_pronoun",
        4: "singular",
        5: "not_verb",
    },
}
TWO_PROMPT = {
    "agent": """You are reading English texts printed between 1600 and 1830. Each passage below \
has one word in "-ed" followed by "of" or "by", marked like this: ⟦commanded of⟧. Decide which \
kind it is.

1 = AGENT, A LIVING BEING. The "-ed" word is a passive participle, and "of" or "by" names who \
did the action, and that doer is a living being: a person or people, God, the Lord, an angel, a \
spirit, a devil, an animal. "Moses was commanded of the Lord", "despised of men", "the city was \
besieged by the armies", "beloved of the people".
2 = AGENT, NOT A LIVING BEING. A passive participle, and "of" or "by" names what did the action, \
but it is a thing, a force or an event: "destroyed by fire", "driven by the wind".
3 = NOT AN AGENT. "Of" or "by" does not name the doer of a passive: "possessed of great riches" \
(owning), "composed of", "accused of murder", "ashamed of", "passed by the house", "walked by \
night", "spoke of", an active verb, a noun, or too garbled to tell.

Answer with one line per passage and nothing else, in the form
<passage number>: <kind number>

Passages:
""",
    "th": """You are reading English texts printed between 1600 and 1830. Each passage below has \
one word ending in "-th" marked like this: ⟦goeth⟧. Find the subject of that marked verb, and \
decide which kind it is.

1 = PLURAL NOUN SUBJECT. The subject is a plural noun phrase: "men drinketh", "the waters \
roareth", "all the nations trembleth"; or nouns joined by "and" that name separate things or \
people ("the rulers and the priests teacheth").
2 = PLURAL RELATIVE. The subject is "that", "which" or "who" standing for something plural: \
"them that sleepeth", "the men which buildeth", "all they that shaketh hands".
3 = PRONOUN NOT HE/SHE/IT. The subject is they, we, ye, you, I or thou, right before the verb or \
earlier in a joined predicate: "they yieldeth", "we knoweth", "they humble themselves and \
believeth", "I have put ... and hath covered".
4 = SINGULAR. The subject is third person singular, the ordinary use: "the Lord knoweth", "he \
that believeth", "every one that asketh". A collective noun ("the people", \
"the wicked", "the host", "the multitude") is singular unless the passage itself treats it \
as plural, with a plural pronoun or plural verb nearby. Count as singular also two abstract \
nouns joined by "and" that read as one idea ("thy wisdom and counsel, which reacheth"), and a \
verb placed before subjects joined by "and" when the nearest one is singular ("so doth the \
prince and his people").
5 = NOT A VERB. The marked word is not a verb ("teeth", "twentieth", a name), or the passage is \
too garbled to tell.

Answer with one line per passage and nothing else, in the form
<passage number>: <kind number>

Passages:
""",
}
_TWO_LINE = re.compile(r"^\s*\[?(\d{1,2})\]?\s*[:.)=-]\s*\[?([1-5])\b", re.M)


def eth_stems(w: str) -> list[str]:
    """Possible base forms of an "-eth" word: believeth -> believe, runneth -> run, denieth ->
    deny, goeth -> go."""
    if not w.endswith("eth") or len(w) < 5:
        return []
    b = w[:-3]
    got = [b, b + "e"]
    if len(b) > 2 and b[-1] == b[-2]:
        got.append(b[:-1])
    if b.endswith("i"):
        got.append(b[:-1] + "y")
    return got


def two_candidates(text: str, lex: frozenset, t: dict) -> dict[str, list[dict]]:
    """Every rule candidate of each feature: offset, the marked words, the passage around it."""
    norm = text.lower().replace("’", "'").replace("ſ", "s")
    shown = text if len(norm) == len(text) else norm
    spans = [m.span() for m in TOKEN.finditer(norm)]
    toks = [norm[a:b] for a, b in spans]
    got: dict[str, list[dict]] = {"agent": [], "th": []}
    skip = set(t["th_not_after"])
    extra = set(t["th_extra"])
    preps = set(t["agent_preps"])
    for i, w in enumerate(toks):
        width = 0
        if (
            i + 1 < len(toks)
            and toks[i + 1] in preps
            and (w.endswith("ed") or w.endswith("'d"))
            and len(w) >= t["agent_min_len"]
        ):
            feat, width = "agent", 1
        elif (w in extra or any(s in lex for s in eth_stems(w))) and (
            not i or toks[i - 1] not in skip
        ):
            feat = "th"
        else:
            continue
        a = spans[max(0, i - t["before"])][0]
        b = spans[min(len(spans) - 1, i + width + t["after"])][1]
        s, e = spans[i][0], spans[i + width][1]
        ctx = shown[a:s] + "⟦" + shown[s:e] + "⟧" + shown[e:b]
        ctx = re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", ctx)).strip()
        got[feat].append(
            {"offset": s, "word": w, "prep": toks[i + 1] if width else None, "ctx": ctx}
        )
    return got


def two_items(cfg: dict) -> list[dict]:
    """Every candidate in every text (private: quotes text)."""
    t = cfg["lab"]["emode"]["two_features"]
    lex = load_lexicon()
    items = []
    for key in t["texts"]:
        spec = cfg["lab"]["emode"]["carmack_features"]["texts"][key]
        for feat, cands in two_candidates(load_named(spec), lex, t).items():
            items += [
                {"item": f"{feat}:{key}@{c['offset']}", "feature": feat, "text": key, **c}
                for c in cands
            ]
    return items


def _two_batches(items: list[dict], size: int, prefix: str, seed: str, feat: str) -> list[dict]:
    items = list(items)
    random.Random(seed).shuffle(items)
    jobs = []
    for n in range(0, len(items), size):
        chunk = items[n : n + size]
        body = "\n\n".join(f"[{j}]\n{it['ctx']}" for j, it in enumerate(chunk, 1))
        jobs.append(
            {
                "id": f"{prefix}-b{n // size + 1:04d}",
                "prompt": TWO_PROMPT[feat] + body,
                "items": [it["item"] for it in chunk],
            }
        )
    return jobs


def parse_two(reply: str, n: int, kinds: int) -> dict[int, int]:
    """Passage number -> kind for lines giving exactly one valid kind; others unreadable."""
    seen: dict[int, set[int]] = {}
    for num, kind in _TWO_LINE.findall(reply):
        if 1 <= int(num) <= n and 1 <= int(kind) <= kinds:
            seen.setdefault(int(num), set()).add(int(kind))
    return {num: next(iter(ks)) for num, ks in seen.items() if len(ks) == 1}


def two_labels(jobs_path: Path, answers_path: Path, feat: str) -> tuple[dict[str, int], int]:
    """Item -> kind from every answered batch (first readable answer wins), and how many passage
    answers were unreadable (each reply logged to logs/lab)."""
    if not answers_path.exists():
        return {}, 0
    jobs = {j["id"]: j for j in map(json.loads, jobs_path.read_text().splitlines()) if j}
    labels: dict[str, int] = {}
    bad = 0
    for line in answers_path.read_text().splitlines():
        if not line.strip():
            continue
        a = json.loads(line)
        if a["id"] not in jobs:
            continue
        items = jobs[a["id"]]["items"]
        got = parse_two(a["reply"], len(items), len(TWO_KINDS[feat]))
        for j, item in enumerate(items, 1):
            if j in got:
                labels.setdefault(item, got[j])
            else:
                bad += 1
        if len(got) < len(items):
            with out(Path("logs/lab/two_features_unreadable.jsonl")).open("a") as fh:
                fh.write(json.dumps({"id": a["id"], "reply": a["reply"]}) + "\n")
    return labels, bad


def _answered(ap: Path) -> set[str]:
    if not ap.exists():
        return set()
    return {json.loads(x)["id"] for x in ap.read_text().splitlines() if x.strip()}


def two_features_jobs(cfg: dict) -> dict:
    """Known-answer and main questions per feature; on a rerun, re-ask passages whose answer was
    unreadable (new batch ids, so lab.judge asks them)."""
    t = cfg["lab"]["emode"]["two_features"]
    items_path = TWO_CARD / "items.jsonl"
    if not items_path.exists():
        items = two_items(cfg)
        out(items_path).write_text("".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items))
    items = [json.loads(x) for x in items_path.read_text().splitlines() if x]
    res: dict = {"items": dict(Counter(f"{i['feature']}:{i['text']}" for i in items))}
    for feat in TWO_KINDS:
        known = [
            {**r, "item": r["id"], "ctx": r["text"]}
            for r in map(json.loads, (TWO_CARD / t["known_files"][feat]).read_text().splitlines())
        ]
        main = [i for i in items if i["feature"] == feat]
        for part, pool in (("known", known), ("main", main)):
            name = f"{part}_{feat}"
            jp, ap = TWO_CARD / f"jobs_{name}.jsonl", TWO_CARD / f"answers_{name}.jsonl"
            if not jp.exists():
                jobs = _two_batches(pool, t["batch"], name, f"{t['seed']}:{name}", feat)
                out(jp).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in jobs))
                res[f"{name}_jobs"] = len(jobs)
                continue
            jobs = [json.loads(x) for x in jp.read_text().splitlines() if x]
            if not {j["id"] for j in jobs} <= _answered(ap):
                res[f"{name}_open"] = len({j["id"] for j in jobs} - _answered(ap))
                continue  # answer what is open first
            labels, _ = two_labels(jp, ap, feat)
            rounds = sum(1 for j in jobs if j["id"].endswith("-b0001")) - 1
            left = [it for it in pool if it["item"] not in labels]
            if left and rounds < t["reask_rounds"]:
                new = _two_batches(
                    left,
                    t["batch"],
                    f"{name}-reask{rounds + 1}",
                    f"{t['seed']}:{name}:{rounds}",
                    feat,
                )
                with out(jp).open("a") as fh:
                    fh.writelines(json.dumps(j, ensure_ascii=False) + "\n" for j in new)
                res[f"{name}_reask"] = len(left)
    return res


def two_known(cfg: dict, feat: str) -> dict:
    t = cfg["lab"]["emode"]["two_features"]
    want = {
        r["id"]: r["kind"]
        for r in map(json.loads, (TWO_CARD / t["known_files"][feat]).read_text().splitlines())
    }
    name = f"known_{feat}"
    labels, bad = two_labels(
        TWO_CARD / f"jobs_{name}.jsonl", TWO_CARD / f"answers_{name}.jsonl", feat
    )
    kinds = TWO_KINDS[feat]
    per = {}
    for k, label in kinds.items():
        ids = [i for i, w in want.items() if w == k]
        right = sum(labels.get(i) == k for i in ids)
        per[label] = {
            "n": len(ids),
            "right": right,
            "passed": right >= t["known_kind_bar"] * len(ids) - 1e-9,
        }
    right = sum(labels.get(i) == w for i, w in want.items())
    errors = Counter(
        f"{kinds[w]}->{kinds.get(labels.get(i), 'unread')}"
        for i, w in want.items()
        if labels.get(i) != w
    )
    return {
        "n": len(want),
        "answered": len(labels),
        "unreadable_answers": bad,
        "right": right,
        "share": round(right / len(want), 4),
        "per_kind": per,
        "errors": dict(errors),
        "passed": right >= t["known_bar"] * len(want) and all(p["passed"] for p in per.values()),
    }


def _counted(feat: str, kind: int | None) -> bool:
    return kind == 1 if feat == "agent" else kind in (1, 2, 3)


def two_second_jobs(cfg: dict) -> dict:
    """The blind second reading (card addendum): every passage the first reading counted, and a
    seeded sample of the rest; re-asks unreadable answers on a rerun."""
    t = cfg["lab"]["emode"]["two_features"]
    items = [json.loads(x) for x in (TWO_CARD / "items.jsonl").read_text().splitlines() if x]
    res: dict = {}
    for feat in TWO_KINDS:
        first, _ = two_labels(
            TWO_CARD / f"jobs_main_{feat}.jsonl", TWO_CARD / f"answers_main_{feat}.jsonl", feat
        )
        mine = [i for i in items if i["feature"] == feat and i["item"] in first]
        counted = [i for i in mine if _counted(feat, first[i["item"]])]
        rest = [i for i in mine if not _counted(feat, first[i["item"]])]
        rng = random.Random(f"{t['second_seed']}:{feat}")
        pool = counted + rng.sample(rest, min(t["second_sample"], len(rest)))
        name = f"second_{feat}"
        jp, ap = TWO_CARD / f"jobs_{name}.jsonl", TWO_CARD / f"answers_{name}.jsonl"
        if not jp.exists():
            jobs = _two_batches(pool, t["batch"], name, f"{t['second_seed']}:{name}", feat)
            out(jp).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in jobs))
            res[f"{name}_jobs"] = len(jobs)
            res[f"{name}_items"] = len(pool)
            continue
        jobs = [json.loads(x) for x in jp.read_text().splitlines() if x]
        asked_items = {i for j in jobs for i in j["items"]}
        pool = [i for i in pool if i["item"] in asked_items]
        if not {j["id"] for j in jobs} <= _answered(ap):
            res[f"{name}_open"] = len({j["id"] for j in jobs} - _answered(ap))
            continue
        labels, _ = two_labels(jp, ap, feat)
        rounds = sum(1 for j in jobs if j["id"].endswith("-b0001")) - 1
        left = [i for i in pool if i["item"] not in labels]
        if left and rounds < t["reask_rounds"]:
            new = _two_batches(
                left, t["batch"], f"{name}-reask{rounds + 1}", f"{t['second_seed']}:{rounds}", feat
            )
            with out(jp).open("a") as fh:
                fh.writelines(json.dumps(j, ensure_ascii=False) + "\n" for j in new)
            res[f"{name}_reask"] = len(left)
    return res


def kappa(a: list, b: list) -> float | None:
    """Cohen's kappa of two equal-length label lists."""
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return round((po - pe) / (1 - pe), 4) if pe < 1 else None


def two_second(cfg: dict, items: list[dict], first: dict) -> dict:
    """Agreement of the two readings and the counts both agree on, per text."""
    t = cfg["lab"]["emode"]["two_features"]
    z = cfg["lab"]["emode"]["did_kinds"]["ci_z"]
    res: dict = {"model": t["second_model"], "features": {}, "texts": {}}
    for feat in TWO_KINDS:
        name = f"second_{feat}"
        jp, ap = TWO_CARD / f"jobs_{name}.jsonl", TWO_CARD / f"answers_{name}.jsonl"
        if not jp.exists():
            return {"stopped": "second reading not asked yet"}
        second, bad = two_labels(jp, ap, feat)
        asked = {i for j in map(json.loads, jp.read_text().splitlines()) for i in j["items"]}
        both = [i for i in items if i["item"] in asked and i["item"] in second]
        f1 = [first[feat][i["item"]] for i in both]
        f2 = [second[i["item"]] for i in both]
        c1 = [_counted(feat, k) for k in f1]
        c2 = [_counted(feat, k) for k in f2]
        sample = [k for k, x in enumerate(c1) if not x]
        res["features"][feat] = {
            "asked": len(asked),
            "read_by_both": len(both),
            "unreadable_answers_reasked": bad,
            "kappa_counted_or_not": kappa(c1, c2),
            "kappa_kinds": kappa(f1, f2),
            "first_counted_second_agrees": sum(c1[k] and c2[k] for k in range(len(both))),
            "first_counted": sum(c1),
            "sample_not_counted": len(sample),
            "sample_not_counted_second_would_count": sum(c2[k] for k in sample),
        }
        for i, k1, k2 in zip(both, f1, f2, strict=True):
            row = (
                res["texts"]
                .setdefault(i["text"], {})
                .setdefault(
                    feat, Counter() if feat == "th" else {"of": 0, "by": 0, "commanded": Counter()}
                )
            )
            if feat == "agent" and k1 == 1 and k2 == 1:
                row[i["prep"]] += 1
                if i["word"] == "commanded":
                    row["commanded"][i["prep"]] += 1
            elif feat == "th" and _counted(feat, k1) and _counted(feat, k2):
                row["th_plural"] += 1
                row["after_noun"] += int(k1 == 1 and k2 == 1)
    for row in res["texts"].values():
        a = row.get("agent")
        if a:
            of, by = a["of"], a["by"]
            row["agent"] = {
                "agent_of": of,
                "agent_by": by,
                "agent_of_share": round(of / (of + by), 4) if of + by else None,
                "agent_of_share_ci": wilson(of, of + by, z),
                "commanded_of": a["commanded"]["of"],
                "commanded_by": a["commanded"]["by"],
            }
        if "th" in row:
            row["th"] = {"th_plural": row["th"]["th_plural"], "after_noun": row["th"]["after_noun"]}
    pb = [k for k in ("leacock", "snowden", "linning", "hunt") if k in res["texts"]]
    of = sum(res["texts"][k].get("agent", {}).get("agent_of", 0) for k in pb)
    by = sum(res["texts"][k].get("agent", {}).get("agent_by", 0) for k in pb)
    res["four_books_agent"] = {
        "agent_of": of,
        "agent_by": by,
        "agent_of_share": round(of / (of + by), 4) if of + by else None,
        "agent_of_share_ci": wilson(of, of + by, z),
    }
    res["four_books_th_plural"] = sum(res["texts"][k].get("th", {}).get("th_plural", 0) for k in pb)
    return res


# Carmack, Interpreter 28 (2018): agentive "of" share (value, n) pp. 188-189; -th plural pp. 205-207
CARMACK_TWO = {
    "agent_of_share": {
        "kjv": (0.72, None),
        "book_of_mormon": (0.46, None),
        "leacock": (0.0, 10),
        "snowden": (0.07, 43),
        "linning": (0.15, 27),
        "hunt": (0.025, 40),
    },
    "commanded_of": {"kjv": 0, "book_of_mormon": 9},
    "commanded_by": {"kjv": 4, "book_of_mormon": 3},
    "th_plural": {"book_of_mormon": 150, "leacock": 5, "snowden": 2, "linning": 0, "hunt": 0},
    "th_plural_after_pronoun": {
        "book_of_mormon": 13,
        "leacock": 0,
        "snowden": 0,
        "linning": 0,
        "hunt": 0,
    },
}


def two_features_score(cfg: dict) -> dict:
    t = cfg["lab"]["emode"]["two_features"]
    z = cfg["lab"]["emode"]["did_kinds"]["ci_z"]
    res: dict = {
        "settings": t,
        "judging": "simulated judging by an AI model (lab.judge)",
        "model": t["model"],
        "known_answer": {f: two_known(cfg, f) for f in TWO_KINDS},
    }
    items = [json.loads(x) for x in (TWO_CARD / "items.jsonl").read_text().splitlines() if x]
    labels, bad = {}, {}
    for feat in TWO_KINDS:
        name = f"main_{feat}"
        labels[feat], bad[feat] = two_labels(
            TWO_CARD / f"jobs_{name}.jsonl", TWO_CARD / f"answers_{name}.jsonl", feat
        )
    res["unreadable_answers_reasked"] = bad
    words = {
        key: sum(
            1
            for w in tokens(load_named(cfg["lab"]["emode"]["carmack_features"]["texts"][key]))
            if w not in STOPS
        )
        for key in t["texts"]
    }
    texts = {}
    for key in t["texts"]:
        row: dict = {"words": words[key]}
        for feat, kinds in TWO_KINDS.items():
            if not res["known_answer"][feat]["passed"]:
                row[feat] = {"stopped": "known-answer check not passed; not scored"}
                continue
            mine = [i for i in items if i["feature"] == feat and i["text"] == key]
            lab_ = labels[feat]
            got = [(i, lab_[i["item"]]) for i in mine if i["item"] in lab_]
            c = Counter(k for _, k in got)
            r: dict = {
                "candidates": len(mine),
                "labelled": len(got),
                "unreadable_left": len(mine) - len(got),
                "kinds": {kinds[k]: c[k] for k in kinds},
            }
            if feat == "agent":
                of = sum(1 for i, k in got if k == 1 and i["prep"] == "of")
                by = sum(1 for i, k in got if k == 1 and i["prep"] == "by")
                r["agent_of"], r["agent_by"] = of, by
                r["agent_of_share"] = round(of / (of + by), 4) if of + by else None
                r["agent_of_share_ci"] = wilson(of, of + by, z)
                cmd = Counter(i["prep"] for i, k in got if k == 1 and i["word"] == "commanded")
                r["commanded_of"], r["commanded_by"] = cmd["of"], cmd["by"]
            else:
                n = c[1] + c[2] + c[3]
                r["th_plural"] = n
                r["th_plural_after_noun"] = c[1]
                r["th_plural_per_10k_words"] = round(1e4 * n / words[key], 3)
                r["th_plural_verbs"] = dict(
                    Counter(i["word"] for i, k in got if k in (1, 2, 3)).most_common(10)
                )
            row[feat] = r
        texts[key] = row
    pb = [k for k in ("leacock", "snowden", "linning", "hunt") if k in texts]
    if all("candidates" in texts[k].get("agent", {}) for k in pb):
        of = sum(texts[k]["agent"]["agent_of"] for k in pb)
        by = sum(texts[k]["agent"]["agent_by"] for k in pb)
        res["four_books_agent"] = {
            "agent_of": of,
            "agent_by": by,
            "agent_of_share": round(of / (of + by), 4) if of + by else None,
            "agent_of_share_ci": wilson(of, of + by, z),
        }
    if all("candidates" in texts[k].get("th", {}) for k in pb):
        res["four_books_th_plural"] = sum(texts[k]["th"]["th_plural"] for k in pb)
    res["texts"] = texts
    res["second_reading"] = two_second(cfg, items, labels)
    cmp_rows = []
    second_texts = res["second_reading"].get("texts", {})
    tol = cfg["lab"]["emode"]["carmack_features"]
    ours_of = {
        "agent_of_share": ("agent", "agent_of_share", "share"),
        "commanded_of": ("agent", "commanded_of", "count"),
        "commanded_by": ("agent", "commanded_by", "count"),
        "th_plural": ("th", "th_plural", "count"),
    }
    for feat, pubs in CARMACK_TWO.items():
        for key, pub in pubs.items():
            value, n = pub if isinstance(pub, tuple) else (pub, None)
            if feat == "th_plural_after_pronoun":
                mine = agreed = None  # counted by rule in carmack_features.json
                kind = "count"
            else:
                f, field, kind = ours_of[feat]
                mine = texts.get(key, {}).get(f, {}).get(field)
                agreed = second_texts.get(key, {}).get(f, {}).get(field)

            def same(v, value=value, kind=kind):
                if v is None:
                    return None
                if kind == "share":
                    return abs(value - v) <= tol["share_tolerance"]
                return abs(value - v) <= max(tol["count_floor"], tol["count_tolerance"] * value)

            cmp_rows.append(
                {
                    "feature": feat,
                    "text": key,
                    "published": value,
                    "published_n": n,
                    "ours_first_reading": mine,
                    "reproduced_first_reading": same(mine),
                    "ours_both_readings": agreed,
                    "reproduced": same(agreed),
                }
            )
    res["carmack"] = [r for r in cmp_rows if r["feature"] != "th_plural_after_pronoun"]
    res["reproduced"] = sum(r["reproduced"] is True for r in res["carmack"])  # both readings
    res["not_reproduced"] = sum(r["reproduced"] is False for r in res["carmack"])
    shown = {}
    for feat in TWO_KINDS:  # for the examples: a case the second reading contradicts is not shown
        jp = TWO_CARD / f"jobs_second_{feat}.jsonl"
        second = (
            two_labels(jp, TWO_CARD / f"answers_second_{feat}.jsonl", feat)[0]
            if jp.exists()
            else {}
        )
        shown[feat] = {i: k for i, k in labels[feat].items() if second.get(i, k) == k}
    res["examples"] = two_examples(items, shown)
    return res


TWO_EXAMPLE_TEXTS = ("book_of_mormon", "kjv", "leacock", "snowden", "linning", "hunt")


def two_examples(items: list[dict], labels: dict) -> list[dict]:
    """The first labelled case of each kind in each text: a short public-domain quote."""
    got = []
    for feat, kinds in TWO_KINDS.items():
        for key in TWO_EXAMPLE_TEXTS:
            for k, name in kinds.items():
                hit = next(
                    (
                        i
                        for i in items
                        if i["feature"] == feat
                        and i["text"] == key
                        and labels[feat].get(i["item"]) == k
                        and (feat != "agent" or k != 1 or i["prep"] == "of")
                    ),
                    None,
                )
                q = None
                if hit:
                    ctx = hit["ctx"].replace("\n", " ")
                    a = ctx.index("⟦")
                    left = ctx[:a].split(" ")[-10:]
                    right = ctx[a:].split(" ")[:10]
                    q = (
                        "... "
                        + " ".join(left + right).replace("⟦", "**").replace("⟧", "**")
                        + " ..."
                    )
                    if hit["text"] == "book_of_mormon":
                        q_ref = _bom_ref(hit["offset"])
                    else:
                        q_ref = key
                got.append(
                    {
                        "feature": feat,
                        "text": key,
                        "kind": name,
                        "quote": q,
                        "ref": q_ref if hit else None,
                    }
                )
    return got


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument(
        "cmd",
        choices=[
            "lexicon",
            "check",
            "pass",
            "run",
            "did-kinds-jobs",
            "did-kinds-score",
            "carmack-features",
            "two-features-jobs",
            "two-features-second-jobs",
            "two-features-score",
        ],
    )
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "did-kinds-jobs":
        print(json.dumps(did_kinds_jobs(cfg), indent=1))
        return 0
    if a.cmd == "two-features-jobs":
        print(json.dumps(two_features_jobs(cfg), indent=1))
        return 0
    if a.cmd == "two-features-second-jobs":
        print(json.dumps(two_second_jobs(cfg), indent=1))
        return 0
    if a.cmd in ("did-kinds-score", "carmack-features", "two-features-score"):
        if a.cmd == "did-kinds-score":
            res, name = did_kinds_score(cfg), "did_kinds"
        elif a.cmd == "two-features-score":
            res, name = two_features_score(cfg), "two_features"
        else:
            res, name = carmack_features(cfg), "carmack_features"
            res["examples"] = feature_examples(cfg)
        examples = res.pop("examples", None)
        res["config_sha256"] = config.sha256_of_config()
        res["commit"] = subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip()
        out(OUT / f"{name}.json").write_text(json.dumps(res, indent=1) + "\n")
        if examples is not None:  # short public-domain quotes, kept apart from the result
            out(OUT / f"{name}_examples.json").write_text(
                json.dumps(examples, indent=1, ensure_ascii=False) + "\n"
            )
        print(
            json.dumps(
                {k: v for k, v in res.items() if k not in ("ours", "rows", "texts")}, indent=1
            )
        )
        return 0
    if a.cmd == "lexicon":
        r = build_lexicon(cfg)
        print({"works_read": r["works_read"], "verbs": len(r["verbs"])})
        return 0
    if a.cmd == "check":
        r = check(cfg)
        r["config_sha256"] = config.sha256_of_config()
        out(WORK / "check.json").write_text(json.dumps(r, indent=1) + "\n")
        print(json.dumps(r, indent=1))
        return 0
    if a.cmd == "pass":
        return library_pass(cfg)
    res = run(cfg)
    res["config_sha256"] = config.sha256_of_config()
    res["commit"] = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    out(OUT / "result.json").write_text(json.dumps(res, indent=1) + "\n")
    short = {k: v for k, v in res.items() if k not in ("named", "library", "settings")}
    print(json.dumps(short, indent=1))
    if "library" in res:
        print(json.dumps({k: v for k, v in res["library"].items() if k != "after_1700"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
