"""BOM-107: two published chiasmus detectors, run on the Book of Mormon, the Bible and the library.

A second rule beside ``lab.chiasmus``'s word-repetition count (card addendum
``data/private/lab/owner/2026-12-04-chiasmus-published-and-detectors/card.md``, part B).

*Dubremetz and Nivre* (2015, 2017; code held at
``data/corpus/lab/sources/chiasmus/chiasmus_detector_dubremetz``): candidates A ... B ... B ... A
with the A pair inside 30 tokens and identical lemmas (``MainS.py``), the features of
``Chiasme.getFeat`` that the shipped ``weights`` file keeps (17; every parse feature has weight 0
there), scored by the shipped logistic regression ``model.pkl`` (read without its 2018 scikit-learn:
its coefficients and intercept are taken from the pickle). Tokens, lemmas and Penn tags come from
spaCy ``en_core_web_md`` in place of Stanford CoreNLP (stated substitution).

*Schneider and others* (2021; code held at ``.../chiasmus_detector_schneider``): candidates
A1 B1 B2 A2 inside 20 tokens with the A pair and the B pair of the same part of speech
(``find_candidates``), their features (``get_dubremetz_features``, ``get_lexical_features``,
``get_embedding_features``) and their balanced, standardised logistic regression. Their shipped
training data and vectors are German, so the English model is trained on Dubremetz and Nivre's
English annotations, with spaCy ``en_core_web_md`` vectors for German fastText (stated).

Both are checked first on Dubremetz and Nivre's held-out annotations; a threshold fixed on their
training annotations (best F1) then counts candidates in every text, one per (A, A') pair. The
result holds names, references and numbers, and for the Book of Mormon and the Bible only, the
four element words of the top candidates.

Usage::

    python -m lab.chiasmus_detectors check   # both ports on the annotations (prints it)
    python -m lab.chiasmus_detectors run     # -> data/lab/reruns/chiasmus/detectors.json
"""

from __future__ import annotations

import argparse
import json
import math
import pickle
import re
import subprocess
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from lab import chiasmus
from lab.paths import FAST, out
from metadata import config

DN = FAST / "sources" / "chiasmus" / "chiasmus_detector_dubremetz"
OUT = chiasmus.OUT
ABSURD = re.compile(r"^[A-Za-z'-]+$")
ABSURD_NO = re.compile(r"^['-]+$")
HARD = [":", ".", ";", "*", "?", "!", ")", "(", "-lrb-", "-rrb-", '"']
CONJ = ["and", "as", "because", "for", "yet", "nor", "so", "or", "but"]
NEG = ["no", "not", "never", "nothing"]
CATS = {"True": 1, "False": 0, "Borderline": 0, "Other": 0}  # duplicates left out (card)


# ------------------------------------------------------------------------------ parsed text


def parse(nlp, pieces: list[tuple[str, str]]) -> dict:
    """Parse ``(unit id, text)`` pieces into one stream of token arrays (``tok``, ``lem`` lower,
    ``tag`` Penn, ``pos``, ``dep``, ``sent`` id, ``unit`` id, ``vec`` row or -1)."""
    d: dict = {k: [] for k in ("tok", "lem", "tag", "pos", "dep", "sent", "unit")}
    sent = 0
    for (uid, _t), doc in zip(pieces, nlp.pipe(t for _u, t in pieces), strict=True):
        for s in doc.sents:
            for x in s:
                if x.is_space:
                    continue
                d["tok"].append(x.text)
                d["lem"].append(x.lemma_.lower())
                d["tag"].append(x.tag_)
                d["pos"].append(x.pos_)
                d["dep"].append(x.dep_)
                d["sent"].append(sent)
                d["unit"].append(uid)
            sent += 1
    d["words"] = sum(1 for t in d["tok"] if t[:1].isalpha())
    return d


def vectors(nlp, toks: list[str]) -> list:
    v = nlp.vocab
    return [v.get_vector(t) if v.has_vector(t) else None for t in toks]


# ------------------------------------------------------------------------------ Dubremetz and Nivre


