"""BOM-108 addendum: the ancient name lists in King James dress, then compared with the book.

The earlier designs could not compare the Book of Mormon's names with the Hebrew inscriptions or the
Judean cuneiform names, because those lists are in scholarly transcription and the book's names are
in King James spelling, a tradition of its own ("Joshua" for *yehoshua*). Here the rendering rules
are learned from pairs where both forms are known: DAHPN's Bible names in its scholarly
transcription, joined through their pointed Hebrew to Strong's lexicon and through Strong's numbers
to the King James text. A second rule set is learned from DAHPN's cuneiform column for the CTIJ
names. The rules must pass a known-answer check on held-out King James names before the book is
compared. Card: ``data/private/lab/owner/2026-12-04-names-kjv-dress/card.md``; settings
``lab.names.render`` in the config. The output holds names, counts and scores, no passages.

Usage::

    python -m lab.names render    # -> data/lab/names/render.json
"""

from __future__ import annotations

import html
import json
import re
import unicodedata
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from lab import names as nm

LEXICON = nm.FAST / "sources" / "wordlists" / "hebrew_lexicon" / "HebrewStrong.xml"
KJV_STRONGS = nm.FAST / "sources" / "translation" / "eng-kjv2006_usfm.zip"
SEPARATORS = set(":_*-=⁺'`. ,;/?!0123456789")
FINAL = str.maketrans("ךםןףץ", "כמנפצ")
CUNEIFORM_KEEP = set("ḫšṣṭśḥʾʿ")
EOW = "#"


# --------------------------------------------------------------------------- the pairs


def strip_points(s: str, vowels: bool = True) -> str:
    """Pointed Hebrew without cantillation (and without vowels and dagesh when ``vowels`` is
    False); final letter forms folded when consonants only."""
    got = []
    for c in unicodedata.normalize("NFD", s):
        o = ord(c)
        if 0x591 <= o <= 0x5AF or o in (0x5BD, 0x5BE, 0x5BF, 0x5C0, 0x5C3, 0x5C4, 0x5C5):
            continue
        if not vowels and not 0x5D0 <= o <= 0x5EA:
            continue
        got.append(c)
    s = unicodedata.normalize("NFC", "".join(got))
    return s if vowels else s.translate(FINAL)


def strongs_proper(path: Path = LEXICON) -> list[tuple[int, str]]:
    """(Strong's number, pointed Hebrew) of every proper-name entry."""
    xml = path.read_text()
    return [
        (int(n), h)
        for n, h in re.findall(r'<entry id="H(\d+)">\s*<w pos="n-pr[^"]*"[^>]*>([^<]+)</w>', xml)
    ]


def kjv_by_strongs(path: Path = KJV_STRONGS) -> dict[int, Counter]:
    """Strong's number -> capitalised King James words tagged with it (normalised)."""
    got: dict[int, Counter] = defaultdict(Counter)
    with zipfile.ZipFile(path) as z:
        for f in z.namelist():
            if not f.endswith(".usfm"):
                continue
            text = z.read(f).decode("utf-8")
            for word, num in re.findall(r'\\w ([^|\\]+)\|strong="H(\d+)"', text):
                for x in word.split():
                    if x[:1].isupper():
                        got[int(num)][nm.norm(x)] += 1
    return got


def kjv_form(c: Counter | None) -> str | None:
    """The most frequent King James spelling, possessives ("noahs" beside "noah") dropped."""
    if not c:
        return None
    forms = [w for w, _ in c.most_common() if not (w.endswith("s") and w[:-1] in c)]
    return forms[0] if forms else None


def _first_italic(field: str) -> str:
    field = re.sub(r"<sup>.*?</sup>", "", html.unescape(field))
    m = re.search(r"<i>(.*?)</i>", field)
    return nm.TAG.sub("", m.group(1) if m else "")


