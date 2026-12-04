"""BOM-122: do the Book of Mormon's changes to Isaiah agree with the ancient witnesses?

At each of the 523 strict readings of ``lab.isaiah`` (a place where the book's Isaiah differs
from the King James), a model is shown the King James verse, the one point of difference (as
"a second English text", the book never named), and the same passage in an English translation
of an ancient witness: the Greek Septuagint in Sir Lancelot Brenton's 1844 translation (eBible.org)
or the Great Isaiah Scroll from Qumran (1QIsa^a) in Fred P. Miller's word-for-word translation
(private copy). It answers SECOND (the witness sides with the changed reading), KJV or NEITHER.
The same question is asked about one made-up change of the same kind per real change (the same
words changed, dropped or added at another verse of Isaiah the book does not quote), and the
two SECOND rates are compared. Every answer is **simulated judging by an AI model**
(``lab.judge``). The judge's known-answer check (documented witness readings, expected SECOND; the
made-up changes, expected not SECOND) comes first. Thomson's 1808 Septuagint was the first choice;
its OCR has lost the verse numbers, and a locator by meaning (the study's index model) missed its
bar twice, so it is reported and not used (card addenda A1, A2). The test card,
written first, is ``data/private/lab/owner/2026-12-04-isaiah-witnesses/card.md``; settings are
``lab.isaiah.witnesses``. Questions and answers quote text and stay private; the result holds
verse references, ids and counts.

Usage::

    python -m lab.isaiah_witness jobs     # build questions -> <card>/jobs_{brenton,miller}.jsonl
    python -m lab.isaiah_witness score    # -> data/lab/reruns/isaiah_variants/result_witnesses.json
    python -m lab.isaiah_witness second   # blind second reading (opus) -> <card>/jobs_second.jsonl
    python -m lab.isaiah_witness control  # post hoc: Webster 1833's changes, the same question
"""

from __future__ import annotations

import argparse
import html
import json
import random
import re
from bisect import bisect_right
from pathlib import Path

from lab import isaiah
from lab.isaiah_judge import fisher_greater
from lab.paths import FAST, NOTES, out
from metadata import config

CARD = NOTES / "owner" / "2026-12-04-isaiah-witnesses"
POSITIVES = CARD / "known_positives.json"
THOMSON = FAST / "sources" / "translation" / "holybiblecontain03thom" / "text.txt"
BRENTON = FAST / "sources" / "translation" / "eng-Brenton" / "extracted" / "eng-Brenton_vpl.txt"
MILLER = NOTES / "sources" / "isaiah_scroll" / "qa-tran.htm"
PUBLIC = isaiah.OUT / "result_witnesses.json"
LOCATED = isaiah.OUT / "witnesses_located.json"
WITNESSES = ("brenton", "miller")
ANSWERS = ("SECOND", "KJV", "NEITHER")
DESCRIBE = {
    "brenton": "an English translation of the Greek Septuagint (Sir Lancelot Brenton, 1844); "
    "his square brackets mark words he supplied for the English",
    "miller": "a word-for-word English translation of the Great Isaiah Scroll from Qumran "
    "(1QIsa-a) by Fred P. Miller; his square and curly brackets mark notes on where the scroll "
    "and the Masoretic Hebrew text differ ({...} or [m..] = the Masoretic text, [+...+] = words "
    "the scroll adds), and bare numbers are his line numbers",
}


def settings(cfg: dict) -> dict:
    return isaiah.v2_settings(cfg) | cfg["lab"]["isaiah"]["witnesses"]


