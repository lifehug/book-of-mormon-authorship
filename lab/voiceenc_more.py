"""BOM-101: the voice-trained encoder's kept snapshots on more never-seen writers (lab).

BOM-101's fine-tune (``lab.voiceenc``) failed its card's rule on BOM-99's six writers; seen after
the rule, it did better on the four writers no encoder had trained on (0.71 against 0.66). This
scores that lead on more such writers, nothing trained. The writers are found by BOM-99's own rules
(``lab.twovoices``: the voice definitions, ``min_words`` per voice after cleaning, splits by
volume, verse runs and hand-read line ranges, five chunks per side read by hand) and added as a
separate extended set, so the six stay rerunnable as they were: ``WRITERS`` is the six plus
``MORE``. Every candidate looked at, with why it is in or out and its word counts where measured,
is ``CHECKED`` (and in the set file). Each encoder (BOM-30's, the second, and every kept snapshot of
the fine-tune) embeds every chunk the same way as ``lab.twovoices_enc``; per encoder the scores are
``lab.twovoices_enc.score`` (within-voice check, cross-voice attribution, gap index) plus the
cross-voice macro over all writers, the never-seen writers and the new ones, with paired resampling
intervals against the second encoder. The Book of Mormon is not read. Card, written first:
``data/private/lab/owner/2026-12-02-voice-encoder-more-writers/card.md``; settings
``lab.voice_encoder_more`` (and ``lab.two_voices``). The set and result hold ids, line ranges and
numbers; vectors stay under ``data/corpus/lab/voice_encoder/eval/more/``.

Usage::

    python -m lab.voiceenc_more set                 # -> data/lab/two_voices/set_more.json
    python -m lab.voiceenc_more sample              # hand-check chunks of the new writers (printed)
    python -m lab.voiceenc_more embed [--encoder E] # Mac GPU; every encoder, or one
    python -m lab.voiceenc_more score               # -> data/lab/two_voices/result_..._more.json
"""

from __future__ import annotations

import argparse
import json
import random
import subprocess
from pathlib import Path

import numpy as np

from lab import twovoices as tv
from lab import twovoices_enc as te
from lab import voiceenc as ve
from lab import voiceenc_eval as vev
from lab.paths import FAST, out
from metadata import config

SET = tv.OUT / "set_more.json"
RESULT = tv.OUT / "result_voice_encoder_more.json"
SIX_VOICE = "six_voice.npz"  # lab.voiceenc_eval's vectors of the six under the fine-tune
PROPHETS = tv.PROPHETS
RECEIVED = FAST / "sources" / "received"
SG1 = str(PROPHETS / "B-001-001-873" / "text.txt")
SG2_ITEM = "WhiteEllen.MyChristianExperienceViewsAndLabors.SpiritualGiftsVol2"
SG2 = str(PROPHETS / SG2_ITEM / "text.txt")
BLAKE_LETTERS = str(PROPHETS / "lettersofwilliam00blak" / "text.txt")

