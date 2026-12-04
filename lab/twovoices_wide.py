"""BOM-105, the wider set: two-voice writers with at least 15,000 words in each voice (lab).

The author models' larger training amounts ran on five writers only, because the others had too
little text in one voice. This builds a wider set by BOM-99's rules (``lab.twovoices``) with
``lab.two_voices_wide.min_words`` in each voice, from BOM-99's six and BOM-101's added writers
(``lab.voiceenc_more``), extending Ellen White's and A. J. Davis's ordinary voices by chapter from
the autobiographies already held (the added chapters filtered ``prose+novision``: verse runs and
every paragraph naming a vision, dream or angel blanked). It then measures the set the earlier
ways, unchanged: function words (``lab.twovoices.run``), both style encoders
(``lab.twovoices_enc.score``) and 125M author models at the mid and larger doses from three
training slices (``lab.twovoices_alm``). Separately it puts the voice labels of every chunk read by
hand to two blind readings by two AI models (simulated judging; the owner ruled on 2026-12-04 that
a second model's reading stands in for the "two human readers" the write-up asked for). The Book
of Mormon is not read. Card, written first:
``data/private/lab/owner/2026-12-04-two-voices-wider/card.md``; settings ``lab.two_voices_wide``.
Results hold ids, line ranges and numbers; the reading jobs and answers hold text and stay in the
card's folder (private repo).

Usage::

    python -m lab.twovoices_wide set        # -> data/lab/two_voices/set_wide.json (CPU, a minute)
    python -m lab.twovoices_wide sample     # the extensions' hand-check chunks, printed only
    python -m lab.twovoices_wide embed      # Mac GPU: both study encoders on the wider set
    python -m lab.twovoices_wide run        # -> data/lab/two_voices/result_wide.json
    python -m lab.twovoices_wide plan       # author-model doses and held-out chunks (CPU)
    python -m lab.twovoices_wide train [--run R]  # Mac GPU, resumes per model
    python -m lab.twovoices_wide alm        # -> data/lab/two_voices/result_wide_author_models.json
    python -m lab.twovoices_wide jobs       # blind-reading questions -> the card's folder
    python -m lab.twovoices_wide reading    # -> data/lab/two_voices/result_label_reading.json
"""

from __future__ import annotations

import argparse
import copy
import json
import random
import re
import subprocess
from pathlib import Path

import numpy as np

from lab import twovoices as tv
from lab import twovoices_alm as ta
from lab import twovoices_enc as te
from lab import voiceenc_more as vm
from lab.paths import FAST, out
from metadata import config

SET = tv.OUT / "set_wide.json"
RESULT = tv.OUT / "result_wide.json"
ALM_RESULT = tv.OUT / "result_wide_author_models.json"
READING = tv.OUT / "result_label_reading.json"
VECS = FAST / "two_voices_wide"
ALM_WORK = FAST / "two_voices_alm_wide"
CARD = Path("data/private/lab/owner/2026-12-04-two-voices-wider")
JOBS = CARD / "jobs_reading.jsonl"
UNPARSED = Path("logs/lab")
JS = "joseph_smith"
ENCODER_AUTHORS = ("joanna_southcott", "elias_smith")  # in both encoders' training

# The extensions (line ranges [start, end) on the text split by newline, 0-based), chosen on
# 2026-12-04 by reading the tables of contents and chapter headings, before any count. Appended
# after the earlier ranges as a separate source, so the earlier chunks keep their numbers.
WHITE_ADDED = ("file", vm.SG2, [(2210, 4086), (4266, 6246), (6497, 8725)], "prose+novision")
DAVIS_ADDED = (
    "file",
    str(vm.PROPHETS / "magicstaffanaut01davigoog" / "text.txt"),
    [(2156, 3659), (3855, 4113), (4444, 6478), (6732, 7683)],
    "prose+novision",
)
EXTENDED = {
    "ellen_white": {
        "ordinary": [*vm.MORE["ellen_white"]["ordinary"], WHITE_ADDED],
        "ordinary_rule": vm.MORE["ellen_white"]["ordinary_rule"] + "; added for BOM-105's wider "
        "set: the travel and labour chapters X-XV, XVII-XXII and XXIV-XXX (chapter IX, a "
        "vision, and XXXI-XXXVII, testimonies, a vision and doctrine, left out), verse runs and "
        "every paragraph naming a vision, dream or angel blanked (filter 'novision')",
    },
    "andrew_jackson_davis": {
        "ordinary": [*vm.MORE["andrew_jackson_davis"]["ordinary"], DAVIS_ADDED],
        "ordinary_rule": vm.MORE["andrew_jackson_davis"]["ordinary_rule"] + "; added for "
        "BOM-105's wider set: chapters VIII-XXX, his youth to 1842 before 'The Dawning Light' "
        "(the trances of 1843), without XV (second sight), XVII (his mother's dream), XVIII "
        "(signs) and XXVI (strange music); verse runs and every paragraph naming a vision, dream "
        "or angel blanked (filter 'novision')",
    },
}
WRITERS = {w: {**s, **EXTENDED.get(w, {})} for w, s in vm.WRITERS.items()}