def dn_model() -> tuple[np.ndarray, float, list[str]]:
    """(coefficients, intercept, stop list) of the shipped ``model.pkl`` and ``StopWords``."""

    class Bag:
        def __setstate__(self, d: dict) -> None:
            self.__dict__.update(d)

    class Reader(pickle.Unpickler):
        def find_class(self, mod: str, name: str):
            if mod.startswith("sklearn"):
                return Bag
            if mod == "numpy.core.multiarray":
                mod = "numpy._core.multiarray"
            return super().find_class(mod, name)

    with (DN / "model.pkl").open("rb") as fh:
        m = Reader(fh, encoding="latin1").load()["model"]
    stop = (DN / "StopWords").read_text().splitlines()[1:]
    return np.asarray(m.coef_[0], dtype=float), float(m.intercept_[0]), stop


def absurd(w: str) -> bool:
    return (
        ABSURD.match(w) is None
        or ABSURD_NO.match(w) is not None
        or w in ("-", "'", "''", "-rrb-", "-lrb-", "-rsb-", "-lsb-")
    )


def dn_candidates(lem: list[str], window: int):
    """``MainS.py``'s main loop: (iA, iB, iC, iD)."""
    n = len(lem)
    for a in range(n):
        la = lem[a]
        if absurd(la):
            continue
        for d in range(a + 1, min(n, a + window)):
            if lem[d] != la:
                continue
            for b in range(a + 1, d - 1):
                lb = lem[b]
                if absurd(lb) or lb == la:
                    continue
                for c in range(b + 1, d):
                    if lem[c] == lb:
                        yield a, b, c, d


def _ngrams(xs: list[str], k: int) -> set:
    return {tuple(xs[i : i + k]) for i in range(len(xs) - k + 1)}


def dn_features(doc: dict, a: int, b: int, c: int, d: int, stop: set[str]) -> list[float]:
    """``Chiasme.getFeat``, the 17 features the shipped weights keep, in their order."""
    L, T = doc["lem"], doc["tok"]
    no_punct = L[a + 1 : b] + L[c + 1 : d]
    punct = sum(no_punct.count(p) for p in HARD)
    soft = no_punct.count(",")
    stop_a = int(L[a] in stop)
    stop_b = int(L[b] in stop)
    diff = abs(len(T[a:b]) - len(T[c:d]))
    same_between = int(T[a + 1 : b] == T[c + 1 : d])
    distance = c - b
    centre = L[b + 1 : c]
    central = sum(centre.count(p) for p in HARD)
    conj = int(any(x in centre for x in CONJ))
    ab, cd = L[a + 1 : b], L[c + 1 : d]
    sim = float(len(set(ab) & set(cd)))
    rel = sim / float(b - a + d - c)
    ctx = L[a - 5 : d + 5]  # as theirs
    neg = int(any(x in ctx for x in NEG))
    into = int(
        ("to" in ab and "to" in cd)
        or ("into" in ab and "into" in cd)
        or ("from" in ctx and "to" in ctx and ctx.index("from") < ctx.index("to"))
    )
    big = len(_ngrams(L[a : b + 1], 2) & _ngrams(L[c : d + 1], 2))
    tri = len(_ngrams(L[a : b + 1], 3) & _ngrams(L[c : d + 1], 3))
    left = L[a - 5 : a]  # as theirs, Python's negative start included
    simcont = len(set(left) & set(centre))
    mains = -2 + L[a + 1 : d].count(L[a]) + L[a + 1 : d].count(L[b])
    return [punct, soft, stop_a, stop_b, diff, same_between, distance, central, conj, sim, rel,
            into, big, tri, simcont, mains, neg]  # fmt: skip


def dn_score(f: list[float], coef: np.ndarray, b0: float) -> float:
    z = float(np.dot(coef, f) + b0)
    return 1.0 / (1.0 + math.exp(-z))


# ---------------------------------------------------------------------------- Schneider and others


def sch_candidates(pos: list[str], window: int, black: set[str]):
    """``ChiasmusDetector.find_candidates`` without a regex pattern."""
    n = len(pos)
    for a1 in range(n - 4):
        if pos[a1] in black:
            continue
        for a2 in range(a1 + 3, min(n, a1 + window)):
            if pos[a2] in black or pos[a1] != pos[a2]:
                continue
            for b1 in range(a1 + 1, a2 - 1):
                if pos[b1] in black:
                    continue
                for b2 in range(b1 + 1, a2):
                    if pos[b2] in black or pos[b1] != pos[b2]:
                        continue
                    yield a1, b1, b2, a2


