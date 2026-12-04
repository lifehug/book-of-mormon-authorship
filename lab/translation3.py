"""BOM-102, What's left: K3 by a blind second model, a better if-and rule, and casus pendens.

Follows the second design (``lab.translation2``), on the card addendum
``data/private/lab/owner/2026-12-04-translation-whats-left/card.md`` (written before any of
this ran). Three things, then the check again:

* **K3.** The 140 hits drawn for the hand check are read blind by a second model (opus), which
  stands in for the person's reading (owner, 2026-12-04); kappa against the first model.
* **If-and, rule v2.** Scans past an early ", and", takes speech inside the condition as speech,
  allows "and behold", "and yet", "and lo" and a noun subject. Checked on the Book of Mormon's
  located if-and cases, the planted examples and Peterson's Genesis places; then measured as a rate
  and as aligned retention at every Hebrew if-and place (King James and Young's).
* **Casus pendens.** Every ``CPen`` clause of the ETCBC BHSA, its King James and Young's verse, an
  English rule for a fronted phrase picked up by a pronoun, retention, rates, judging.
* **The check again** (K1-K4) on verified counts; the Book of Mormon only if it passes.

Every model answer is **simulated judging by an AI model** (``lab.judge``). Questions and answers
quote text and stay in the private card folder; the public result holds ids, counts and rates.

Usage::

    python -m lab.translation3 k3-jobs      # the 140 hand-check hits, for the second model
    python -m lab.translation3 rules        # v2 and casus pendens: rule checks, retention, rates,
                                            # judge questions (about 5 minutes)
    python -m lab.translation3 second-jobs  # a sample of the new features' hits, for opus
    python -m lab.translation3 score        # -> data/lab/translation/whats_left.json
"""

from __future__ import annotations

import argparse
import json
import random
import re
import subprocess
from bisect import bisect_right
from collections import Counter
from pathlib import Path

from lab import translation as T1
from lab import translation2 as T2
from lab.paths import REGISTRY, out
from metadata import config

OUT = REGISTRY / "translation"
CARD = Path("data/private/lab/owner/2026-12-04-translation-whats-left")
OLD = T2.CARD
NEW = ("if_and_v2", "casus_pendens")
PUNCT = T2.PUNCT

# ----------------------------------------------------------------------------- if-and v2

SPEECH = T2.SPEECH | frozenset("saying spake spoke speak speaketh commandeth".split())
DET = frozenset("the this that these those his her their my thy our your its a an every".split())
AFTER_AND = frozenset("behold lo yet".split())


def _subject(toks: list[str], k: int) -> int | None:
    """Index of the verb after a subject starting at ``k`` (a pronoun, "no man", or a determiner
    and at most two words), or None."""
    n = len(toks)
    if k + 1 < n and toks[k] == "no" and toks[k + 1] == "man":
        k += 1
        return k + 1 if k + 1 < n else None
    if k < n and (toks[k] in T2.SUBJ or toks[k] == "man"):
        return k + 1 if k + 1 < n else None
    if k < n and toks[k] in DET:
        for j in (k + 2, k + 3):
            if j < n and toks[j] in T2.APOD and all(t not in PUNCT for t in toks[k + 1 : j]):
                return j
    return None


def _verb(w: str) -> bool:
    return w in T2.APOD or (w.endswith("eth") and len(w) > 4)


def _speech_spans(toks: list[str], i: int, j: int) -> int:
    """First index after a verb of saying and a comma inside toks[i:j], else j (no speech)."""
    for c in range(i + 1, j - 1):
        if toks[c] in SPEECH:
            for d in range(c + 1, min(j, c + 6)):
                if toks[d] == ",":
                    return d + 1
    return j