def _load(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def parse(reply: str) -> str | None:
    m = re.match(r"\W*(SECOND|KJV|NEITHER)\b", reply.strip(), re.I)
    return m.group(1).upper() if m else None


# ------------------------------------------------------------------------------ the witnesses
def miller_verses(raw: str) -> dict[tuple[int, int], str]:
    """Miller's translation by (chapter, verse), from his own marks: "(Chapter 48:1)" or
    "Chapter 9:1" set both; "(12)" or "(12.)" sets the verse in the current chapter. A verse number
    that falls back with no chapter mark starts the next chapter. His column headers ("Column VIII
    Isa 8:8 to 9:11") and "(Continue 8:8)" notes are not marks."""
    s = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"Column [IVXLC]+ Isa(?:iah)? \d+:\d+ to \d+:\d+", " ", s)
    s = re.sub(r"\((?:Continue|Continued)(?: Chapter)? \d+:\d+\.?\)", " ", s)
    mark = re.compile(r"\(?Chapter (\d+)\s*[:.]\s*(\d+)\.?\)?|\((\d{1,2})\.?\)")
    verses: dict[tuple[int, int], list[str]] = {}
    ch = vs = None
    last = 0
    for m in mark.finditer(s):
        if ch is not None:
            verses.setdefault((ch, vs), []).append(s[last : m.start()])
        if m.group(1):
            ch, vs = int(m.group(1)), int(m.group(2))
        elif ch is not None:
            v = int(m.group(3))
            if v < vs - 2 and v <= 2:
                ch += 1
            vs = v
        last = m.end()
    if ch is not None:
        verses.setdefault((ch, vs), []).append(s[last:])
    res: dict[tuple[int, int], str] = {}
    for k, v in verses.items():
        e = english_ref(k)
        if e is not None:
            res[e] = (res.get(e, "") + " " + " ".join(" ".join(v).split())).strip()
    return res


def english_ref(k: tuple[int, int]) -> tuple[int, int] | None:
    """Miller and Brenton number verses as the Hebrew Bible and the Septuagint do. In Isaiah that
    differs from the King James at chapter 9: Hebrew 8:23 is English 9:1 and Hebrew 9:1-20 is
    English 9:2-21. (At 63:19-64:1, the other place, Miller's marks follow the English numbering
    and are kept; Brenton's verses there must pass the content-word check.)"""
    ch, vs = k
    if (ch, vs) == (8, 23):
        return (9, 1)
    if ch == 9:
        return (ch, vs + 1)
    return k


def brenton_verses(raw: str) -> dict[tuple[int, int], str]:
    """Brenton's Isaiah by (chapter, verse) in the King James numbering (``english_ref``)."""
    res: dict[tuple[int, int], str] = {}
    for line in raw.splitlines():
        m = re.match(r"ISA (\d+):(\d+) (.*)", line)
        if m:
            e = english_ref((int(m.group(1)), int(m.group(2))))
            if e is not None:
                res[e] = (res.get(e, "") + " " + m.group(3)).strip()
    return res


def checked(verses: dict[tuple[int, int], str], isa: isaiah.Isaiah, d: dict) -> dict:
    """A witness's verse counts only if it shares ``min_overlap`` of the King James verse's content
    words (a mark misread would put the wrong verse's words under it)."""
    stop = set(d["stop_words"])
    ok = {}
    for k, text in verses.items():
        kv = {w for w in isa.verse_words.get(k, []) if len(w) >= d["content_min_len"]
              and w not in stop}  # fmt: skip
        if not kv:
            continue
        have = set(isaiah.tokens(text))
        if len(kv & have) / len(kv) >= d["min_overlap"]:
            ok[k] = text
    return ok


def thomson_words(raw: str, d: dict) -> list[str]:
    """Thomson's Isaiah as words, line-end hyphens joined, between the configured anchors."""
    a = raw.index(d["thomson_start"])
    b = raw.index(d["thomson_end"], a)
    return re.sub(r"-\s*\n\s*", "", raw[a:b]).split()


def longest_in_order(pos: list[int]) -> set[int]:
    """Indices of a longest non-decreasing subsequence of ``pos``."""
    tails: list[int] = []
    tail_ix: list[int] = []
    prev = [-1] * len(pos)
    for i, p in enumerate(pos):
        j = bisect_right(tails, p)
        if j == len(tails):
            tails.append(p)
            tail_ix.append(i)
        else:
            tails[j] = p
            tail_ix[j] = i
        prev[i] = tail_ix[j - 1] if j else -1
    keep, i = set(), tail_ix[-1] if tail_ix else -1
    while i >= 0:
        keep.add(i)
        i = prev[i]
    return keep