def _cos(u, v) -> float:
    if u is None or v is None:
        return 1.0
    nu, nv = float(np.linalg.norm(u)), float(np.linalg.norm(v))
    if nu == 0 or nv == 0:
        return 1.0
    return 1.0 - float(np.dot(u, v)) / (nu * nv)


def sch_features(doc: dict, ids: tuple[int, int, int, int], vec: list) -> list[float]:
    """``get_dubremetz_features`` + ``get_lexical_features`` + ``get_embedding_features`` of
    Schneider and others, on the context ``[a1 - 5, a2 + 5]`` as their ``find_candidates``."""
    n = len(doc["tok"])
    c0, c1 = max(0, ids[0] - 5), min(n - 1, ids[3] + 5)
    tokens, lemmas = doc["tok"][c0 : c1 + 1], doc["lem"][c0 : c1 + 1]
    dep = doc["dep"][c0 : c1 + 1]
    vectors_ = vec[c0 : c1 + 1]
    ia1, ib1, ib2, ia2 = (i - c0 for i in ids)
    hard = [".", "(", ")", "[", "]"]
    f: list[float] = []
    p = 0
    for h in hard:
        p += h in tokens[ia1 + 1 : ib1]
        p += h in tokens[ib2 + 1 : ia2]
    f += [p, p]  # their code appends the same count twice
    f.append(sum(h in tokens[ib1 + 1 : ib2] for h in hard))
    same_b = lemmas[ib1] == lemmas[ib2]
    same_a = lemmas[ia1] == lemmas[ia2]
    rep_a1 = -1 - same_a + lemmas.count(lemmas[ia1])
    rep_b1 = -1 - same_b + lemmas.count(lemmas[ib1])
    rep_b2 = -1 - same_b + lemmas.count(lemmas[ib2])
    f += [rep_a1, rep_b1, rep_b2, rep_b2]  # their fourth appends rep_b2 again (kept)
    f.append(abs((ib1 - ia1) - (ia2 - ib2)))
    f.append(ia2 - ib1)
    f.append(int(" ".join(tokens[ia1 + 1 : ib1]) == " ".join(tokens[ib2 + 1 : ia2])))
    same_tok = sum(1 for x in lemmas[ia1 + 1 : ib1] if x in lemmas[ib2 + 1 : ia2])
    f.append(same_tok)
    f.append(same_tok / (ib1 - ia1))
    t1, t2 = " ".join(tokens[ia1 + 1 : ib1]), " ".join(tokens[ib2 + 1 : ia2])
    for k in (2, 3):
        s1 = {t1[i : i + k] for i in range(len(t1) - k + 1)}
        s2 = {t2[i : i + k] for i in range(len(t2) - k + 1)}
        f.append(len(s1 & s2) / max(len(s1) + 1, len(s2) + 1))
    f.append(len(set(tokens[ia1 + 1 : ib1]) & set(tokens[ib2 + 1 : ia2])))
    mid = tokens[ib1 + 1 : ib2] + lemmas[ib1 + 1 : ib2]
    f.append(int(any(x in mid for x in CONJ)))
    f.append(int(any(x in mid for x in NEG)))
    f += [int(dep[ib1] == dep[ia2]), int(dep[ia1] == dep[ib2]), int(dep[ib1] == dep[ib2]),
          int(dep[ia1] == dep[ia2])]  # fmt: skip
    order = [ia1, ia2, ib1, ib2]
    pairs = [(i, j) for i in order for j in order if j > i]
    f += [int(lemmas[i] == lemmas[j]) for i, j in pairs]
    f += [_cos(vectors_[i], vectors_[j]) for i, j in pairs]
    return f


def sch_model(c: float):
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    return make_pipeline(
        StandardScaler(), LogisticRegression(class_weight="balanced", max_iter=1000, C=c)
    )


# ------------------------------------------------------------------------------ annotations