def if_and_v2(toks: list[str], max_words: int) -> list[tuple[int, int]]:
    """A conditional whose main clause opens with "and" (rule v2; see the card addendum)."""
    hits = []
    n = len(toks)
    for i, t in enumerate(toks):
        if t != "if":
            continue
        count, j = 0, i + 1
        while j < n - 2 and count <= max_words:
            w = toks[j]
            if w in T2.CLAUSE_END or w in ("then", "if"):
                break
            if w == "," and toks[j + 1] == "and":
                k = j + 2
                if k < n and toks[k] in AFTER_AND:
                    k += 1
                    if k < n and toks[k] == ",":
                        k += 1
                v = _subject(toks, k) if k < n and toks[k] != "if" else None
                if v is not None and v < n and _verb(toks[v]) and count > 0:
                    speech_from = _speech_spans(toks, i, j)
                    inside = T2._main_inside(toks, i, min(j, speech_from))
                    if not inside and not T2._then_after(toks, v + 1, 12):
                        hits.append((i, v))
                        break
            if w not in PUNCT:
                count += 1
            j += 1
    return hits


IF_AND_NEAR = [  # written for this addendum: must add no hit
    "if he would go , and they would not let him , he stayed",
    "if ye keep my words , and ye do them , then ye shall prosper",
    "if they come , and if they fight , we will flee",
]

# ----------------------------------------------------------------------------- casus pendens

RELATIVE = frozenset("who whom which that whose whoso whosoever".split())
OPENERS = ("and", "but", "for", "now")
FINITE_WORDS = frozenset(
    "said saith came went answered spake took gave made saw sent brought is are was were".split()
)
RESUME = frozenset("he she it they him her them his their its".split())


def cp_tokens(text: str) -> list[str]:
    """Tokens with a dash read as a comma (Young marks the break with "--")."""
    return T2.tokens(re.sub(r"\s*(?:--+|—|–)\s*", " , ", text))


def _finite(w: str) -> bool:
    return (
        w in T2.AUX
        or w in FINITE_WORDS
        or (len(w) > 4 and (w.endswith("eth") or w.endswith("est") or w.endswith("ed")))
    )


def casus_pendens(toks: list[str], max_words: int) -> list[tuple[int, int]]:
    """A fronted phrase at a clause start, picked up after a comma by a resumptive pronoun."""
    hits = []
    n = len(toks)
    starts = {0}
    for i, t in enumerate(toks):
        if t in T2.CLAUSE_END or t == "?" or (t == "," and i > 0 and toks[i - 1] in SPEECH):
            starts.add(i + 1)
    for s in sorted(starts):
        k = s
        while k < n and toks[k] in OPENERS:
            k += 1
        if k + 1 < n and toks[k] == "as" and toks[k + 1] in ("for", "to"):
            k += 2
        a = k
        j = a
        while j < n and toks[j] not in PUNCT and j - a < max_words:
            j += 1
        if j >= n - 2 or toks[j] != "," or j == a:
            continue
        stretch = toks[a:j]
        r = next((x for x, w in enumerate(stretch) if w in RELATIVE), len(stretch))
        if any(_finite(w) or w in T2.SUBJ for w in stretch[:r]):
            continue
        if toks[j + 1] in RESUME and toks[j + 2] not in PUNCT:
            hits.append((a, j + 1))
    return hits