# Candidates that met the rules when read on 2026-12-02 (line ranges [start, end) on the text split
# by newline, 0-based; chosen by reading, never by the measured words). Brothers is specified so
# that the set's own rule counts him: his vision accounts fall under ``min_words``.
MORE: dict[str, dict] = {
    "ellen_white": {
        "group": "prophetic",
        "scribes": "wrote her visions and her life herself; published by her husband James White; "
        "the 1858 text is a modern retyping (earlysda.com) whose foreword, word list and "
        "chapter-end Bible references are not hers and are left out",
        "prophetic": [("file", SG1, [(550, 10**9)], "refs")],
        "prophetic_rule": "Spiritual Gifts vol. 1, The Great Controversy (1858): chapters 1-41, "
        "the visions as she wrote them ('I saw', 'I was shown'); the editor's front matter and "
        "Bible-reference notes dropped",
        "ordinary": [
            ("file", SG2, [(180, 558), (706, 1111), (4085, 4265)], None),
            ("file", SG2, [(6245, 6496)], "prose"),
        ],
        "ordinary_rule": "Spiritual Gifts vol. 2, My Christian Experience, Views and Labors "
        "(1860): chapters I-V (her life before her first vision of December 1844) without her "
        "two dreams of 1842 (lines 558-706); chapter XVI (return to Connecticut, her child's "
        "illness); chapter XXIII (removal to Rochester, with her letter of 16 April 1852; a poem "
        "dropped as verse)",
    },
    "andrew_jackson_davis": {
        "group": "prophetic",
        "scribes": "The Principles of Nature was spoken in trance (1845-46) and taken down by his "
        "scribe William Fishbough; The Magic Staff he wrote himself",
        "prophetic": [
            ("file", str(RECEIVED / "principlesofnatu00davi" / "text.txt"), [(6982, 33449)], None)
        ],
        "prophetic_rule": "The Principles of Nature, Her Divine Revelations (1847), Part II, 'The "
        "Revelation': the trance lectures, presented as what he saw in the 'superior condition'; "
        "the scribe's footnotes not removed; Parts I and III and the scribe's introduction left "
        "out",
        "ordinary": [
            (
                "file",
                str(PROPHETS / "magicstaffanaut01davigoog" / "text.txt"),
                [(891, 2155)],
                "prose",
            )
        ],
        "ordinary_rule": "The Magic Staff, an autobiography (1857): chapters I-VII, his childhood "
        "before any vision or trance; quoted verse dropped",
    },
    "william_blake": {
        "group": "prophetic",
        "scribes": "engraved and printed by himself; he wrote that Jerusalem was 'dictated' to "
        "him; the 1904 Maclagan and Russell edition of Jerusalem, the 1906 Russell edition of the "
        "letters",
        "prophetic": [
            (
                "file",
                str(PROPHETS / "jerusalemeditedb00blakuoft" / "text.txt"),
                [(537, 1998), (2158, 3745), (3878, 5528), (5674, 7110)],
                None,
            )
        ],
        "prophetic_rule": "Jerusalem, the Emanation of the Giant Albion (1804-1820): the four "
        "chapters of the poem, which he says was dictated to him by the Saviour; his prose "
        "addresses To the Public, To the Jews, To the Deists and To the Christians, and the "
        "editors' introduction and notes, left out",
        "ordinary": [
            (
                "file",
                BLAKE_LETTERS,
                [
                    (3048, 3132),
                    (3162, 3821),
                    (3911, 4089),
                    (4170, 4554),
                    (4579, 6336),
                    (6472, 8192),
                    (8262, 8465),
                    (8622, 8804),
                    (8911, 9804),
                    (9946, 9983),
                ],
                "prose+narrow",
            )  # fmt: skip
        ],
        "ordinary_rule": "The Letters of William Blake (1906): his own letters, 1783-1827; the "
        "letters by others printed among them (Flaxman, Cosway, Mrs Blake, Butts, Hayley, Cromek, "
        "Cumberland, Linnell), Tatham's Life, the introduction and the index left out; the "
        "editor's footnotes dropped by line width (filter 'narrow'); verse in the letters dropped",
    },
    "richard_brothers": {
        "group": "prophetic",
        "scribes": "printed in his lifetime",
        "prophetic": [
            (
                "door",
                "tcp:N21569",
                [
                    (672, 684),
                    (705, 711),
                    (1484, 1491),
                    (1496, 1501),
                    (1502, 1504),
                    (1511, 1513),
                    (1596, 1614),
                    (1627, 1647),
                    (1652, 1657),
                    (1682, 1687),
                ],
                None,
            )  # fmt: skip
        ],
        "prophetic_rule": "A Revealed Knowledge of the Prophecies and Times, Books 1 and 2 (TCP "
        "N21569, 1795): only the paragraphs that narrate his visions or give the Lord's words to "
        "him (the sections headed VISIONS and the visions of Book 1); his exposition of Daniel and "
        "Revelation and the Bible chapters he prints left out",
        "ordinary": [
            (
                "door",
                "internet_archive:bim_eighteenth-century_a-letter-from-mr-brothe_brothers-richard_1798",
                None,
                None,
            )
        ],
        "ordinary_rule": "A Letter from Mr. Brothers to Miss Cott (1798): a printed letter in his "
        "own voice (the library copy's OCR is readable; BOM-99 judged another copy unreadable)",
    },
}

WRITERS: dict[str, dict] = {
    **{w: s for w, s in tv.SPEC.items() if w not in tv.EXCLUDED_AFTER_CHECK},
    **MORE,
}