def annotations() -> dict[str, list[dict]]:
    """Dubremetz and Nivre's two agreed annotation files: {train, test: [{sent, a, b, n, y}]}.
    Read with patterns, not an XML parser: the files declare UTF-8 but hold other bytes."""
    t = config.load()["lab"]["chiasmus"]["detectors"]
    import html

    def field(chi: str, tag: str) -> str:
        m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", chi, re.S)
        return html.unescape(m.group(1)) if m else ""

    res: dict[str, list[dict]] = {}
    for part, name in (("train", t["dn_train"]), ("test", t["dn_test"])):
        text = (DN / "corpus" / name).read_bytes().decode("utf-8", errors="replace")
        rows = []
        for cat in re.finditer(r'<category name="([^"]+)">(.*?)</category>', text, re.S):
            y = CATS.get(cat.group(1))
            if y is None:
                continue
            for chi in re.findall(r"<chi>(.*?)</chi>", cat.group(2), re.S):
                rows.append({"sent": field(chi, "sent"), "a": field(chi, "wA"),
                             "b": field(chi, "wB"), "y": y,
                             "n": len(field(chi, "extract").split())})  # fmt: skip
        res[part] = rows
    return res


def locate_ann(doc: dict, a: str, b: str, n: int, window: int) -> tuple | None:
    """(iA, iB, iC, iD) in a parsed annotated sentence: the A pair with lemma ``a``, a B pair with
    lemma ``b`` inside, the span closest in length to the annotated extract."""
    L = doc["lem"]
    a, b = a.lower(), b.lower()
    best = None
    for i in range(len(L)):
        if L[i] != a:
            continue
        for j in range(i + 3, min(len(L), i + window)):
            if L[j] != a:
                continue
            inner = [k for k in range(i + 1, j) if L[k] == b]
            if len(inner) < 2:
                continue
            gap = abs((j - i + 1) - n)
            if best is None or gap < best[0]:
                best = (gap, (i, inner[0], inner[-1], j))
    return best[1] if best else None


def _auc_ap(y: list[int], s: list[float]) -> dict:
    from sklearn.metrics import average_precision_score, roc_auc_score

    if len(set(y)) < 2:
        return {"auc": None, "average_precision": None}
    return {"auc": round(float(roc_auc_score(y, s)), 4),
            "average_precision": round(float(average_precision_score(y, s)), 4)}  # fmt: skip


def best_f1(y: list[int], s: list[float]) -> dict:
    best = (-1.0, 0.0, 0.0, 0.0)
    for thr in sorted(set(s)):
        tp = sum(1 for a, b in zip(y, s, strict=True) if a and b >= thr)
        fp = sum(1 for a, b in zip(y, s, strict=True) if not a and b >= thr)
        fn = sum(1 for a, b in zip(y, s, strict=True) if a and b < thr)
        p = tp / (tp + fp) if tp + fp else 0.0
        r = tp / (tp + fn) if tp + fn else 0.0
        f = 2 * p * r / (p + r) if p + r else 0.0
        if f > best[0]:
            best = (f, thr, p, r)
    return {"threshold": best[1], "f1": round(best[0], 4), "precision": round(best[2], 4),
            "recall": round(best[3], 4)}  # fmt: skip


def at_threshold(y: list[int], s: list[float], thr: float) -> dict:
    tp = sum(1 for a, b in zip(y, s, strict=True) if a and b >= thr)
    fp = sum(1 for a, b in zip(y, s, strict=True) if not a and b >= thr)
    pos = sum(y)
    return {"true_found": tp, "of_true": pos, "false_above": fp,
            "precision": round(tp / (tp + fp), 4) if tp + fp else None}  # fmt: skip