def pairs(dahpn: list[dict], proper: list[tuple[int, str]], tagged: dict[int, Counter]) -> dict:
    """DAHPN Bible names joined to their King James spelling.

    Pointed Hebrew matched exactly (cantillation removed); failing that, by consonants, kept only
    when the match gives one King James spelling."""
    pointed, cons = defaultdict(set), defaultdict(set)
    for num, heb in proper:
        pointed[strip_points(heb)].add(num)
        cons[strip_points(heb, vowels=False)].add(num)
    got, how = [], Counter()
    for r in dahpn:
        if r.get("type") != "bib":
            continue
        heb = re.sub(r"\(K\)|\(Q\)|[*() A-Za-z]", "", r.get("hebraeische_kontextform", ""))
        forms = {kjv_form(tagged.get(n)) for n in pointed.get(strip_points(heb), ())} - {None}
        way = "pointed"
        if not forms:
            forms = {kjv_form(tagged.get(n)) for n in cons.get(strip_points(heb, False), ())}
            forms -= {None}
            way = "consonants"
        if len(forms) != 1:
            how["ambiguous" if forms else "no_match"] += 1
            continue
        how[way] += 1
        got.append(
            {
                "transcription": r.get("transkription", ""),
                "cuneiform": r.get("keilschrift", ""),
                "kjv": forms.pop(),
            }
        )
    return {"pairs": got, "joined_by": dict(how)}


# --------------------------------------------------------------------------- units


def _group_marks(s: str) -> list[str]:
    """Base letters with their combining marks, each recomposed."""
    got: list[str] = []
    for c in unicodedata.normalize("NFD", s):
        if unicodedata.combining(c) and got:
            got[-1] += c
        else:
            got.append(c)
    return [unicodedata.normalize("NFC", g) for g in got]


def dahpn_units(raw: str) -> list[str]:
    """DAHPN's scholarly transcription as units: a letter with its marks, or a bracketed group."""
    s = html.unescape(nm.TAG.sub("", raw)).strip().lower()
    s = s.split(" (")[0]  # an alternative form after a space: the first form only
    units: list[str] = []
    i = 0
    while i < len(s):
        c = s[i]
        if c in "[(":
            close = s.find("]" if c == "[" else ")", i + 1)
            if close < 0:
                i += 1
                continue
            inner = "".join(x for x in s[i + 1 : close] if x not in SEPARATORS)
            if inner:
                units.append(c + unicodedata.normalize("NFC", inner) + ("]" if c == "[" else ")"))
            i = close + 1
            continue
        j = i + 1
        while j < len(s) and unicodedata.combining(s[j]):
            j += 1
        piece = s[i:j]
        i = j
        if piece[0] in SEPARATORS or piece[0] in "])" or piece[0].isspace():
            continue
        units.extend(_group_marks(piece))
    return units


def cuneiform_units(raw: str) -> list[str]:
    """A cuneiform name as letters: sign indices, accents and length marks folded; ḫ š ṣ ṭ ś kept;
    hyphens dropped, and a vowel repeated across a hyphen written once (as normalisation does)."""
    s = unicodedata.normalize("NFC", raw.lower())
    pieces = []
    for part in re.split(r"[-–.\s]+", s):
        letters = []
        for ch in part:
            if ch in CUNEIFORM_KEEP:
                letters.append(ch)
                continue
            b = unicodedata.normalize("NFD", ch)[0]
            if "a" <= b <= "z":
                letters.append(b)
        if letters:
            pieces.append(letters)
    units: list[str] = []
    for p in pieces:
        if units and p and units[-1] == p[0] and p[0] in "aeiou":
            p = p[1:]
        units.extend(p)
    return units


# --------------------------------------------------------------------------- learning the rules


def _chunks(t: str, j: int, k_max: int) -> list[str]:
    return [t[j : j + k] for k in range(0, k_max + 1) if j + k <= len(t)]


def learn(data: list[tuple[list[str], str]], k_max: int, iterations: int) -> dict:
    """Chance of each output chunk (0..k_max letters) given a unit, by EM over every monotone
    alignment of units to letters."""
    prob: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(lambda: 1.0))
    for _ in range(iterations):
        counts: dict[str, Counter] = defaultdict(Counter)
        for units, t in data:
            n, m = len(units), len(t)
            fwd = np.zeros((n + 1, m + 1))
            fwd[0, 0] = 1.0
            for i, u in enumerate(units):
                for j in range(m + 1):
                    if fwd[i, j]:
                        for c in _chunks(t, j, k_max):
                            fwd[i + 1, j + len(c)] += fwd[i, j] * prob[u][c]
            z = fwd[n, m]
            if z <= 0:
                continue
            bwd = np.zeros((n + 1, m + 1))
            bwd[n, m] = 1.0
            for i in range(n - 1, -1, -1):
                u = units[i]
                for j in range(m + 1):
                    bwd[i, j] = sum(
                        prob[u][c] * bwd[i + 1, j + len(c)] for c in _chunks(t, j, k_max)
                    )
            for i, u in enumerate(units):
                for j in range(m + 1):
                    if fwd[i, j]:
                        for c in _chunks(t, j, k_max):
                            post = fwd[i, j] * prob[u][c] * bwd[i + 1, j + len(c)] / z
                            if post:
                                counts[u][c] += post
        new: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
        for u, c in counts.items():
            tot = sum(c.values())
            for chunk, v in c.items():
                new[u][chunk] = v / tot
        prob = new
    return {u: dict(v) for u, v in prob.items()}