def thomson_locate(words: list[str], isa: isaiah.Isaiah, d: dict, cfg: dict) -> dict:
    """Each King James verse's best window of Thomson's Isaiah by meaning (the study's index
    model; the query is the verse with the verse before and after it, card addendum A1), kept only
    if it lies in canonical order (a longest non-decreasing run)."""
    import numpy as np

    from lab.passages import embed

    W, S = d["window_words"], d["window_step"]
    starts = list(range(0, max(1, len(words) - W + 1), S))
    win = embed([" ".join(words[s : s + W]) for s in starts], cfg, question=False)
    keys = sorted(isa.verse_words)
    kjv = {}
    for line in isaiah.KJV.read_text(encoding="utf-8").splitlines():
        v = json.loads(line)
        if v["book"] == "ISA":
            kjv[(v["chapter"], v["verse"])] = v["text"]
    # card addendum A1 (post hoc): each verse is looked for together with its neighbours
    query = [" ".join(kjv[(c, v)] for v in (vs - 1, vs, vs + 1) if (c, v) in kjv)
             for c, vs in keys]  # fmt: skip
    vec = embed(query, cfg, question=False)
    best = np.argmax(vec @ win.T, axis=1).tolist()
    pos = [starts[b] for b in best]
    keep = longest_in_order(pos)
    located = {keys[i]: pos[i] for i in keep}
    return {"verses": len(keys), "in_order": len(keep), "share": round(len(keep) / len(keys), 4),
            "bar": d["locator_bar"], "passed": len(keep) / len(keys) >= d["locator_bar"],
            "at": located}  # fmt: skip


def thomson_passage(words: list[str], at: int, d: dict) -> str:
    a = max(0, at - d["pad_words"])
    return " ".join(words[a : at + d["window_words"] + d["pad_words"]])


def verse_passage(verses: dict[tuple[int, int], str], ch: int, vs: int) -> str:
    parts = [f"({v}) {verses[(ch, v)]}" for v in (vs - 1, vs, vs + 1) if (ch, v) in verses]
    return f"[Chapter {ch}] " + " ".join(parts)


# ------------------------------------------------------------------------------ the changes
def change_view(isa: isaiah.Isaiah, pos: int, old: list[str], new: list[str], c: int) -> dict:
    """The King James words around one change at global position ``pos`` (``old`` replaced by
    ``new``; an addition has ``old`` empty and goes before ``pos``), ``c`` words a side."""
    W = isa.words
    left, right = W[max(0, pos - c) : pos], W[pos + len(old) : pos + len(old) + c]
    return {"kjv_form": left + old + right, "reading": left + new + right}


def made_up(readings: list[dict], isa: isaiah.Isaiah, quoted: set[tuple[int, int]],
            seed: int) -> tuple[list[dict], int]:  # fmt: skip
    """One made-up change per real one: the same edit at another verse of Isaiah that the book
    does not quote, italic flags matched where possible. Returns them and how many real changes
    had no place."""
    rng = random.Random(seed)
    W = isa.words
    by_word: dict[str, list[int]] = {}
    for p, w in enumerate(W):
        by_word.setdefault(w, []).append(p)
    res, none = [], 0
    for r in readings:
        old = r["kjv"].split() if r["kjv"] else []
        if old:
            sites = [p for p in by_word.get(old[0], []) if W[p : p + len(old)] == old]
        else:
            left = W[r["kjv_pos"] - 1] if r["kjv_pos"] > 0 else None
            sites = [p + 1 for p in by_word.get(left, []) if p + 1 < len(W)]
        sites = [p for p in sites if isa.where[p] not in quoted]
        if old:
            flags = [isa.italic[x] for x in range(r["kjv_pos"], r["kjv_pos"] + len(old))]
            same = [p for p in sites if [isa.italic[x] for x in range(p, p + len(old))] == flags]
            sites = same or sites
        if not sites:
            none += 1
            continue
        p = rng.choice(sorted(sites))
        ch, vs = isa.where[p]
        res.append({"rid": r["rid"], "ref": f"{ch}:{vs}", "chapter": ch, "verse": vs, "pos": p,
                    "kind": r["kind"], "kjv": r["kjv"], "new": r["new"],
                    "italic": any(isa.italic[x] for x in range(p, p + len(old)))})  # fmt: skip
    return res, none