# Every other candidate looked at on 2026-12-02 (BOM-99's fifteen, the card's "Next" list, the
# issue's unchecked names, the library's seventeenth-century prophets and the Bible-style books),
# with why each is out. Word counts are whitespace words of the whole holding unless said.
CHECKED = {
    **{w: f"as BOM-99: {why}" for w, why in tv.LEFT_OUT.items() if w != "richard_brothers"},
    "edward_burrough": "as BOM-99: left out after its known-answer check (post hoc); not re-added",
    "james_nayler": "voices not separable by the rule: 49 tracts held (TCP), read at their "
    "openings; nearly all are controversy and exhortation in his own voice; only The Power "
    "and Glory of the Lord (1653; 11,052 words in all) speaks in the Lord's voice in part; his "
    "letters run 1,300-4,200 words each; A True Narrative (25,296) is others' record of his "
    "examination",
    "arise_evans": "voices not separable by the rule: 12 tracts (TCP, about 107,000 words) mix "
    "vision accounts with petition and exposition; his autobiography (An Eccho to the Voice "
    "from Heaven, 1652) is not held",
    "thomas_tany": "no ordinary voice: his one tract in his own voice (The Nations Right in Magna "
    "Charta, 4,821) is a political tract, not letters, journal, narrative or history",
    "abiezer_coppe": "too little ordinary text: A Fiery Flying Roll (7,621, a word from the Lord) "
    "against a Remonstrance of 2,163",
    "eleanor_davies": "7 tracts, 15,569 words in all, prophecy and petition; no ordinary voice of "
    "5,000 words",
    "mary_cary": "prophecy exposition (130,561 words in 3 books), not the Lord's words or visions",
    "sarah_wight": "one letter (14,030); her trance sayings were taken down by Henry Jessey in a "
    "book not held",
    "katharine_evans_sarah_cheevers": "two writers in one book",
    "jesse_denson": "Bible-style Chronicles of Andrew (8,134) only; no ordinary text held",
    "john_leacock": "Bible-style First Book of the American Chronicles (14,886); his other work "
    "held is a play, not letters, journal, narrative or history",
    "horace_walpole": "Bible-style Book of Preferment is 2,912 words, under min_words",
    "timothy_dwight": "The Conquest of Canaan is an epic in heroic couplets, not King James "
    "imitation",
    "robert_dodsley": "an author of the second encoder's training (25 works): not never-seen",
    "lodowick_muggleton": "an author of the second encoder's training: not never-seen",
    "john_reeve": "an author of the second encoder's training: not never-seen",
    "jane_lead": "an author of the second encoder's training: not never-seen",
    "george_fox_encoder": "also an author of the second encoder's training (7 works)",
    "james_strang_book_of_the_law": "The Book of the Law of the Lord: the only scan found is a "
    "1948 printing in the Internet Archive lending library (access restricted), not freely "
    "offered; Strang stays out as in BOM-99",
    "william_stainton_moses": "Spirit Teachings (held) is the spirit voice; his own-voice books "
    "are treatises (Spirit Identity, Psychography), not letters, journal, narrative or history",
    "pearl_curran": "Patience Worth's dictated novels are held; her own writing is not held",
    "levi_dowling": "The Aquarian Gospel (held) only; no ordinary text",
    "william_miller": "prophecy exposition, not the Lord's words or visions",
    "robert_matthews": "no writing of his own located (his story is told by W. L. Stone)",
    "jacob_cochran": "no writing located",
    "thomas_lake_harris": "not checked in this pass",
}