def align(units: list[str], t: str, prob: dict, k_max: int) -> list[str] | None:
    """The best path: one output chunk per unit, or None when the pair cannot be aligned."""
    n, m = len(units), len(t)
    best = np.full((n + 1, m + 1), -np.inf)
    back: dict[tuple[int, int], tuple[int, str]] = {}
    best[0, 0] = 0.0
    for i, u in enumerate(units):
        for j in range(m + 1):
            if best[i, j] == -np.inf:
                continue
            for c in _chunks(t, j, k_max):
                p = prob.get(u, {}).get(c, 0.0)
                if p <= 0:
                    continue
                v = best[i, j] + np.log(p)
                if v > best[i + 1, j + len(c)]:
                    best[i + 1, j + len(c)] = v
                    back[(i + 1, j + len(c))] = (j, c)
    if best[n, m] == -np.inf:
        return None
    got, j = [], m
    for i in range(n, 0, -1):
        j, c = back[(i, j)]
        got.append(c)
    return got[::-1]


def contexts(units: list[str], i: int) -> list[tuple[str, ...]]:
    left = units[i - 1] if i else EOW
    right = units[i + 1] if i + 1 < len(units) else EOW
    u = units[i]
    return [("lur", left, u, right), ("ur", u, right), ("lu", left, u), ("u", u)]


def rules_from(data: list[tuple[list[str], str]], prob: dict, k_max: int) -> dict:
    """Counts of each output by context, from every training pair's best alignment."""
    table: dict[tuple[str, ...], Counter] = defaultdict(Counter)
    aligned = 0
    for units, t in data:
        path = align(units, t, prob, k_max)
        if path is None:
            continue
        aligned += 1
        for i, c in enumerate(path):
            for key in contexts(units, i):
                table[key][c] += 1
    return {"table": table, "aligned": aligned, "pairs": len(data)}


def render(units: list[str], rules: dict, min_count: int) -> str:
    """Each unit's most frequent output in the most specific context seen often enough."""
    table = rules["table"]
    got = []
    for i, u in enumerate(units):
        out = None
        for key in contexts(units, i):
            c = table.get(key)
            if c and (sum(c.values()) >= min_count or key[0] == "u"):
                out = min(c.items(), key=lambda kv: (-kv[1], kv[0]))[0]
                break
        if out is None:  # a unit never seen in training
            out = "" if u[:1] in "[(" else nm.norm(u)
        got.append(out)
    return "".join(got)


def rule_list(rules: dict, top: int = 3) -> dict[str, list]:
    """The context-free rules, written out: unit -> its most frequent outputs with counts."""
    got = {}
    for key, c in rules["table"].items():
        if key[0] == "u":
            got[key[1]] = [[k or "(nothing)", v] for k, v in c.most_common(top)]
    return dict(sorted(got.items(), key=lambda kv: -sum(v for _, v in kv[1])))


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def held_out_scores(test: list[tuple[list[str], str]], rules: dict, min_count: int) -> dict:
    got = [(render(u, rules, min_count), t) for u, t in test]
    exact = sum(r == t for r, t in got)
    letters = sum(len(t) for _, t in got)
    errors = sum(edit_distance(r, t) for r, t in got)
    return {
        "names": len(got),
        "exact": exact,
        "exact_share": round(exact / len(got), 3) if got else None,
        "letter_error_rate": round(errors / letters, 3) if letters else None,
        "rendered": [r for r, _ in got],
    }


# --------------------------------------------------------------------------- recombinations