def positives(isa: isaiah.Isaiah) -> list[dict]:
    """The known-answer items (``known_positives.json``, written before any answer): for each,
    the witness, the verse, the King James words and the witness's reading. The King James words
    must occur once in the verse."""
    rows = json.loads(POSITIVES.read_text())
    res = []
    for kid, x in enumerate(rows):
        ch, vs = map(int, x["ref"].split(":"))
        pos = isa.where.index((ch, vs))
        n = isa.where.count((ch, vs))
        toks, old = isa.words[pos : pos + n], x["kjv"].split()
        at = [i for i in range(len(toks)) if toks[i : i + len(old)] == old]
        if len(at) != 1:
            raise SystemExit(f"known positive {x['ref']}: '{x['kjv']}' found {len(at)} times")
        res.append({"kid": kid, "witness": x["witness"], "ref": x["ref"], "chapter": ch,
                    "verse": vs, "pos": pos + at[0], "kjv": x["kjv"], "new": x["new"],
                    "kind": "changed"})  # fmt: skip
    return res


def prompt(isa: isaiah.Isaiah, kjv_text: str, ref: str, view: dict, witness: str,
           passage: str) -> str:  # fmt: skip
    return (
        "Simulated judging by an AI model (lab test BOM-122). You compare English renderings "
        f"of one verse of Isaiah.\n\nKing James Version, Isaiah {ref}:\n{kjv_text}\n\n"
        "A second English text agrees with the King James here except at one point:\n"
        f"  King James:  ... {' '.join(view['kjv_form'])} ...\n"
        f"  Second text: ... {' '.join(view['reading'])} ...\n\n"
        f"Below is the same passage in {DESCRIBE[witness]}. It is a different translation, so "
        "ignore differences of style, word order, spelling and wording that do not change what "
        "the text says. Look only at the point where the second text differs from the King "
        "James.\n\n"
        f"Passage:\n{passage}\n\n"
        "At that point, does the passage side with the second text's reading, with the King "
        "James reading, or with neither (or can it not be told from the passage)? Answer on the "
        "first line with exactly one word, SECOND, KJV or NEITHER, then one sentence of reason."
    )


def kjv_texts() -> dict[tuple[int, int], str]:
    res = {}
    for line in isaiah.KJV.read_text(encoding="utf-8").splitlines():
        v = json.loads(line)
        if v["book"] == "ISA":
            res[(v["chapter"], v["verse"])] = v["text"]
    return res


def jobs(cfg: dict) -> dict:
    """Locate both witnesses, build every question (private) and the located ids (public)."""
    d = settings(cfg)
    isa = isaiah.Isaiah()
    bom = isaiah.two_sets(isaiah.bom_queries(isa, d), isa, d)["strict"]
    real = bom["readings"]
    quoted = {isa.where[p] for p in bom["kept"] | bom["touched"]} | {
        (r["chapter"], r["verse"]) for r in real
    }
    fake, no_place = made_up(real, isa, quoted, d["draw_seed"])
    pos = positives(isa)
    kt = kjv_texts()
    tw = thomson_words(THOMSON.read_text("utf-8", "replace"), d)
    loc = thomson_locate(tw, isa, d, cfg)  # reported only: missed its bar twice (addenda A1, A2)
    texts = {"miller": checked(miller_verses(MILLER.read_text("latin-1")), isa, d),
             "brenton": checked(brenton_verses(BRENTON.read_text("utf-8")), isa, d)}  # fmt: skip
    c = d["context_words"]

    def item(kind: str, x: dict, witness: str) -> dict | None:
        ch, vs = x["chapter"], x["verse"]
        if (ch, vs) not in texts[witness]:
            return None
        passage = verse_passage(texts[witness], ch, vs)
        old = x["kjv"].split() if x["kjv"] else []
        new = x["new"].split() if x["new"] else []
        p = x.get("pos", x.get("kjv_pos"))
        view = change_view(isa, p, old, new, c)
        key = x.get("rid", x.get("kid"))
        return {
            "id": f"{witness}|{kind}|{key}",
            "prompt": prompt(isa, kt[(ch, vs)], f"{ch}:{vs}", view, witness, passage),
        }

    made, located = {}, {}
    for w in WITNESSES:
        js, miss = [], {"real": [], "made_up": [], "known": []}
        for kind, rows in (("real", real), ("made_up", fake),
                           ("known", [p for p in pos if p["witness"] == w])):  # fmt: skip
            for x in rows:
                j = item(kind, x, w)
                if j is None:
                    miss[kind].append(x.get("rid", x.get("kid")))
                else:
                    js.append(j)
        random.Random(f"{d['draw_seed']}:{w}").shuffle(js)
        made[w] = js
        located[w] = {k: {"asked": sum(1 for j in js if j["id"].split("|")[1] == k),
                          "not_located": v} for k, v in miss.items()}  # fmt: skip
        out(CARD / f"jobs_{w}.jsonl").write_text("".join(json.dumps(j) + "\n" for j in js))
    res = {
        "card": str(CARD / "card.md"),
        "real_changes": len(real),
        "made_up_changes": len(fake),
        "real_with_no_made_up_place": no_place,
        "made_up": [
            {k: x[k] for k in ("rid", "ref", "kind", "kjv", "new", "italic")} for x in fake
        ],  # fmt: skip
        "thomson_locator": {k: v for k, v in loc.items() if k != "at"}
        | {
            "used": False,
            "why": "missed the 90% in-order bar twice (card addenda A1, A2); "
            "Brenton's numbered Septuagint is the Greek witness instead",
        },
        "verses_checked": {w: len(v) for w, v in texts.items()},
        "located": located,
    }
    out(LOCATED).write_text(json.dumps(res, indent=1) + "\n")
    return res