# Chunks read by hand (``sample``) on 2026-12-02 by the AI agent, before any vector was computed,
# by chunk index, with how many were judged in the labelled voice (BOM-99's standard).
HAND_MORE: dict[str, dict] = {
    "ellen_white": {
        "prophetic": {
            "chunks": [18, 24, 28, 33, 37],
            "in_voice": 5,
            "note": "all inside the vision narrative; 18 retells Acts 9 within it",
        },
        "ordinary": {"chunks": [0, 1, 3, 5, 6], "in_voice": 5, "note": "6 holds her 1852 letter"},
    },
    "andrew_jackson_davis": {
        "prophetic": {
            "chunks": [32, 34, 79, 108, 220],
            "in_voice": 3,
            "note": "32, 34, 220 describe what he sees (other planets, the spheres); 79 and 108 "
            "read as plain exposition (natural history, mythology) inside the trance lectures",
        },
        "ordinary": {"chunks": [1, 2, 3, 6, 7], "in_voice": 5, "note": "3 has OCR misreadings"},
    },
    "william_blake": {
        "prophetic": {"chunks": [5, 19, 35, 37, 42], "in_voice": 5},
        "ordinary": {
            "chunks": [1, 3, 9, 11, 22],
            "in_voice": 5,
            "note": "9 keeps a footnote fragment ('see note')",
        },
    },
}
HAND = {**tv.HAND_CHECKED, **HAND_MORE}

TRAINING_OVERLAP_MORE = {
    "ellen_white": "none: after 1830; not in the catalog, the backbone's training set or any "
    "encoder's authors",
    "andrew_jackson_davis": "none: after 1830; not in the catalog or any training",
    "william_blake": "none: the poet is no encoder author ('blake, william' is not in either "
    "encoder's author list); the one 'blake, william' volume in the backbone's training is "
    "another man's 1810 book on exchange; Jerusalem and the letters are 1904 and 1906 editions",
}


def build(cfg: dict) -> tuple[dict, dict]:
    vocab, _ = tv.kjv_vocab_and_grams(cfg["lab"]["two_voices"]["kjv_ngram"])
    rec, texts = tv.build_set(cfg, vocab, WRITERS, HAND, CHECKED)
    rec["new_writers"] = [w for w in MORE if w in rec["writers"]]
    rec["training_overlap"] = {**te.TRAINING_OVERLAP, **TRAINING_OVERLAP_MORE}
    return rec, texts


def sample(cfg: dict) -> None:
    """``lab.twovoices.sample`` for the new writers: the first 60 words of ``handcheck`` random
    chunks per writer and voice, printed only."""
    t = cfg["lab"]["two_voices"]
    _, texts = build(cfg)
    rng = random.Random(t["seed"])
    for w in MORE:
        if w not in texts:
            continue
        for v in tv.VOICES:
            ch = tv.chunks(texts[w][v], t["chunk_words"])
            for i in sorted(rng.sample(range(len(ch)), min(t["handcheck"], len(ch)))):
                print(f"{w}:{v}:{i}\t{' '.join(ch[i][:60])}")


# ---------------------------------------------------------------- encoders and vectors


def settings(cfg: dict) -> dict:
    return cfg["lab"]["voice_encoder_more"]


def encoders(cfg: dict) -> dict[str, Path]:
    """BOM-30's and the second encoder, then every kept snapshot of the fine-tune."""
    run = ve.home(cfg) / "run"
    olds = {k: Path(p) for k, p in cfg["lab"]["two_voices_enc"]["encoders"].items()}
    return {**olds, **{s: run / f"{s}.pt" for s in settings(cfg)["snapshots"]}}


def vecdir(cfg: dict) -> Path:
    return ve.home(cfg) / "eval" / "more"


def embed(cfg: dict, name: str, texts: dict | None = None, dest: Path | None = None,
          path: Path | None = None) -> Path:  # fmt: skip
    """Every chunk of the extended set (or of ``texts``) under one encoder
    (``lab.twovoices_enc.embed``'s steps), written to ``dest`` (default ``vecdir/<name>.npz``)."""
    from tokenizers import Tokenizer

    from sweep.index import episode_vectors
    from timelocked_lm.release import TOKENIZER

    t, s = cfg["lab"]["two_voices"], cfg["style_embed"]
    enc = vev._load(path or encoders(cfg)[name], cfg)
    if texts is None:
        _, texts = build(cfg)
    tok = Tokenizer.from_file(str(TOKENIZER))
    n, per = s["passage_tokens"], s["episode_passages"]
    arrays, short = {}, {}
    for w, by in texts.items():
        for v in tv.VOICES:
            vs, lens = [], []
            for ch in tv.chunks(by[v], t["chunk_words"]):
                ids = te.chunk_ids(tok.encode(" ".join(ch)).ids, n, per)
                lens.append(len(ids))
                vs.append(episode_vectors(enc, ids, n, per, ve.device())[0][0])
            arrays[f"{w}|{v}"] = np.stack(vs).astype(np.float32)
            short[f"{w}|{v}"] = sum(x < n * per for x in lens)
    p = out(dest if dest is not None else vecdir(cfg) / f"{name}.npz")
    np.savez(p, _short=np.array(json.dumps(short)), **arrays)
    print(f"{name}: {sum(len(a) for a in arrays.values())} chunks -> {p}", flush=True)
    return p