CP_PLANTED = (
    [
        "the woman whom thou gavest to be with me , she gave me of the tree",
        "as for me , he is my god",
        "the lord , he is the god",
        "and the man that doeth these things , he shall live",
    ],
    [
        "the king said , they shall go",
        "and the men went , they did eat",
        "when he came , he sat down",
        "the people , and they also",
    ],
)
CP_DEFINITION = (
    "a FRONTED PHRASE PICKED UP BY A PRONOUN (casus pendens): a noun phrase is set at the start of "
    "a clause, the sentence breaks off (a comma or dash), and a pronoun then takes it up as the "
    "subject or object of the clause that follows. Yes: 'the woman whom thou gavest to be with me, "
    "she gave me of the tree'; 'the LORD, he is the God'; 'as for me, my covenant is with thee' "
    "only if a pronoun picks up 'me'. No: 'the king said, they shall go' (a verb of saying, then "
    "speech); 'when he came, he sat down' (a time clause); a list or an apposition ('the people, "
    "they that dwell there' naming the same people twice inside one clause)."
)
CP_CHECK = (
    [
        "and he said , [[ the man that sinneth , he shall die ]] in his iniquity .",
        "[[ the stone which the builders refused , it is become ]] the head of the corner .",
        "[[ the god that answereth by fire , let him be ]] god .",
        "[[ the land whereon thou liest , to thee will i give it ]] .",
        "[[ the lord your god which goeth before you , he shall fight ]] for you .",
        "[[ the seed of the righteous , it shall be ]] blessed .",
        "[[ every man that heareth these words , he shall ]] be a witness .",
        "[[ the prophet that hath a dream , let him tell ]] a dream .",
        "[[ the city that i have chosen , it shall stand ]] for ever .",
        "[[ the sons of aaron , nadab and abihu , they took ]] each his censer .",
    ],
    [
        "[[ the king said , they shall ]] go up in the morning .",
        "[[ when the sun was set , they came ]] unto the gate .",
        "[[ after these things , he went ]] into the city .",
        "[[ the people , and they ]] that were with them , fled .",
        "[[ in that day , they shall ]] call upon me .",
        "[[ therefore , he took ]] the bread and brake it .",
        "[[ moreover , they said ]] unto him , go .",
        "[[ the man answered , he is ]] my brother .",
        "[[ then , they returned ]] to their own land .",
        "[[ if ye will , ye shall ]] see it .",
    ],
)


def find(feature: str, toks: list[str], s: dict) -> list[tuple[int, int]]:
    if feature == "if_and_v2":
        return if_and_v2(toks, s["if_and_max_words"])
    if feature == "casus_pendens":
        return casus_pendens(toks, s["cp_max_words"])
    return T2.find(feature, toks, s)


def toks_for(feature: str, text: str) -> list[str]:
    return cp_tokens(text) if feature == "casus_pendens" else T2.tokens(text)


# ----------------------------------------------------------------------------- BHSA


def _tf_values(path: Path) -> dict[int, str]:
    """A Text-Fabric node feature: node -> value (implicit node numbers followed)."""
    res, node = {}, 0
    lines = path.read_text(encoding="utf-8").splitlines()
    k = next(i for i, x in enumerate(lines) if not x.startswith("@"))
    for line in lines[k + 1 :]:
        if "\t" in line:
            spec, val = line.split("\t", 1)
        else:
            spec, val = "", line
        nodes = _spec(spec) if spec else [node + 1]
        for x in nodes:
            res[x] = val
        node = nodes[-1]
    return res


def _spec(spec: str) -> list[int]:
    res = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-")
            res += range(int(a), int(b) + 1)
        else:
            res.append(int(part))
    return res


def _tf_slots(path: Path, wanted: set[int]) -> dict[int, int]:
    """oslots: node -> its first slot, for the wanted nodes only."""
    res, node = {}, 0
    lines = path.read_text(encoding="utf-8").splitlines()
    k = next(i for i, x in enumerate(lines) if not x.startswith("@"))
    for line in lines[k + 1 :]:
        if "\t" in line:
            spec, slots = line.split("\t", 1)
            node = int(spec)
        else:
            slots = line
            node += 1
        if node in wanted:
            res[node] = int(re.split(r"[-,]", slots)[0])
    return res


BHSA_BOOKS = dict(
    zip(
        "Genesis Exodus Leviticus Numeri Deuteronomium Josua Judices Ruth Samuel_I Samuel_II "
        "Reges_I Reges_II Chronica_I Chronica_II Esra Nehemia Esther Iob Psalmi Proverbia "
        "Ecclesiastes Canticum Jesaia Jeremia Threni Ezechiel Daniel Hosea Joel Amos Obadia Jona "
        "Micha Nahum Habakuk Zephania Haggai Sacharia Maleachi".split(),
        T2.OT_OSIS,
        strict=True,
    )
)