CHECKED = {
    **vm.CHECKED,
    "john_wroe": "wider set: under 15,000 words in his ordinary voice (6,009); the rest of Life "
    "and Journal (1829), read to its line 940, interleaves his first person with his "
    "companions' first-person travel narrative (W. M., S. W.) and the communications, so no "
    "more of his own narrative can be separated by the rule",
    "thomas_lake_harris": "checked 2026-12-04 from archive.org's holdings under his name: trance "
    "poems (Epic of the Starry Heaven, Lyric of the Morning Land) and Arcana of Christianity in "
    "the received voice; in his own voice only sermons, lectures and essays, not letters, "
    "journal, narrative or history: no ordinary voice by the rule",
    "richard_brothers": "wider set: scripture voice 3,745 words, under 15,000",
}

# Chunks of the extensions read by hand (``sample``) on 2026-12-04 by the AI agent, before any
# vector was computed: chunk index in the extended ordinary voice, and how many were judged to be
# in the labelled voice (BOM-99's standard). Filled in after reading.
HAND_ADDED: dict[str, dict] = {
    "ellen_white": {"chunks": [17, 20, 22, 24, 26], "in_voice": 5,
                    "note": "travel, illness and printing narrative; 20 names Satan in passing"},
    "andrew_jackson_davis": {"chunks": [16, 18, 23, 36, 37], "in_voice": 5,
                             "note": "childhood and schooling; 18 is a reflective aside"},
}  # fmt: skip


def hand() -> dict:
    res = copy.deepcopy(vm.HAND)
    for w, x in HAND_ADDED.items():
        res.setdefault(w, {})["ordinary_added"] = x
    return res


def settings(cfg: dict) -> dict:
    return cfg["lab"]["two_voices_wide"]


def build(cfg: dict) -> tuple[dict, dict]:
    """(set record, texts) with ``min_words`` raised to the wider set's."""
    c = copy.deepcopy(cfg)
    c["lab"]["two_voices"]["min_words"] = settings(cfg)["min_words"]
    vocab, _ = tv.kjv_vocab_and_grams(cfg["lab"]["two_voices"]["kjv_ngram"])
    rec, texts = tv.build_set(c, vocab, WRITERS, hand(), CHECKED)
    rec["min_words"] = settings(cfg)["min_words"]
    rec["training_overlap"] = {**te.TRAINING_OVERLAP, **vm.TRAINING_OVERLAP_MORE}
    rec["extended"] = sorted(EXTENDED)
    return rec, texts