def check(cfg: dict, nlp) -> dict:
    """Both ports on the annotations: test AUC and average precision, and each threshold."""
    t = cfg["lab"]["chiasmus"]["detectors"]
    coef, b0, stop = dn_model()
    stops = set(stop)
    ann = annotations()
    feats: dict[str, dict] = {}
    for part, rows in ann.items():
        docs = [parse(nlp, [(str(i), r["sent"])]) for i, r in enumerate(rows)]
        got = {"dn": [], "sch": [], "y": [], "unmatched": 0}
        for r, d in zip(rows, docs, strict=True):
            ids = locate_ann(d, r["a"], r["b"], r["n"], t["dn_window"])
            if ids is None:
                got["unmatched"] += 1
                continue
            got["dn"].append(dn_score(dn_features(d, *ids, stops), coef, b0))
            got["sch"].append(sch_features(d, ids, vectors(nlp, d["tok"])))
            got["y"].append(r["y"])
        feats[part] = got
    tr, te = feats["train"], feats["test"]
    res: dict = {"annotations": {p: {"items": len(ann[p]), "true": sum(r["y"] for r in ann[p]),
                                     "unmatched": feats[p]["unmatched"]} for p in ann}}  # fmt: skip
    dn_thr = best_f1(tr["y"], tr["dn"])
    res["dubremetz_nivre"] = {
        "train": _auc_ap(tr["y"], tr["dn"]),
        "test": _auc_ap(te["y"], te["dn"]),
        "threshold_from_train": dn_thr,
        "test_at_threshold": at_threshold(te["y"], te["dn"], dn_thr["threshold"]),
        "published_average_precision_2015": 0.61,
    }
    m = sch_model(t["schneider_c"]).fit(np.array(tr["sch"]), np.array(tr["y"]))
    s_tr = list(m.decision_function(np.array(tr["sch"])))
    s_te = list(m.decision_function(np.array(te["sch"])))
    sch_thr = best_f1(tr["y"], s_tr)
    res["schneider"] = {
        "train": _auc_ap(tr["y"], s_tr),
        "test": _auc_ap(te["y"], s_te),
        "threshold_from_train": sch_thr,
        "test_at_threshold": at_threshold(te["y"], s_te, sch_thr["threshold"]),
        "features": len(tr["sch"][0]) if tr["sch"] else 0,
    }
    for k in ("dubremetz_nivre", "schneider"):
        a = res[k]["test"]["auc"]
        res[k]["passed"] = a is not None and a >= t["detector_auc_bar"]
    res["_models"] = {"dn": (coef, b0, stops), "sch": m}
    return res


# ------------------------------------------------------------------------------ the run