def cpen_places(bhsa: Path) -> tuple[list[str], dict]:
    """WLC references (OSIS style) of every casus pendens clause, one per clause."""
    otype = (bhsa / "otype.tf").read_text().splitlines()
    ranges = {}
    for line in otype:
        if "\t" in line and line[0].isdigit():
            span, kind = line.split("\t")
            a, b = span.split("-")
            ranges[kind] = (int(a), int(b))
    typ = _tf_values(bhsa / "typ.tf")
    c0, c1 = ranges["clause"]
    clauses = [n for n, v in typ.items() if c0 <= n <= c1 and v == "CPen"]
    v0, v1 = ranges["verse"]
    book, chap, verse = (_tf_values(bhsa / f"{f}.tf") for f in ("book", "chapter", "verse"))
    verses = list(range(v0, v1 + 1))
    first = _tf_slots(bhsa / "oslots.tf", set(clauses) | set(verses))
    order = sorted(verses, key=lambda v: first[v])
    starts = [first[v] for v in order]
    refs, unknown = [], 0
    for c in clauses:
        v = order[bisect_right(starts, first[c]) - 1]
        b = BHSA_BOOKS.get(book.get(v, ""))
        if b is None:
            unknown += 1
            continue
        refs.append(f"{b}.{chap[v]}.{verse[v]}")
    return refs, {"clauses": len(clauses), "book_not_mapped": unknown}


def hebrew_if_and() -> list[str]:
    """Every Hebrew if-and place by the second design's morphhb rule, plus Peterson's seeds."""
    refs = []
    for ref, ws in T2.hebrew_verses().items():
        refs += [ref] * T2.hebrew_instances(ws).get("if_and", 0)
    refs += [r for r in T2.SEEDS if r not in refs]
    return sorted(refs)


def aligned(refs: list[str], feature: str, s: dict) -> dict:
    """Share of the places whose King James and Young's verse the rule fires in."""
    full, partial = T2.verse_map()
    kjv = T2.kjv_verses()
    ylt = T2.ylt_verses(Path(s["texts"]["young_literal"])) or {}
    seen = Counter()
    kept = Counter()
    skipped = 0
    for r in refs:
        if r in partial:
            skipped += 1
            continue
        kr = full.get(r, r)
        for name, src in (("kjv", kjv), ("young", ylt)):
            v = src.get(kr)
            if v is None:
                continue
            seen[name] += 1
            kept[name] += bool(find(feature, toks_for(feature, v), s))
    return {
        "places": len(refs),
        "partial_verse_skipped": skipped,
        **{
            name: {"read": seen[name], "kept": kept[name],
                   "retention": round(kept[name] / seen[name], 4) if seen[name] else None}
            for name in ("kjv", "young")
        },
    }  # fmt: skip


# ----------------------------------------------------------------------------- texts


def gating_texts(cfg: dict) -> tuple[dict[str, str], list[str]]:
    """The texts the check reads: King James OT, Ainsworth, Young, imitations, pseudo-
    translations."""
    s = cfg["lab"]["translation2"]
    t1 = cfg["lab"]["translation"]
    res, missing = {}, []

    def add(name: str, text: str | None) -> None:
        if text is None:
            missing.append(name)
        else:
            res[name] = text

    add("kjv_ot", T1.kjv_text("OT"))
    add("ainsworth_1627", T2.named_text(s["texts"]["ainsworth_1627"], s))
    add("young_ot", T2.named_text(s["texts"]["young_literal"], s))
    for name, spec in t1["imitations"].items():
        add("imit:" + name, T2.read_paths(spec))
    for name in s["pseudo_translations"]:
        if name in s["texts"]:
            add(name, T2.named_text(s["texts"][name], s))
    return res, missing


def measure(text: str, s: dict, features: tuple[str, ...]) -> dict:
    m: dict = {}
    for f in features:
        tk = toks_for(f, text)
        m.setdefault("words", T2.word_count(tk))
        m[f] = find(f, tk, s)
    return m