# ------------------------------------------------------------------------------ the control
# Card addendum A3 (post hoc): sensible English revisions with no ancient source, Webster 1833.
WEBSTER = FAST / "sources" / "translation" / "engwebster" / "extracted" / "engwebster_vpl.txt"
SPELLING = [("our", "or"), ("ence", "ense"), ("shew", "show"), ("nought", "naught")]


def spelling_only(old: str, new: str) -> bool:
    a, b = old.replace(" ", ""), new.replace(" ", "")
    for x, y in SPELLING:
        a, b = a.replace(x, y), b.replace(x, y)
    return a == b


def webster_changes(isa: isaiah.Isaiah, raw: str) -> list[dict]:
    """Webster's word-level changes to the King James Isaiah, spelling apart, each placed on the
    King James word list as the book's changes are."""
    from difflib import SequenceMatcher

    res = []
    for line in raw.splitlines():
        m = re.match(r"ISA (\d+):(\d+) (.*)", line)
        if not m:
            continue
        ch, vs = int(m.group(1)), int(m.group(2))
        if (ch, vs) not in isa.verse_words:
            continue
        start = isa.where.index((ch, vs))
        a = isa.words[start : start + isa.where.count((ch, vs))]
        b = isaiah.tokens(m.group(3))
        for op, i1, i2, j1, j2 in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            old, new = " ".join(a[i1:i2]), " ".join(b[j1:j2])
            if spelling_only(old, new):
                continue
            kind = {"replace": "changed", "delete": "dropped", "insert": "added"}[op]
            italic = any(isa.italic[x] for x in range(start + i1, start + i2))
            res.append({"chapter": ch, "verse": vs, "pos": start + i1, "kjv": old, "new": new,
                        "kind": kind, "italic": italic})  # fmt: skip
    return res