def load(cfg: dict, name: str, vdir: Path | None = None) -> dict:
    p = (vdir or vecdir(cfg)) / f"{name}.npz"
    if not p.exists():
        raise OSError(f"{p} missing: run embed --encoder {name}")
    z = np.load(p)
    res: dict = {}
    for k in z.files:
        if k != "_short":
            w, v = k.split("|")
            res.setdefault(w, {})[v] = z[k].astype(np.float64)
    return res


def reproduction(cfg: dict, zs: dict) -> dict:
    """Known answer for the embedding: the six writers' vectors here against the earlier runs'
    (``lab.twovoices_enc`` for BOM-30's and the second encoder, ``lab.voiceenc_eval`` for the
    fine-tune's step 250); the largest absolute difference per encoder, or why not compared."""
    res = {}
    voice = settings(cfg)["voice"]
    for name, z in zs.items():
        try:
            if name == voice:
                p = ve.home(cfg) / "eval" / SIX_VOICE
                if not p.exists():
                    raise OSError(f"{p} missing")
                f = np.load(p)
                old = {}
                for k in f.files:
                    if k != "_short":
                        w, v = k.split("|")
                        old.setdefault(w, {})[v] = f[k].astype(np.float64)
            elif name in cfg["lab"]["two_voices_enc"]["encoders"]:
                old = te.load_vectors(name)
                old.pop("_short", None)
            else:
                continue
        except OSError as e:
            res[name] = {"not_compared": str(e)}
            continue
        diffs, shapes = [], True
        for w, by in old.items():
            for v, a in by.items():
                b = z.get(w, {}).get(v)
                if b is None or b.shape != a.shape:
                    shapes = False
                    continue
                diffs.append(float(np.abs(a - b).max()))
        worst = max(diffs) if diffs else None
        res[name] = {
            "same_chunks": shapes,
            "max_abs_diff": worst,
            "reproduced": bool(shapes and worst is not None
                               and worst <= settings(cfg)["reproduction_max_diff"]),
        }  # fmt: skip
    return res


# ---------------------------------------------------------------- scores


def rates(z: dict, cap: int, rng: np.random.Generator) -> dict:
    """``lab.voiceenc_eval.cross_macro``'s per writer-and-direction own-writer rates."""
    return vev.cross_macro(z, cap, rng)[1]


def macro_of(r: dict, keep: list[str]) -> float | None:
    vals = [x for k, x in r.items() if k.split("|")[0] in keep]
    return float(np.mean(vals)) if vals else None


def paired(zs: dict[str, dict], cfg: dict, subsets: dict[str, list[str]]) -> dict:
    """Cross-voice macro per encoder and subset over ``resamples`` paired draws (chunks drawn
    with replacement within writer and voice; the same draws and centroid caps for every
    encoder); differences of every snapshot from the second encoder."""
    m, t = settings(cfg), cfg["lab"]["two_voices"]
    rng = np.random.default_rng(config.derive_seed(f"{m['seed']}:resample", cfg))
    first = next(iter(zs.values()))
    names = sorted(first)
    draws = {e: {s: [] for s in subsets} for e in zs}
    for _ in range(m["resamples"]):
        idx = {(w, v): rng.integers(0, len(first[w][v]), len(first[w][v]))
               for w in names for v in tv.VOICES}  # fmt: skip
        cap_seed = int(rng.integers(2**31))
        for e, z in zs.items():
            zb = {w: {v: z[w][v][idx[w, v]] for v in tv.VOICES} for w in names}
            r = rates(zb, t["train_chunks"], np.random.default_rng(cap_seed))
            for s, keep in subsets.items():
                draws[e][s].append(macro_of(r, keep))

    def q(x):
        return [round(float(np.percentile(np.array(x), p)), 4) for p in (2.5, 50, 97.5)]

    res = {"resamples": m["resamples"], "macro": {}, "difference_from_v2": {}}
    for e in zs:
        res["macro"][e] = {s: q(d) for s, d in draws[e].items() if None not in d}
        if e != "v2" and "v2" in zs:
            res["difference_from_v2"][e] = {
                s: q(np.array(d) - np.array(draws["v2"][s]))
                for s, d in draws[e].items()
                if None not in d
            }
    return res