# ----------------------------------------------------------------------------- the rule checks


def rule_check_if_and(cfg: dict) -> dict:
    """Rule v2 on the 1830 cases (step 1's machinery), planted examples, Peterson's places."""
    s = {**cfg["lab"]["translation2"], **cfg["lab"]["translation3"]}
    saved = T2.if_and
    try:
        T2.if_and = if_and_v2  # step 1 calls the module's if_and by name
        res, _pub = T2.step1(cfg)
    finally:
        T2.if_and = saved
    cases = [r for r in res["items"] if r.get("kind") == "if_and" and r.get("expected_in_1830")]
    located = [r for r in cases if "rule_finds_1830" in r]
    found = [r["id"] for r in located if r["rule_finds_1830"]]
    genesis = next((r for r in res["items"] if r.get("kind") == "bible_if_and"), {})
    host = " ".join(T1.kjv_text("NT").split()[:20000])
    base = len(if_and_v2(T2.tokens(host), s["if_and_max_words"]))
    pos, neg = T2.PLANTED["if_and"]
    neg = [*neg, *IF_AND_NEAR]
    planted = {}
    for label, group, want in (("positives", pos, len(pos)), ("near_misses", neg, 0)):
        t = host
        for ex in group:
            t += " . " + ex + " ."
        planted[label] = len(if_and_v2(T2.tokens(t), s["if_and_max_words"])) - base == want
    gen_and = sum(v.get("and", 0) for v in genesis.get("readings", {}).values())
    return {
        "located_cases": len(located),
        "found": len(found),
        "found_ids": found,
        "missed_ids": [r["id"] for r in located if not r["rule_finds_1830"]],
        "bar": s["if_and_found_min"],
        "planted": planted,
        "genesis_readings": genesis.get("readings"),
        "passed": len(found) >= s["if_and_found_min"] and all(planted.values()) and gen_and == 0,
    }


def rule_check_cp() -> dict:
    pos, neg = CP_PLANTED
    got = {
        "positives": [bool(casus_pendens(cp_tokens(x), 15)) for x in pos],
        "near_misses": [bool(casus_pendens(cp_tokens(x), 15)) for x in neg],
    }
    return {**got, "passed": all(got["positives"]) and not any(got["near_misses"])}


# ----------------------------------------------------------------------------- jobs


def judge_jobs(cfg: dict, hits: dict, toks: dict) -> tuple[list[dict], dict]:
    s = cfg["lab"]["translation3"]
    rng = random.Random(s["seed"])
    defs = {"if_and_v2": T2.DEFINITIONS["if_and"], "casus_pendens": CP_DEFINITION}
    checks = {"if_and_v2": T2.JUDGE_CHECK["if_and"], "casus_pendens": CP_CHECK}
    jobs, key = [], {}
    for f in NEW:
        pos, neg = checks[f]
        for n, ex in enumerate(pos + neg):
            jid = f"check:{f}:{n}"
            key[jid] = "YES" if n < len(pos) else "NO"
            jobs.append({"id": jid, "prompt": T2.PROMPT.format(definition=defs[f], passage=ex)})
        for name in sorted(hits):
            hs = hits[name][f]
            if len(hs) > s["judge_cap"]:
                hs = sorted(rng.sample(hs, s["judge_cap"]))
            for a, b in hs:
                passage = T2.context(toks[name][f], a, b)
                jobs.append(
                    {
                        "id": f"{f}|{name}|{a}",
                        "prompt": T2.PROMPT.format(definition=defs[f], passage=passage),
                    }
                )
    rng.shuffle(jobs)
    return jobs, key