def added_from(rec: dict, w: str) -> int:
    """Index of the first ordinary-voice chunk that comes from the added chapters."""
    words = sum(s["words"] for s in rec["writers"][w]["ordinary"]["sources"][:-1])
    return -(-words // 1000)


def sample(cfg: dict) -> None:
    t = cfg["lab"]["two_voices"]
    rec, texts = build(cfg)
    rng = random.Random(t["seed"])
    for w in EXTENDED:
        ch = tv.chunks(texts[w]["ordinary"], t["chunk_words"])
        first = added_from(rec, w)
        for i in sorted(rng.sample(range(first, len(ch)), t["handcheck"])):
            print(f"{w}:ordinary:{i}\t{' '.join(ch[i][:80])}")


# ------------------------------------------------------------------------------ measures


def embed(cfg: dict) -> None:
    _, texts = build(cfg)
    for name in cfg["lab"]["two_voices_enc"]["encoders"]:
        dest = VECS / f"vectors_{name}.npz"
        if dest.exists():
            print(f"{name}: already embedded, kept (resume)", flush=True)
            continue
        vm.embed(cfg, name, texts, dest)


def load_vectors(name: str) -> dict:
    p = VECS / f"vectors_{name}.npz"
    if not p.exists():
        raise OSError(f"{p} missing: run embed")
    z = np.load(p)
    res: dict = {}
    for k in z.files:
        if k != "_short":
            w, v = k.split("|")
            res.setdefault(w, {})[v] = z[k].astype(np.float64)
    return res


def place_without(gaps: dict, drop: tuple[str, ...]) -> dict:
    """Joseph Smith's gap index against the others' range, leaving out ``drop``."""
    per = gaps["per_writer"]
    rest = [per[w]["gap_index"][1] for w in per if w != JS and w not in drop]
    js = per[JS]["gap_index"][1]
    order = sorted([w for w in per if w not in drop], key=lambda w: -per[w]["gap_index"][1])
    return {
        "left_out": list(drop),
        "joseph_smith_gap_index": js,
        "others_range": [min(rest), max(rest)],
        "typical": min(rest) <= js <= max(rest),
        "joseph_smith_rank": order.index(JS) + 1,
        "writers": len(order),
    }


def run(cfg: dict) -> dict:
    rec, texts = build(cfg)
    groups = {w: r["group"] for w, r in rec["writers"].items()}
    res: dict = {
        "exploratory": True,
        "issue": "BOM-105",
        "card": str(CARD / "card.md"),
        "set": str(SET),
        "writers": groups,
        "words": {w: {v: r[v]["words"] for v in tv.VOICES} for w, r in rec["writers"].items()},
        "settings": {**settings(cfg), "two_voices": cfg["lab"]["two_voices"]},
        "book_of_mormon": "not read or scored",
        "not_attempted": {},
    }
    fw = tv._strip(tv.run(cfg, built=(rec, texts)))
    fw.pop("set", None)
    fw.pop("settings", None)
    if "gaps" in fw:
        fw["without_encoder_authors"] = place_without(fw["gaps"], ENCODER_AUTHORS)
    res["function_words"] = fw
    res["encoders"] = {}
    for name in cfg["lab"]["two_voices_enc"]["encoders"]:
        try:
            z = load_vectors(name)
        except OSError as e:
            res["not_attempted"][f"encoder_{name}"] = str(e)
            continue
        r = te.score({w: z[w] for w in groups}, groups, cfg)
        if "gaps" in r:
            r["without_encoder_authors"] = place_without(r["gaps"], ENCODER_AUTHORS)
        res["encoders"][name] = r
    return res


def alm_plan(cfg: dict) -> dict:
    vocab, _ = tv.kjv_vocab_and_grams(cfg["lab"]["two_voices"]["kjv_ngram"])
    return ta.plan(cfg, settings(cfg)["alm_runs"], build(cfg))


def alm(cfg: dict) -> dict:
    res = ta.run_all(cfg, alm_plan(cfg), ALM_WORK)
    res["issue"] = "BOM-105"
    res["card"] = str(CARD / "card.md")
    res["set"] = str(SET)
    res["settings"]["runs"] = settings(cfg)["alm_runs"]
    res["training_overlap"] = {**ta.TRAINING_OVERLAP, **vm.TRAINING_OVERLAP_MORE}
    res["across_slices"] = across_slices(res)
    return res


def across_slices(res: dict) -> dict:
    """Per dose: Joseph Smith's letters-model rate on his revelations, the others' range and
    his rank, in each slice (raw scores)."""
    out_: dict = {}
    for run, r in res["runs"].items():
        dose = run.split("_sl")[0]
        x = r["raw"]
        if "cross_voice" not in x:
            out_.setdefault(dose, {})[run] = {"stopped": x.get("stopped")}
            continue
        row = {}
        for d in ("ordinary_models_on_scripture_chunks", "scripture_models_on_ordinary_chunks"):
            pw = x["cross_voice"][d]["per_writer"]
            rates = {w: p["rate"] for w, p in pw.items()}
            order = sorted(rates, key=lambda w: (-(rates[w] or 0), w))
            others = [rates[w] for w in rates if w != JS]
            row[d] = {"joseph_smith": rates.get(JS), "others_range": [min(others), max(others)],
                      "rank": order.index(JS) + 1, "writers": len(order)}  # fmt: skip
        row["known_answer"] = {v: x["known_answer"][v]["macro"] for v in tv.VOICES}
        out_.setdefault(dose, {})[run] = row
    return out_


# ------------------------------------------------------------------------------ blind reading

PROMPT = """You will read a passage of about {n} words from a book printed between the 1650s and \
the 1860s. Spelling and OCR errors are not the writer's. Decide which of two voices it is \
written in.

SCRIPTURE voice: written as scripture. The words of God or the Lord given to the writer, a \
revelation, prophecy, vision or trance utterance, or a narrative written in imitation of the King \
James Bible's style (chapters and verses, "and it came to pass", "thou" and "saith").

ORDINARY voice: the writer's own everyday prose: a letter, journal, autobiography, travel \
narrative, account of events or history, in the plain prose of the writer's day (quotations from \
the Bible or from others may appear inside it).

Passage:
\"\"\"
{text}
\"\"\"

Answer in one or two sentences, then end with exactly one line: ANSWER: SCRIPTURE, ANSWER: \
ORDINARY or ANSWER: UNSURE."""

ANSWER = re.compile(r"ANSWER:\s*\**\s*(SCRIPTURE|ORDINARY|UNSURE)\b", re.I)


def reading_items(cfg: dict, rec: dict, texts: dict) -> list[dict]:
    """Every hand-read chunk of the wider set and of BOM-99's set (Wroe included): id, writer,
    voice label, chunk index, the hand reading's count for its writer-voice."""
    t = cfg["lab"]["two_voices"]
    vocab, _ = tv.kjv_vocab_and_grams(t["kjv_ngram"])
    old, otexts = tv.build_set(cfg, vocab, WRITERS, hand(), CHECKED)
    items = []
    for w, r in old["writers"].items():
        for key, x in r.get("hand_checked", {}).items():
            v = "ordinary" if key == "ordinary_added" else key
            src = texts if key == "ordinary_added" else otexts
            ch = tv.chunks(src[w][v], t["chunk_words"])
            for i in x["chunks"]:
                items.append({"id": f"{w}|{v}|{i}", "writer": w, "label": v, "chunk": i,
                              "hand": key, "_text": " ".join(ch[i])})  # fmt: skip
    return items


def jobs(cfg: dict) -> int:
    s = settings(cfg)
    rec, texts = build(cfg)
    items = reading_items(cfg, rec, texts)
    rows = []
    for it in sorted(items, key=lambda x: x["id"]):
        words = it["_text"].split()[: s["reading_words"]]
        rows.append({"id": it["id"], "prompt": PROMPT.format(n=len(words), text=" ".join(words))})
    out(JOBS).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(f"{len(rows)} questions -> {JOBS}")
    return 0


def parse(reply: str) -> str | None:
    m = ANSWER.findall(reply or "")
    return m[-1].lower() if m else None


def kappa(a: list[str], b: list[str]) -> float | None:
    """Cohen's kappa between two lists of labels."""
    if not a:
        return None
    cats = sorted(set(a) | set(b))
    n = len(a)
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return round((po - pe) / (1 - pe), 3) if pe < 1 else None


def reading(cfg: dict) -> dict:
    s = settings(cfg)
    rec, texts = build(cfg)
    items = {it["id"]: it for it in reading_items(cfg, rec, texts)}
    say = {"scripture": "prophetic", "ordinary": "ordinary", "unsure": "unsure"}
    got: dict[str, dict[str, str]] = {}
    res: dict = {
        "exploratory": True,
        "issue": "BOM-105",
        "card": str(CARD / "card.md"),
        "simulated": "simulated judging by an AI model: two blind readings by two models, not "
        "people (owner's ruling 2026-12-04)",
        "settings": s,
        "items": len(items),
        "models": {},
    }
    for m in s["reading_models"]:
        p = CARD / f"answers_{m}.jsonl"
        rows = (
            [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []
        )
        bad = []
        got[m] = {}
        for r in rows:
            a = parse(r["reply"])
            if a is None:
                bad.append({"id": r["id"], "reply": r["reply"][:2000]})
            elif r["id"] in items:
                got[m][r["id"]] = say[a]
        log = UNPARSED / f"two_voices_reading_unparsed_{m}.jsonl"
        if bad:
            out(log).write_text("".join(json.dumps(b, ensure_ascii=False) + "\n" for b in bad))
        elif log.exists():
            log.unlink()
        ids = sorted(got[m])
        lab = [items[i]["label"] for i in ids]
        ans = [got[m][i] for i in ids]
        per: dict = {}
        for i in ids:
            k = f"{items[i]['writer']}|{items[i]['label']}"
            d = per.setdefault(k, {"chunks": 0, "agree": 0, "unsure": 0})
            d["chunks"] += 1
            d["agree"] += got[m][i] == items[i]["label"]
            d["unsure"] += got[m][i] == "unsure"
        res["models"][m] = {
            "answered": len(ids),
            "unreadable_open": len(bad),
            "missing": len(items) - len(ids),
            "agree_with_label": sum(x == y for x, y in zip(lab, ans, strict=True)),
            "share": round(sum(x == y for x, y in zip(lab, ans, strict=True)) / len(ids), 3)
            if ids
            else None,
            "unsure": ans.count("unsure"),
            "kappa_with_label": kappa(lab, ans),
            "per_writer_voice": per,
        }
    a, b = s["reading_models"][:2]
    both = sorted(set(got.get(a, {})) & set(got.get(b, {})))
    res["between_models"] = {
        "items": len(both),
        "same_answer": sum(got[a][i] == got[b][i] for i in both),
        "kappa": kappa([got[a][i] for i in both], [got[b][i] for i in both]),
    }
    flags = []
    for k in sorted({f"{it['writer']}|{it['label']}" for it in items.values()}):
        counts = [res["models"][m]["per_writer_voice"].get(k, {}).get("agree", 0)
                  for m in s["reading_models"]]  # fmt: skip
        if all(c < s["reading_flag_below"] for c in counts):
            flags.append({"writer_voice": k, "agree": counts})
    res["flagged_labels"] = flags
    hand_rows = {}
    for it in items.values():
        k = f"{it['writer']}|{it['label']}|{it['hand']}"
        hc = rec["writers"].get(it["writer"], {}).get("hand_checked", {}).get(it["hand"])
        if hc is None:
            hc = vm.HAND.get(it["writer"], {}).get(it["hand"])
        d = hand_rows.setdefault(
            k,
            {
                "hand_in_voice": hc["in_voice"] if hc else None,
                "chunks": 0,
                **{m: 0 for m in s["reading_models"]},
            },
        )
        d["chunks"] += 1
        for m in s["reading_models"]:
            d[m] += got[m].get(it["id"]) == it["label"]
    res["against_hand_reading"] = hand_rows
    return res


def _commit() -> str:
    return subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True,
                          text=True).stdout.strip()  # fmt: skip


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["set", "sample", "embed", "run", "plan", "train", "alm",
                                    "jobs", "reading"])  # fmt: skip
    ap.add_argument("--run", help="train: one run of lab.two_voices_wide.alm_runs")
    ap.add_argument("--limit", type=int, help="train: stop after this many new models")
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "sample":
        sample(cfg)
        return 0
    if a.cmd == "embed":
        embed(cfg)
        return 0
    if a.cmd == "plan":
        print(json.dumps(ta.plan_summary(alm_plan(cfg)), indent=1))
        return 0
    if a.cmd == "train":
        return ta.train(cfg, a.run, a.limit, alm_plan(cfg), ALM_WORK)
    if a.cmd == "jobs":
        return jobs(cfg)
    if a.cmd == "set":
        rec, _ = build(cfg)
        res, path = rec, SET
        print(json.dumps({w: [r["prophetic"]["words"], r["ordinary"]["words"]]
                          for w, r in rec["writers"].items()}, indent=1))  # fmt: skip
        print("too little text:", rec["too_little_text"], "not attempted:", rec["not_attempted"])
    elif a.cmd == "run":
        res, path = run(cfg), RESULT
    elif a.cmd == "alm":
        res, path = alm(cfg), ALM_RESULT
    else:
        res, path = reading(cfg), READING
        print(json.dumps({m: {k: v for k, v in r.items() if k != "per_writer_voice"}
                          for m, r in res["models"].items()}, indent=1))  # fmt: skip
        print("between models:", res["between_models"], "flagged:", res["flagged_labels"])
    res["config_sha256"] = config.sha256_of_config()
    res["commit"] = _commit()
    out(path).write_text(json.dumps(res, indent=1) + "\n")
    print("->", path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