def score(cfg: dict, encs: dict[str, Path] | None = None, vdir: Path | None = None) -> dict:
    """Every encoder of ``encs`` (default: this module's) on the extended set, vectors from
    ``vdir`` (default ``vecdir``)."""
    m = settings(cfg)
    encs = encs or encoders(cfg)
    the_set, _ = build(cfg)
    groups = {w: r["group"] for w, r in the_set["writers"].items()}
    new = the_set["new_writers"]
    subsets = {
        "all": sorted(groups),
        "never_seen": [w for w in m["never_seen"] if w in groups],
        "new": new,
        "six": [w for w in groups if w not in new],
    }
    res: dict = {
        "exploratory": True,
        "issue": "BOM-101",
        "card": "data/private/lab/owner/2026-12-02-voice-encoder-more-writers/card.md",
        "set": str(SET),
        "writers": groups,
        "subsets": subsets,
        "settings": m,
        "encoders": {k: str(p) for k, p in encs.items()},
        "training_overlap": the_set["training_overlap"],
        "book_of_mormon": "not read or scored",
        "scores": {},
        "not_attempted": {},
    }
    zs = {}
    for name in encs:
        try:
            z = load(cfg, name, vdir)
        except OSError as e:
            res["not_attempted"][name] = str(e)
            continue
        zs[name] = {w: z[w] for w in groups}
    counts = {e: {w: {v: len(z[w][v]) for v in tv.VOICES} for w in z} for e, z in zs.items()}
    if len({json.dumps(c, sort_keys=True) for c in counts.values()}) > 1:
        raise SystemExit(f"chunk counts differ between encoders: {counts}")
    res["reproduction_of_earlier_vectors"] = reproduction(cfg, zs)
    t = cfg["lab"]["two_voices"]
    for name, z in zs.items():
        r = te.score(z, groups, cfg)
        rr = rates(z, t["train_chunks"], np.random.default_rng(t["seed"]))
        r["cross_voice_macro"] = {s: (None if (x := macro_of(rr, keep)) is None else round(x, 4))
                                  for s, keep in subsets.items()}  # fmt: skip
        r["cross_voice_rates"] = {k: round(v, 4) for k, v in rr.items()}
        res["scores"][name] = r
    if zs:
        res["paired"] = paired(zs, cfg, subsets)
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["set", "sample", "embed", "score"])
    ap.add_argument("--encoder", help="embed: one encoder (default: every one)")
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "sample":
        sample(cfg)
        return 0
    if a.cmd == "set":
        rec, _ = build(cfg)
        rec["config_sha256"] = config.sha256_of_config()
        out(SET).write_text(json.dumps(rec, indent=1) + "\n")
        print(json.dumps({w: [r["prophetic"]["words"], r["ordinary"]["words"]]
                          for w, r in rec["writers"].items()}, indent=1))  # fmt: skip
        print("too little text:", rec["too_little_text"], "not attempted:", rec["not_attempted"])
        return 0
    if a.cmd == "embed":
        _, texts = build(cfg)
        names = [a.encoder] if a.encoder else list(encoders(cfg))
        for name in names:
            if not a.encoder and (vecdir(cfg) / f"{name}.npz").exists():
                print(f"{name}: already embedded, kept (resume)", flush=True)
                continue
            embed(cfg, name, texts)
        return 0
    res = score(cfg)
    res["config_sha256"] = config.sha256_of_config()
    res["commit"] = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True,
                                   text=True).stdout.strip()  # fmt: skip
    out(RESULT).write_text(json.dumps(res, indent=1) + "\n")
    for name, r in res["scores"].items():
        print(name, r["cross_voice_macro"],
              {v: r["known_answer"]["cosine"][v]["macro"] for v in tv.VOICES})  # fmt: skip
    print("->", RESULT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