def rules(cfg: dict) -> dict:
    s = {**cfg["lab"]["translation2"], **cfg["lab"]["translation3"]}
    res: dict = {
        "rule_check": {"if_and_v2": rule_check_if_and(cfg), "casus_pendens": rule_check_cp()}
    }
    cp_refs, cp_info = cpen_places(Path(s["bhsa"]))
    res["hebrew"] = {
        "casus_pendens": {**cp_info, **aligned(cp_refs, "casus_pendens", s)},
        "if_and": aligned(hebrew_if_and(), "if_and_v2", s),
        "if_and_first_rule": aligned(hebrew_if_and(), "if_and", s),
    }
    texts, missing = gating_texts(cfg)
    res["not_attempted"] = missing
    hits, toks, counts = {}, {}, {}
    for name, text in texts.items():
        hits[name], toks[name] = {}, {}
        counts[name] = {}
        for f in (*NEW, *T2.TESTED):
            tk = toks_for(f, text)
            h = find(f, tk, s)
            hits[name][f] = h
            toks[name][f] = tk
            counts[name][f] = len(h)
        counts[name]["words"] = T2.word_count(T2.tokens(text))
    res["counts"] = counts
    jobs, key = judge_jobs(cfg, hits, toks)
    out(CARD / "jobs_new.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    out(CARD / "check_key_new.json").write_text(json.dumps(key, indent=1) + "\n")
    res["judge_questions"] = dict(Counter(_feature(j["id"]) for j in jobs))
    out(CARD / "rules.json").write_text(json.dumps(res, indent=1) + "\n")
    return res


def _feature(jid: str) -> str:
    return jid.split(":")[1] if jid.startswith("check:") else jid.split("|")[0]


def k3_jobs() -> int:
    """The 140 hand-check hits with the first model's own prompts, for the second model."""
    want = {
        json.loads(x)["id"] for x in (OLD / "precision_hand_check.jsonl").read_text().splitlines()
    }
    js = [
        j
        for j in map(json.loads, (OLD / "judge_jobs_v2.jsonl").read_text().splitlines())
        if j["id"] in want
    ]
    out(CARD / "jobs_k3.jsonl").write_text("".join(json.dumps(j) + "\n" for j in js))
    return len(js)


def second_jobs(cfg: dict) -> int:
    """A seeded sample of each new feature's library hits (not check items), for opus."""
    s = cfg["lab"]["translation3"]
    js = [json.loads(x) for x in (CARD / "jobs_new.jsonl").read_text().splitlines()]
    pick = []
    for f in NEW:
        mine = sorted((j for j in js if j["id"].startswith(f + "|")), key=lambda j: j["id"])
        pick += random.Random(f"{s['seed']}:{f}").sample(
            mine, min(len(mine), s["precision_sample"])
        )
    out(CARD / "jobs_new_second.jsonl").write_text("".join(json.dumps(j) + "\n" for j in pick))
    return len(pick)


# ----------------------------------------------------------------------------- score


def replies(path: Path) -> dict[str, str | None]:
    res: dict[str, str | None] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                v = T2.parse_reply(r["reply"])
                if v is not None or r["id"] not in res:
                    res[r["id"]] = v
    return res


def readable_only(answers: Path) -> dict:
    """Rewrite an answers file without unreadable replies so lab.judge asks them again; the
    set-aside replies are kept beside it (``*_unreadable.jsonl``)."""
    if not answers.exists():
        return {"kept": 0, "set_aside": 0}
    keep, bad = [], []
    for line in answers.read_text().splitlines():
        if line.strip():
            ok = T2.parse_reply(json.loads(line)["reply"]) is not None
            (keep if ok else bad).append(line)
    if bad:
        with out(answers.with_name(answers.stem + "_unreadable.jsonl")).open("a") as fh:
            fh.write("".join(x + "\n" for x in bad))
        tmp = answers.with_suffix(".tmp")
        out(tmp).write_text("".join(x + "\n" for x in keep))
        tmp.replace(answers)
    return {"kept": len(keep), "set_aside": len(bad)}


def kappa(a: list[str], b: list[str]) -> float | None:
    n = len(a)
    if not n:
        return None
    cats = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return round((po - pe) / (1 - pe), 4) if pe < 1 else None


def precision(ans: dict[str, str | None], prefix: str) -> dict:
    got = [v for k, v in ans.items() if k.startswith(prefix) and v]
    return {
        "read": len(got),
        "yes": got.count("YES"),
        "precision": round(got.count("YES") / len(got), 4) if got else None,
    }


def score(cfg: dict) -> dict:
    s = {**cfg["lab"]["translation2"], **cfg["lab"]["translation3"]}
    rl = json.loads((CARD / "rules.json").read_text())
    first_old = replies(OLD / "judge_answers_v2.jsonl")
    k3 = replies(CARD / "answers_k3.jsonl")
    k3_ids = [json.loads(x)["id"] for x in (CARD / "jobs_k3.jsonl").read_text().splitlines()]
    pairs = [(first_old[i], k3[i]) for i in k3_ids if first_old.get(i) and k3.get(i)]
    first_new = replies(CARD / "answers_new.jsonl")
    second_new = replies(CARD / "answers_new_second.jsonl")
    sn_ids = [
        json.loads(x)["id"] for x in (CARD / "jobs_new_second.jsonl").read_text().splitlines()
    ]
    pairs_new = [
        (first_new[i], second_new[i]) for i in sn_ids if first_new.get(i) and second_new.get(i)
    ]
    key = json.loads((CARD / "check_key_new.json").read_text())
    judge_check = {}
    for f in NEW:
        ids = [i for i in key if i.startswith(f"check:{f}:")]
        got = [i for i in ids if first_new.get(i)]
        right = sum(first_new[i] == key[i] for i in got)
        judge_check[f] = {
            "items": len(ids),
            "answered": len(got),
            "right": right,
            "passes": len(got) == len(ids) and right / len(ids) >= s["judge_check_bar"],
        }
    k3_by = {f: precision({i: k3.get(i) for i in k3_ids}, f + "|") for f in T2.TESTED}
    k3_by.update({f: precision({i: second_new.get(i) for i in sn_ids}, f + "|") for f in NEW})
    for v in k3_by.values():
        v["passes"] = v["precision"] is not None and v["precision"] >= s["precision_bar"]
    # verified counts: raw x the first model's YES share for that feature and text
    counts = rl["counts"]
    verified: dict[str, dict] = {}
    for name, c in counts.items():
        verified[name] = {"words": c["words"]}
        for f in (*NEW, *T2.TESTED):
            src = first_new if f in NEW else first_old
            yes = [v for k, v in src.items() if k.startswith(f"{f}|{name}|") and v]
            share = yes.count("YES") / len(yes) if yes else 1.0
            verified[name][f] = round(c[f] * share, 3)
    feats = ("doubled_verb", "possessive_infinitive", "if_and_v2", "casus_pendens")
    ot = {f: 1e4 * verified["kjv_ot"][f] / verified["kjv_ot"]["words"] for f in feats}
    k1 = {}
    for f in feats:
        ret = {
            "doubled_verb": None,
            "possessive_infinitive": None,
            "if_and_v2": rl["hebrew"]["if_and"]["kjv"]["retention"],
            "casus_pendens": rl["hebrew"]["casus_pendens"]["kjv"]["retention"],
        }[f]
        if ret is None:
            inv = json.loads((OUT / "inventory_v2.json").read_text())
            ret = inv[f]["retention_kjv"]
        lits = {}
        for name in ("ainsworth_1627", "young_ot"):
            m = verified.get(name)
            if not m:
                continue
            r = 1e4 * m[f] / m["words"]
            ci = T2.poisson_ci(round(m[f]), m["words"])
            ot_ci = T2.poisson_ci(round(verified["kjv_ot"][f]), verified["kjv_ot"]["words"])
            lits[name] = {
                "per10k": round(r, 4),
                "ratio": round(r / max(ot[f], s["ot_floor"]), 3),
                "passes": r >= s["literal_ratio"] * max(ot[f], s["ot_floor"]) and ci[0] > ot_ci[1],
            }
        k1[f] = {
            "retention_kjv": ret,
            "suppressed": ret is not None and ret <= s["suppressed_max"],
            "kjv_ot_per10k": round(ot[f], 4),
            "literal": lits,
            "kept": ret is not None
            and ret <= s["suppressed_max"]
            and any(v["passes"] for v in lits.values()),
        }
        k1[f]["kept_with_k3"] = k1[f]["kept"] and k3_by[f]["passes"]
    kept = [f for f in feats if k1[f]["kept_with_k3"]]
    unclaimed = {"doubled_verb", "possessive_infinitive", "casus_pendens"}
    k1_pass = len(kept) >= s["min_features"] and bool(set(kept) & unclaimed)
    res: dict = {
        "card": str(CARD / "card.md"),
        "judging": "simulated judging by an AI model: first reading sonnet, second reading opus "
        "blind (it stands in for the person's reading, owner 2026-12-04); no person read anything",
        "rule_check": rl["rule_check"],
        "hebrew": rl["hebrew"],
        "k3_second_reading": {
            "questions": len(k3_ids),
            "answered": sum(1 for i in k3_ids if k3.get(i)),
            "kappa_first_vs_second": kappa([a for a, _ in pairs], [b for _, b in pairs]),
            "agreement": round(sum(a == b for a, b in pairs) / len(pairs), 4) if pairs else None,
            "kappa_new_features": kappa([a for a, _ in pairs_new], [b for _, b in pairs_new]),
            "by_feature": k3_by,
        },
        "judge_check_new": judge_check,
        "raw_counts": counts,
        "verified_counts": verified,
        "K1": {"features": k1, "kept": kept, "passes": k1_pass},
    }
    if k1_pass:
        imits = [k for k in verified if k.startswith("imit:")]
        pool = {"words": sum(verified[k]["words"] for k in imits)}
        for f in kept:
            pool[f] = sum(verified[k][f] for k in imits)
        groups = {"imitations_pooled": pool, "late_war": verified.get("imit:late_war_1816")}
        for p in s["pseudo_translations"]:
            groups[p] = verified.get(p) or verified.get("imit:" + p)
        k2 = {}
        for g, m in groups.items():
            if not m:
                k2[g] = {"not_attempted": True}
                continue
            alone = (
                g in ("imitations_pooled", "late_war", "ossian_1819")
                or m["words"] >= s["min_words"]
            )
            c = T2.composite(m, kept, ot, s["ot_floor"])
            ok = (c is not None and c <= s["floor_ratio"]) if alone else None
            k2[g] = {"words": m["words"], "composite": c, "checked": alone, "passes": ok}
        res["K2"] = {"groups": k2, "passes": all(v.get("passes") is not False for v in k2.values())}
    else:
        res["K2"] = {"not_computed": "K1 missed: fewer than three kept features"}
    res["book_of_mormon"] = (
        "not scored: the check (K1-K4) did not pass"
        if not (k1_pass and res["K2"].get("passes"))
        else "K1 and K2 pass: K4 and the book are next (see the card)"
    )
    res["config_sha256"] = config.sha256_of_config()
    res["commit"] = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["k3-jobs", "rules", "second-jobs", "readable", "score"])
    ap.add_argument("--stage", help="readable: the answers file stem (k3, new, new_second)")
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "k3-jobs":
        print(k3_jobs(), "questions ->", CARD / "jobs_k3.jsonl")
    elif a.cmd == "rules":
        res = rules(cfg)
        print(
            json.dumps({k: res[k] for k in ("rule_check", "hebrew", "judge_questions")}, indent=1)
        )
    elif a.cmd == "readable":
        print(readable_only(CARD / f"answers_{a.stage}.jsonl"))
    elif a.cmd == "second-jobs":
        print(second_jobs(cfg), "questions ->", CARD / "jobs_new_second.jsonl")
    else:
        res = score(cfg)
        out(OUT / "whats_left.json").write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps({k: res[k] for k in ("K1", "K2", "book_of_mormon")}, indent=1)[:4000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