def control_jobs(cfg: dict) -> dict:
    """300 of Webster's changes (seeded), asked of both witnesses as the book's were."""
    d = settings(cfg)
    isa = isaiah.Isaiah()
    allc = webster_changes(isa, WEBSTER.read_text("utf-8"))
    rng = random.Random(f"{d['draw_seed']}:webster")
    pick = rng.sample(allc, min(d["control_sample"], len(allc)))
    for n, x in enumerate(pick):
        x["wid"] = n
    kt = kjv_texts()
    texts = {"miller": checked(miller_verses(MILLER.read_text("latin-1")), isa, d),
             "brenton": checked(brenton_verses(BRENTON.read_text("utf-8")), isa, d)}  # fmt: skip
    made: dict[str, int] = {}
    for w in WITNESSES:
        js = []
        for x in pick:
            if (x["chapter"], x["verse"]) not in texts[w]:
                continue
            old = x["kjv"].split() if x["kjv"] else []
            new = x["new"].split() if x["new"] else []
            view = change_view(isa, x["pos"], old, new, d["context_words"])
            ch, vs = x["chapter"], x["verse"]
            passage = verse_passage(texts[w], ch, vs)
            q = prompt(isa, kt[(ch, vs)], f"{ch}:{vs}", view, w, passage)
            js.append({"id": f"{w}|webster|{x['wid']}", "prompt": q})
        random.Random(f"{d['draw_seed']}:webster:{w}").shuffle(js)
        out(CARD / f"jobs_{w}_webster.jsonl").write_text("".join(json.dumps(j) + "\n" for j in js))
        made[w] = len(js)
    res = {"webster_changes": len(allc), "drawn": len(pick), "asked": made,
           "changes": [{k: x[k] for k in ("wid", "chapter", "verse", "kind", "kjv", "new",
                                           "italic")} for x in pick]}  # fmt: skip
    out(CONTROL_LOCATED).write_text(json.dumps(res, indent=1) + "\n")
    return res


CONTROL_LOCATED = isaiah.OUT / "witnesses_webster.json"


# ------------------------------------------------------------------------------ scoring
def answers_of(path: Path) -> dict[str, str | None]:
    return {r["id"]: parse(r["reply"]) for r in (_load(path) if path.exists() else [])}


def answers_for(w: str) -> dict[str, str | None]:
    """A witness's first-reading answers: the main file and the parts it was split into for
    parallel runs (``answers_<w>_part<n>.jsonl``); unreadable replies kept aside are not read."""
    res: dict[str, str | None] = {}
    for f in sorted(CARD.glob(f"answers_{w}*.jsonl")):
        if "unreadable" not in f.name:
            res |= {k: v for k, v in answers_of(f).items() if v}
    return res


def jobs_for(w: str) -> list[dict]:
    """A witness's questions: the book's and made-up changes, and the Webster control if built."""
    web = CARD / f"jobs_{w}_webster.jsonl"
    return _load(CARD / f"jobs_{w}.jsonl") + (_load(web) if web.exists() else [])


def rate(xs: list[str | None], what: str = "SECOND") -> dict:
    got = [x for x in xs if x]
    return {"asked": len(xs), "answered": len(got), "second": got.count("SECOND"),
            "kjv": got.count("KJV"), "neither": got.count("NEITHER"),
            "share": round(got.count(what) / len(got), 4) if got else None}  # fmt: skip


def compare(real: list[str | None], fake: list[str | None]) -> dict:
    a, b = rate(real), rate(fake)
    p = fisher_greater(a["second"], a["answered"] - a["second"], b["second"],
                       b["answered"] - b["second"])  # fmt: skip
    return {"real": a, "made_up": b, "p_real_above_made_up": round(p, 6)}