def texts(cfg: dict) -> dict[str, dict]:
    """{name: {group, pieces}} for the Book of Mormon, the Bible, the library windows and the
    named texts of the main run (same draws, same seeds)."""
    t = cfg["lab"]["chiasmus"]
    d = t["detectors"]
    res: dict[str, dict] = {}
    res["book_of_mormon"] = {"group": "book_of_mormon",
                             "pieces": [(f"p{r['seq']}", r["text"])
                                        for r in chiasmus.bom_paragraphs()]}  # fmt: skip
    res["king_james_all"] = {"group": "king_james",
                             "pieces": [(r["ref"], r["text"]) for r in chiasmus.kjv_verses()
                                        if r["section"] in ("OT", "NT")]}  # fmt: skip
    for r in chiasmus.library_sample(cfg, t["library_n"], t["seed"], False):
        text = chiasmus.window_of(r, d["detector_words"])
        if text is not None:
            res["library/" + r["work_id"]] = {"group": "library", "pieces": [("w", text)]}
    for grp, items in chiasmus.named_texts(cfg).items():
        for name, text in items.items():
            w = text.split()
            a = max(0, (len(w) - d["detector_words"]) // 2)
            piece = " ".join(w[a : a + d["detector_words"]])
            res[f"{grp}/{name}"] = {"group": grp, "pieces": [("w", piece)]}
    return res


def blocks_of(doc: dict, n: int, size: int) -> list[tuple[int, int]]:
    """``n`` evenly spaced token spans of about ``size`` words."""
    words_at = [i for i, x in enumerate(doc["tok"]) if x[:1].isalpha()]
    if len(words_at) < size:
        return [(0, len(doc["tok"]))]
    starts = [round(k * (len(words_at) - size) / max(n - 1, 1)) for k in range(n)]
    return [(words_at[s], words_at[min(s + size, len(words_at) - 1)]) for s in starts]


def sub(doc: dict, a: int, b: int) -> dict:
    return {k: v[a:b] for k, v in doc.items() if isinstance(v, list)}


def count_text(job: tuple) -> dict:
    """Both detectors on one parsed text: candidates above threshold, one per (A, A') pair."""
    name, doc, vec, models, thr, d, keep_top = job
    coef, b0, stops = models["dn"]
    best: dict[tuple[int, int], tuple[float, tuple]] = {}
    for ids in dn_candidates(doc["lem"], d["dn_window"]):
        s = dn_score(dn_features(doc, *ids, stops), coef, b0)
        k = (ids[0], ids[3])
        if k not in best or s > best[k][0]:
            best[k] = (s, ids)
    dn_hits = [v for v in best.values() if v[0] >= thr["dn"]]
    res = {"name": name, "words": doc["words"], "dn_candidates_pairs": len(best),
           "dn_above": len(dn_hits)}  # fmt: skip
    # Post hoc (card note): Schneider's model on Dubremetz and Nivre's candidates, the kind it
    # was trained on, one per (A, A') pair as above.
    m = models["sch"]
    pairs = [ids for _s, ids in best.values()]
    above = 0
    for k in range(0, len(pairs), 20000):
        chunk = pairs[k : k + 20000]
        X = np.array([sch_features(doc, ids, vec) for ids in chunk])
        above += int((m.decision_function(X) >= thr["sch"]).sum())
    res["sch_on_dn_above"] = above
    res["sch_on_dn_per_10k"] = round(1e4 * above / max(doc["words"], 1), 4)
    if keep_top:  # post hoc: the long texts in blocks as long as a library window
        word_no = np.cumsum([x[:1].isalpha() for x in doc["tok"]])
        size = d["detector_words"]
        nb = int(word_no[-1] // size) if len(word_no) else 0
        counts = [0] * nb
        for _s, ids in dn_hits:
            b = int((word_no[ids[0]] - 1) // size)
            if b < nb:
                counts[b] += 1
        res["dn_blocks_per_10k"] = [round(1e4 * c / size, 4) for c in counts]
    nb = d["schneider_blocks"] if keep_top else d["schneider_blocks_library"]
    sch_best: dict[tuple[int, int], tuple[float, tuple, int]] = {}
    sch_words = 0
    black = set(d["schneider_pos_blacklist"])
    for bi, (a, b) in enumerate(blocks_of(doc, nb, d["schneider_block_words"])):
        part = sub(doc, a, b)
        sch_words += sum(1 for x in part["tok"] if x[:1].isalpha())
        v = vec[a:b]
        cands = list(sch_candidates(part["pos"], d["schneider_window"], black))
        if not cands:
            continue
        X = np.array([sch_features(part, ids, v) for ids in cands])
        sc = m.decision_function(X)
        for ids, s in zip(cands, sc, strict=True):
            k = (bi, ids[0], ids[3])
            if k not in sch_best or s > sch_best[k][0]:
                sch_best[k] = (float(s), tuple(i + a for i in ids), bi)
    sch_hits = [v for v in sch_best.values() if v[0] >= thr["sch"]]
    res.update({"sch_words": sch_words, "sch_candidates_pairs": len(sch_best),
                "sch_above": len(sch_hits)})  # fmt: skip
    res["dn_per_10k"] = round(1e4 * res["dn_above"] / max(res["words"], 1), 4)
    res["sch_per_10k"] = round(1e4 * res["sch_above"] / max(sch_words, 1), 4)
    if keep_top:

        def show(s, ids):
            return {"score": round(s, 4), "unit": doc["unit"][ids[0]],
                    "words": [doc["tok"][i] for i in ids]}  # fmt: skip

        res["dn_top"] = [show(s, i) for s, i in sorted(dn_hits, reverse=True)[: d["top"]]]
        res["sch_top"] = [show(s, i) for s, i, _b in sorted(sch_hits, reverse=True)[: d["top"]]]
    return res


def run(cfg: dict) -> dict:
    import spacy

    t = cfg["lab"]["chiasmus"]
    d = t["detectors"]
    nlp = spacy.load(d["spacy_model"], disable=["ner"])
    nlp.max_length = 5_000_000
    chk = check(cfg, nlp)
    models = chk.pop("_models")
    res: dict = {"settings": d, "check": chk}
    if not (chk["dubremetz_nivre"]["passed"] or chk["schneider"]["passed"]):
        res["stopped"] = "neither port passed its known-answer check; nothing else was scored"
        return res
    thr = {"dn": chk["dubremetz_nivre"]["threshold_from_train"]["threshold"],
           "sch": chk["schneider"]["threshold_from_train"]["threshold"]}  # fmt: skip
    tx = texts(cfg)
    jobs = []
    for name, it in tx.items():
        doc = parse(nlp, it["pieces"])
        top = it["group"] in ("book_of_mormon", "king_james")
        jobs.append((name, doc, vectors(nlp, doc["tok"]), models, thr, d, top))
    with ProcessPoolExecutor(t["workers"]) as ex:
        done = list(ex.map(count_text, jobs, chunksize=1))
    by = {r["name"]: r for r in done}
    group_of = {k: v["group"] for k, v in tx.items()}
    res["texts"] = {k: {x: y for x, y in v.items() if x != "name"} for k, v in by.items()
                    if group_of[k] in ("book_of_mormon", "king_james")}  # fmt: skip
    groups: dict[str, dict] = {}
    for g in sorted(set(group_of.values())):
        rs = [by[k] for k in by if group_of[k] == g]
        groups[g] = {"n": len(rs)}
        for det in ("dn", "sch", "sch_on_dn"):
            xs = [r[f"{det}_per_10k"] for r in rs]
            words = sum(r["sch_words" if det == "sch" else "words"] for r in rs)
            groups[g][det] = {"pooled_per_10k": round(1e4 * sum(r[f"{det}_above"] for r in rs)
                                                      / max(words, 1), 4),
                              "quantiles": chiasmus.quant(xs)}  # fmt: skip
    res["groups"] = groups
    lib = [by[k] for k in by if group_of[k] == "library"]
    res["percentiles_in_library"] = {}
    for name in ("book_of_mormon", "king_james_all"):
        r = by[name]
        res["percentiles_in_library"][name] = {
            det: chiasmus.pct_of(r[f"{det}_per_10k"], [x[f"{det}_per_10k"] for x in lib])
            for det in ("dn", "sch", "sch_on_dn")
        }
        lib_dn = sorted(x["dn_per_10k"] for x in lib)
        p90 = lib_dn[int(0.9 * len(lib_dn))]
        p975 = lib_dn[min(len(lib_dn) - 1, int(0.975 * len(lib_dn)))]
        bl = r.get("dn_blocks_per_10k", [])
        res["percentiles_in_library"][name]["dn_blocks"] = {
            "blocks": len(bl),
            "library_p90": p90,
            "library_p975": p975,
            "share_above_p90": round(sum(b > p90 for b in bl) / len(bl), 4) if bl else None,
            "share_above_p975": round(sum(b > p975 for b in bl) / len(bl), 4) if bl else None,
            "share_with_none": round(sum(b == 0 for b in bl) / len(bl), 4) if bl else None,
            "library_share_with_none": round(sum(b == 0 for b in lib_dn) / len(lib_dn), 4),
        }
    p = res["percentiles_in_library"]["book_of_mormon"]
    res["sets_the_book_apart"] = {det: p[det] >= t["yes_percentile"] for det in ("dn", "sch")}
    res["named"] = {k: {x: by[k][x] for x in ("words", "dn_per_10k", "sch_per_10k",
                                              "sch_on_dn_per_10k")}
                    for k in by if group_of[k] in ("joseph_smith", "bible_style")}  # fmt: skip
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["check", "run"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "check":
        import spacy

        nlp = spacy.load(cfg["lab"]["chiasmus"]["detectors"]["spacy_model"], disable=["ner"])
        res = check(cfg, nlp)
        res.pop("_models")
        print(json.dumps(res, indent=1))
        return 0
    res = run(cfg)
    res["config_sha256"] = config.sha256_of_config()
    res["commit"] = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    out(OUT / "detectors.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(json.dumps({k: res.get(k) for k in ("check", "percentiles_in_library", "groups")},
                     indent=1, default=float)[:5000])  # fmt: skip
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