def kjv_splices(kjv: list[str], lengths: list[int], n: int, piece_min: int, seed: int) -> list:
    """The start of one King James name joined to the end of another, lengths drawn from
    ``lengths``; none a King James name."""
    rng = np.random.default_rng(seed)
    base = [x for x in kjv if len(x) >= piece_min + 1]
    known, got = set(kjv), {}
    tries = 0
    while len(got) < n and tries < n * 200:
        tries += 1
        a, b = base[rng.integers(len(base))], base[rng.integers(len(base))]
        size = int(lengths[rng.integers(len(lengths))])
        i = int(rng.integers(piece_min, len(a) + 1))
        tail = size - i
        if tail < piece_min or tail > len(b):
            continue
        x = a[:i] + b[len(b) - tail :]
        if x not in known and a != b:
            got[x] = None
    return list(got)


def close_share(names: list[str], base: set[str], piece_min: int, repeats: int, seed: int):
    """Share of ``names`` equal to, one letter from, or a splice of names in ``base``; 95% range
    by resampling the names."""
    if not names:
        return None
    pre, suf = nm.splice_tables(base, piece_min)
    hit = np.array(
        [n in base or nm.one_edit(n, base) or nm.splice(n, pre, suf, piece_min, 0) for n in names],
        dtype=float,
    )
    rng = np.random.default_rng(seed)
    boot = [hit[rng.integers(0, len(hit), len(hit))].mean() for _ in range(repeats)]
    return {
        "names": len(names),
        "share": [
            round(float(hit.mean()), 3),
            round(float(np.percentile(boot, 2.5)), 3),
            round(float(np.percentile(boot, 97.5)), 3),
        ],
    }


# --------------------------------------------------------------------------- the run


def _ratio(draws: np.ndarray, labels: list[str], a: str, b: str) -> list[float] | None:
    """Per draw a / (a + b) of the shares sent to lists a and b; mean and 95% range."""
    ia, ib = labels.index(a), labels.index(b)
    tot = draws[:, ia] + draws[:, ib]
    r = draws[:, ia][tot > 0] / tot[tot > 0]
    if not len(r):
        return None
    return [
        round(float(r.mean()), 3),
        round(float(np.percentile(r, 2.5)), 3),
        round(float(np.percentile(r, 97.5)), 3),
    ]