def score_witness(w: str, ans: dict, readings: dict[int, dict], fake: dict[int, dict],
                  d: dict) -> dict:  # fmt: skip
    ids = [j["id"] for j in _load(CARD / f"jobs_{w}.jsonl")]
    wpath = CARD / f"jobs_{w}_webster.jsonl"
    ids_web = [j["id"] for j in _load(wpath)] if wpath.exists() else []
    open_ = [i for i in ids if not ans.get(i)]
    known = [ans.get(i) for i in ids if i.split("|")[1] == "known"]
    made = [ans.get(i) for i in ids if i.split("|")[1] == "made_up"]
    chk = {"known_positives": len(known),
           "known_answered_second": round(known.count("SECOND") / len(known), 4) if known
           else None,
           "made_up_answered_not_second": round(1 - made.count("SECOND") / len(made), 4)
           if made else None,
           "bars": {"known_second": d["bar_known_second"],
                    "made_up_not_second": d["bar_made_up_not_second"]},
           "open": len(open_)}  # fmt: skip
    chk["passed"] = bool(
        not open_ and known and made
        and chk["known_answered_second"] >= d["bar_known_second"]
        and chk["made_up_answered_not_second"] >= d["bar_made_up_not_second"]
    )  # fmt: skip
    res: dict = {"check": chk}
    if not chk["passed"]:
        res["stopped"] = "the judge's known-answer check is not passed or not complete"
        return res

    def ans_of(kind: str, keep=lambda x: True, table=None) -> list[str | None]:
        return [ans.get(f"{w}|{kind}|{k}") for k, x in table.items()
                if f"{w}|{kind}|{k}" in ids and keep(x)]  # fmt: skip

    res["all"] = compare(ans_of("real", table=readings), ans_of("made_up", table=fake))
    res["by_kind"] = {
        k: compare(ans_of("real", lambda x, k=k: x["kind"] == k, readings),
                   ans_of("made_up", lambda x, k=k: x["kind"] == k, fake))
        for k in ("changed", "dropped", "added")
    }  # fmt: skip
    res["by_italic"] = {
        name: compare(ans_of("real", lambda x, v=v: x["italic"] == v, readings),
                      ans_of("made_up", lambda x, v=v: x["italic"] == v, fake))
        for name, v in (("italic", True), ("not_italic", False))
    }  # fmt: skip
    web = [ans.get(i) for i in ids_web if i.startswith(f"{w}|webster|")]
    if web and all(web):
        res["webster_control"] = {
            "webster": rate(web),
            "p_real_above_webster": round(fisher_greater(
                res["all"]["real"]["second"],
                res["all"]["real"]["answered"] - res["all"]["real"]["second"],
                rate(web)["second"], rate(web)["answered"] - rate(web)["second"]), 6),
            "p_webster_above_made_up": round(fisher_greater(
                rate(web)["second"], rate(web)["answered"] - rate(web)["second"],
                res["all"]["made_up"]["second"],
                res["all"]["made_up"]["answered"] - res["all"]["made_up"]["second"]), 6),
        }  # fmt: skip
    elif web:
        res["webster_control"] = {"state": "not complete", "open": web.count(None)}
    res["real_second"] = sorted(
        (k for k in readings if ans.get(f"{w}|real|{k}") == "SECOND"), key=int
    )
    return res


def score(cfg: dict) -> dict:
    d = settings(cfg)
    isa = isaiah.Isaiah()
    bom = isaiah.two_sets(isaiah.bom_queries(isa, d), isa, d)["strict"]
    readings = {
        r["rid"]: {"ref": r["ref"], "kind": r["kind"], "kjv": r["kjv"], "new": r["new"],
                   "italic": any(r["kjv_italic"])}
        for r in bom["readings"]
    }  # fmt: skip
    loc = json.loads(LOCATED.read_text())
    fake = {x["rid"]: x for x in loc["made_up"]}
    ans = {}
    for w in WITNESSES:
        ans |= answers_for(w)
    res: dict = {
        "judging": f"simulated judging by an AI model (lab.judge, model {d['model']}); the Book "
        "of Mormon is not named in the question",
        "card": loc["card"],
        "real_changes": loc["real_changes"],
        "made_up_changes": loc["made_up_changes"],
        "thomson_locator": loc["thomson_locator"],
        "located": loc["located"],
        "witnesses": {w: score_witness(w, ans, readings, fake, d) for w in WITNESSES},
    }
    both = [k for k in readings
            if all(ans.get(f"{w}|real|{k}") == "SECOND" for w in WITNESSES)]  # fmt: skip
    res["real_second_in_both"] = [{"rid": k, **{x: readings[k][x] for x in
                                   ("ref", "kind", "kjv", "new")}} for k in both]  # fmt: skip
    res["real_second_by_witness"] = {
        w: [{"rid": k, **{x: readings[k][x] for x in ("ref", "kind", "kjv", "new")}}
            for k in res["witnesses"][w].get("real_second", [])]
        for w in WITNESSES
    }  # fmt: skip
    sec = _second_reading(ans, d)
    if sec:
        res["second_reading"] = sec
    return res


# ------------------------------------------------------------------------------ second reading
def kappa(a: list[bool], b: list[bool]) -> float | None:
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return round((po - pe) / (1 - pe), 4) if pe < 1 else None


def second_jobs(cfg: dict) -> dict:
    """Every SECOND answer and as many others, by seed, asked again blind (opus)."""
    d = settings(cfg)
    first = {}
    prompts = {}
    for w in WITNESSES:
        first |= answers_for(w)
        prompts |= {j["id"]: j["prompt"] for j in jobs_for(w)}
    yes = sorted(i for i, a in first.items() if a == "SECOND" and i.split("|")[1] != "known")
    rest = sorted(i for i, a in first.items() if a and a != "SECOND"
                  and i.split("|")[1] != "known")  # fmt: skip
    rng = random.Random(f"{d['draw_seed']}:second")
    pick = yes + rng.sample(rest, min(len(yes), len(rest)))
    rng.shuffle(pick)
    out(CARD / "jobs_second.jsonl").write_text(
        "".join(json.dumps({"id": i, "prompt": prompts[i]}) + "\n" for i in pick)
    )
    return {"second": len(yes), "others": len(pick) - len(yes), "jobs": len(pick)}


def _second_reading(first: dict, d: dict) -> dict | None:
    files = [f for f in sorted(CARD.glob("answers_second*.jsonl")) if "unreadable" not in f.name]
    if not files:
        return None
    ids = [j["id"] for j in _load(CARD / "jobs_second.jsonl")]
    two: dict[str, str | None] = {}
    for f in files:  # the answers file and its parallel parts
        two |= {k: v for k, v in answers_of(f).items() if v}
    both = [i for i in ids if first.get(i) and two.get(i)]
    a = [first[i] == "SECOND" for i in both]
    b = [two[i] == "SECOND" for i in both]
    res = {"model": d["second_model"], "asked": len(ids), "read_by_both": len(both),
           "open": len(ids) - len(both),
           "kappa_second_or_not": kappa(a, b),
           "agree": sum(x == y for x, y in zip(a, b, strict=True)),
           "first_second_confirmed": sum(1 for x, y in zip(a, b, strict=True) if x and y),
           "first_second": sum(a), "second_reading_second": sum(b)}  # fmt: skip
    by = {}
    for w in WITNESSES:
        real = [two[i] for i in both if i.startswith(f"{w}|real|")]
        fake = [two[i] for i in both if i.startswith(f"{w}|made_up|")]
        web = [two[i] for i in both if i.startswith(f"{w}|webster|")]
        if real and fake:
            by[w] = {"note": "items both models read only (all first-reading SECONDs and an "
                     "equal draw of the rest), so the shares are not the population's",
                     **compare(real, fake), "webster": rate(web)}  # fmt: skip
    # each first-reading SECOND kept only if the second model agrees: the population shares
    res["second_confirmed_by_witness"] = {}
    for w in WITNESSES:
        row = {}
        for kind in ("real", "made_up", "webster"):
            ids_k = [j["id"] for j in jobs_for(w) if j["id"].split("|")[1] == kind]
            got = [i for i in ids_k if first.get(i)]
            conf = sum(1 for i in got if first[i] == "SECOND" and two.get(i) == "SECOND")
            row[kind] = {"answered": len(got), "second_both": conf,
                         "share": round(conf / len(got), 4) if got else None}  # fmt: skip
        a, b, c = row["real"], row["made_up"], row["webster"]
        row["p_real_above_made_up"] = round(fisher_greater(
            a["second_both"], a["answered"] - a["second_both"],
            b["second_both"], b["answered"] - b["second_both"]), 6)  # fmt: skip
        if c["answered"]:
            row["p_real_above_webster"] = round(fisher_greater(
                a["second_both"], a["answered"] - a["second_both"],
                c["second_both"], c["answered"] - c["second_both"]), 6)  # fmt: skip
        res["second_confirmed_by_witness"][w] = row
    res["by_witness_second_model"] = by
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["jobs", "score", "second", "control"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "jobs":
        res = jobs(cfg)
        print(json.dumps({k: v for k, v in res.items() if k != "made_up"}, indent=1))
    elif a.cmd == "second":
        print(json.dumps(second_jobs(cfg), indent=1))
    elif a.cmd == "control":
        res = control_jobs(cfg)
        print(json.dumps({k: v for k, v in res.items() if k != "changes"}, indent=1))
    else:
        res = score(cfg)
        res |= config.stamp()
        out(PUBLIC).write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps(res, indent=1)[:6000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