def run(cfg: dict) -> dict:
    w = cfg["lab"]["names"]
    r = w["render"]
    rng = np.random.default_rng(r["seed"])
    dahpn = json.loads((nm.N / "dahpn_all.json").read_text())
    joined = pairs(dahpn, strongs_proper(), kjv_by_strongs())
    heb_pairs = [
        (dahpn_units(p["transcription"]), p["kjv"])
        for p in joined["pairs"]
        if dahpn_units(p["transcription"])
    ]
    cun_pairs = []
    for p in joined["pairs"]:
        raw = _first_italic(p["cuneiform"])
        u = cuneiform_units(raw)
        if u and p["cuneiform"].strip() not in ("", "-"):
            cun_pairs.append((u, p["kjv"]))
    spellings = sorted({t for _, t in heb_pairs})
    order = rng.permutation(len(spellings))
    cut = int(round(r["train_share"] * len(spellings)))
    test_forms = {spellings[i] for i in order[cut:]}
    res: dict = {
        "settings": r,
        "pairs": {
            "joined_by": joined["joined_by"],
            "hebrew_pairs": len(heb_pairs),
            "cuneiform_pairs": len(cun_pairs),
            "kjv_spellings": len(spellings),
            "held_out_spellings": len(test_forms),
        },
    }
    rule_sets, scores = {}, {}
    for key, data in (("hebrew", heb_pairs), ("cuneiform", cun_pairs)):
        train = [(u, t) for u, t in data if t not in test_forms]
        test = [(u, t) for u, t in data if t in test_forms]
        prob = learn(train, r["max_chunk"], r["em_iterations"])
        rules = rules_from(train, prob, r["max_chunk"])
        rule_sets[key] = rules
        sc = held_out_scores(test, rules, r["min_context_count"])
        sc["train_pairs"], sc["aligned_train_pairs"] = len(train), rules["aligned"]
        sc["examples"] = [
            {"transcription": "".join(u), "rendered": x, "kjv": t}
            for (u, t), x in list(zip(test, sc["rendered"], strict=True))[: r["examples_shown"]]
        ]
        sc["test"] = test
        scores[key] = sc
        res[f"rules_{key}"] = rule_list(rules)
    mc = r["min_context_count"]

    # the lists, rendered
    epi = json.loads((nm.N / "dahpn_epigraphic.json").read_text())
    bib_units = {"".join(dahpn_units(x["transkription"])) for x in dahpn if x.get("type") == "bib"}
    sets, missing, english = nm.reference_sets(cfg)
    kjv_all = set(sets["kjv"])
    heb_r, heb_nb = {}, {}
    for x in epi:
        if x.get("type") != "epi" or not x.get("transkription"):
            continue
        u = dahpn_units(x["transkription"])
        name = nm.norm(render(u, rule_sets["hebrew"], mc))
        if len(name) < w["len_min_any"]:
            continue
        heb_r[name] = None
        if "".join(u) not in bib_units and name not in kjv_all:
            heb_nb[name] = None
    cun_r, cun_nb = {}, {}
    for raw in nm.load_ctij():
        name = nm.norm(render(cuneiform_units(raw), rule_sets["cuneiform"], mc))
        if len(name) >= w["len_min_any"]:
            cun_r[name] = None
            if name not in kjv_all:
                cun_nb[name] = None
    rendered = {
        "hebrew_inscr_kjv_dress": list(heb_r),
        "cuneiform_ctij_kjv_dress": list(cun_r),
    }
    nonbib = {
        "hebrew_inscr_kjv_dress_not_biblical": list(heb_nb),
        "cuneiform_ctij_kjv_dress_not_biblical": list(cun_nb),
    }
    res["list_sizes"] = {
        **{k: len(v) for k, v in rendered.items()},
        **{k: len(v) for k, v in nonbib.items()},
    }
    res["not_rendered"] = {
        "egyptian": "no held list gives King James Egyptian names beside their Egyptological "
        f"transliteration; Strong's has {egyptian_count()} proper-name entries that mention Egypt, "
        "in Hebrew letters only",
        "sumerian": "the King James Bible has no Sumerian names to learn from",
        **missing,
    }
    english_refs = {k: v for k, v in sets.items() if k in nm.ENGLISH_DESIGN and k != "kjv"}
    wd = {**w, "match_n": r["match_n"], "test_n": r["test_n"]}

    # 4. the known-answer check
    def check(with_cuneiform: bool) -> dict:
        refs = {"kjv": sorted(kjv_all - test_forms), **english_refs}
        refs["hebrew_inscr_kjv_dress"] = rendered["hebrew_inscr_kjv_dress"]
        if with_cuneiform:
            refs["cuneiform_ctij_kjv_dress"] = rendered["cuneiform_ctij_kjv_dress"]
        tg = {}
        for key in ("hebrew",) + (("cuneiform",) if with_cuneiform else ()):
            test = scores[key]["test"]
            tg[f"{key}_held_out_rendered"] = [nm.norm(x) for x in scores[key]["rendered"]]
            tg[f"{key}_held_out_real_kjv"] = [t for _, t in test]
        tg = {k: [x for x in v if len(x) >= w["len_min_any"]] for k, v in tg.items()}
        d = nm.design(refs, tg, wd, r["seed"] + 1)
        out = {
            "lists": d["sets"],
            "mean_recall": d["mean_recall"],
            "held_out_recall": d["held_out_recall"],
            "passed_held_out": nm.passed(d, w),
        }
        for key in ("hebrew",) + (("cuneiform",) if with_cuneiform else ()):
            ren = d["targets"][f"{key}_held_out_rendered"]["share"]
            real = d["targets"][f"{key}_held_out_real_kjv"]["share"]
            out[key] = {
                "rendered_sent_to": {k: v for k, v in ren.items() if v[0] >= 0.02},
                "real_kjv_spelling_sent_to": {k: v for k, v in real.items() if v[0] >= 0.02},
                "bar": real["kjv"][1],
                "passed": ren["kjv"][0] >= real["kjv"][1],
            }
        return out

    first = check(True)
    use_cun = first["cuneiform"]["passed"]
    kc = first if use_cun else check(False)
    res["known_answer"] = {
        "held_out": {k: {x: y for x, y in v.items() if x != "test"} for k, v in scores.items()},
        "with_cuneiform": first,
        **({} if use_cun else {"without_cuneiform": kc}),
        "cuneiform_used": use_cun,
    }
    for v in res["known_answer"]["held_out"].values():
        v.pop("rendered", None)
    passed = kc["passed_held_out"] and kc["hebrew"]["passed"]
    res["known_answer"]["passed"] = passed
    if not passed:
        res["stopped"] = "the known-answer check missed its bar; the book was not compared"
        return res

    # 5. the comparison, every list in King James or English spelling
    real = kjv_all | set(sets.get("classical", [])) | set(sets.get("census_1790", []))
    invented = nm.invented_sets(cfg, english, real)
    bible = nm.bible_style_invented(cfg, english, real)
    bom = nm.bom_names(cfg, english, kjv_all)["coined"]
    targets = {
        "book_of_mormon": bom,
        "invented_pooled": sorted(
            {n for k in ("spalding", "swift", "ossian") for n in invented.get(k, [])}
        ),
        **invented,
        "eri": bible.get("eri", []),
        "bible_style_1810s_1820s": sorted({n for v in bible.values() for n in v}),
        "book_of_mormon_letters_shuffled": nm.shuffled(bom, w["seed"]),
    }
    targets = {k: v for k, v in targets.items() if v}
    refs = {"kjv": sorted(kjv_all), **english_refs, **rendered}
    if not use_cun:
        refs.pop("cuneiform_ctij_kjv_dress")
    d = nm.design(refs, targets, wd, r["seed"] + 2)
    block = {
        "lists": d["sets"],
        "mean_recall": d["mean_recall"],
        "passed_held_out": nm.passed(d, w),
        "shares": {k: {"names": v["names"], "share": v["share"]} for k, v in d["targets"].items()},
        "usual_list": d["targets"]["book_of_mormon"]["usual_set"],
    }
    b, p = d["targets"]["book_of_mormon"]["share"], d["targets"]["invented_pooled"]["share"]
    top = nm.lead(b)
    block["verdict"] = {
        "closest_set": top,
        "invented_names_closest_set": nm.lead(p),
        "distinct_from_invention": bool(top) and (b[top][1] > p[top][2] or b[top][2] < p[top][1]),
    }
    res["comparison"] = block

    # 6. rendered names that are not in the Bible
    lengths = [len(x) for x in bom]
    splices = kjv_splices(
        sorted(kjv_all - test_forms), lengths, r["splices_n"], r["splice_piece_min"], r["seed"] + 3
    )
    nb_refs = {
        "kjv": sorted(kjv_all - test_forms),
        **english_refs,
        "hebrew_inscr_kjv_dress_not_biblical": nonbib["hebrew_inscr_kjv_dress_not_biblical"],
    }
    if use_cun:
        nb_refs["cuneiform_ctij_kjv_dress_not_biblical"] = nonbib[
            "cuneiform_ctij_kjv_dress_not_biblical"
        ]
    nb_targets = {
        **targets,
        "kjv_splices": splices,
        "kjv_held_out_real": [t for _, t in scores["hebrew"]["test"]],
    }
    d = nm.design(nb_refs, nb_targets, wd, r["seed"] + 4, keep_draws=True)
    labels = sorted(nb_refs)
    hb = "hebrew_inscr_kjv_dress_not_biblical"
    ratio = {k: _ratio(v, labels, hb, "kjv") for k, v in d.pop("draws").items()}
    rb, rs = ratio["book_of_mormon"], ratio["kjv_splices"]
    base = set(nonbib[hb])
    close = {
        k: close_share(v, base, w["splice_min"], w["repeats"], r["seed"] + 5)
        for k, v in nb_targets.items()
    }
    res["not_biblical"] = {
        "lists": d["sets"],
        "mean_recall": d["mean_recall"],
        "held_out_recall": d["held_out_recall"],
        "passed_held_out": nm.passed(d, w),
        "shares": {
            k: {
                "names": v["names"],
                "to_kjv": v["share"]["kjv"],
                "to_hebrew_not_biblical": v["share"][hb],
            }
            for k, v in d["targets"].items()
        },
        "ratio_hebrew_not_biblical_over_hebrew_plus_kjv": ratio,
        "book_above_splices": bool(rb and rs and rb[1] > rs[2]),
        "book_overlaps_or_below_splices": bool(rb and rs and rb[1] <= rs[2]),
        "close_to_hebrew_not_biblical": close,
        "book_names_equal_to_a_rendered_inscription_name": sorted(set(bom) & base),
        "splices_shown": splices[: r["examples_shown"]],
    }
    res["rendered_shown"] = {k: v[: r["examples_shown"]] for k, v in {**rendered, **nonbib}.items()}
    return res


def egyptian_count(path: Path = LEXICON) -> int:
    """Strong's proper-name entries whose text mentions Egypt."""
    xml = path.read_text()
    return sum(
        "Egypt" in e for e in re.findall(r'<entry id="H\d+">\s*<w pos="n-pr.*?</entry>', xml, re.S)
    )
