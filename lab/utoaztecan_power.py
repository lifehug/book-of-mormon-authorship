"""BOM-117: would the Uto-Aztecan test have found the layer Stubbs claims? (card 2026-12-04)

Three pieces, each written into the card (``data/private/lab/owner/2026-11-22-uto-aztecan-redesign/
card.md``, sections of 2026-12-04) before it was run; settings in ``lab.utoaztecan``.

1. ``yaqui-planted`` (``yaqui_planted``): how many of his 2015 sets cite a Yaqui form, and the
   meanings they claim inside the scored Yaqui-Coptic frame. A layer of that size is planted into
   the real Yaqui list, each loan made from the Coptic list's word through his own Appendix A
   Egyptian column (a random allowed reflex per consonant), and the scored test is run unchanged.
   Found = p under alpha / number of targets (Holm's first step, the level the real target faced).
2. ``short-check`` (``short_check``): a known-answer check that can work on short lists. Real
   loans, flagged with their donor in WOLD, at the density his index claims for each target, in
   thirteen unrelated borrower-donor pairs; the same pairs without loans, the never-met pairs and
   the decoys must stay quiet. Targets whose check passes are scored with the unchanged test.
3. ``mappings-agree-jobs`` / ``mappings-agree`` (``mappings_agree``): a seeded sample of the
   2026-11-28 mapping questions asked again of a second model; agreement and Cohen's kappa. Post hoc
   and **simulated judging by an AI model** on both sides.

Run through ``python -m lab.utoaztecan <command>`` (Usage there). Public results hold counts,
set numbers and p-values only.
"""

from __future__ import annotations

import csv
import functools
import json
import re

import numpy as np

from lab import utoaztecan as ua
from lab.debates3 import agreement, parse_yes_no
from lab.paths import out

PLANTED_JSON = ua.OUT / "yaqui_planted.json"
SHORT_JSON = ua.OUT / "short_list_check.json"
AGREE_JSON = ua.OUT / "mappings_agree.json"
AGREE_JOBS = ua.PRIV / "mappings_agree_jobs.jsonl"
AGREE_ANSWERS = ua.PRIV / "mappings_agree_answers.jsonl"
JUDGING = "simulated judging by an AI model (lab.judge): sonnet first, opus second; not a person"


# ---------------------------------------------------------------------------------------------
# His sets: which cite a language, their strand, their meanings


def citing(sets: dict[int, dict], codes: list[str]) -> list[int]:
    """Set numbers whose own text cites a form of one of these language codes (``Yq``, ``AYq``)."""
    rx = re.compile(r"(?<![A-Za-z])(?:" + "|".join(map(re.escape, codes)) + r")(?![A-Za-z])")
    return sorted(n for n, s in sets.items() if rx.search("\n".join(s["lines"])))


def claimed(nums, sets, index, concept_keys, strands: list[str] | None) -> set[str]:
    """Meanings claimed by these sets; only sets of these strands (by step 1's rule) if given."""
    res: set[str] = set()
    for n in nums:
        if strands is not None and ua.set_stratum(sets[n], index.get(n, [{}])[0]) not in strands:
            continue
        res |= ua.set_meanings(index.get(n, []), concept_keys)
    return res


@functools.cache
def _stubbs():
    lines = ua.stubbs_text()
    return ua.parse_sets(lines), ua.appendix_b(lines), ua.parse_table(lines)


# ---------------------------------------------------------------------------------------------
# Task 1: a Yaqui-only layer, planted his way


def his_loan(symbols: list[str], column: dict, ua_class: dict, rng) -> tuple[int, int] | None:
    """(first, second) class of a loan made from a donor word by his table, reflexes at random.

    Each donor consonant becomes one of the reflexes his column allows in its position (first =
    initial, the rest medial; the other position's set if that one is empty); a reflex of loss
    drops it (a vowel in its place); a consonant with no row keeps its own sound class.
    """
    classes: list[str | None] = []
    for i, sym in enumerate(symbols):
        row = ua.table_row(sym, column)
        if row is None:
            classes.append(ua.SYMBOL_CLASS.get(sym))
            continue
        first, other = ("initial", "medial") if i == 0 else ("medial", "initial")
        refl = sorted(column[row][first] or column[row][other])
        if not refl:
            classes.append(ua.SYMBOL_CLASS.get(sym))
            continue
        pick = refl[int(rng.integers(len(refl)))]
        classes.append("V" if pick == "ø" else ua_class.get(pick))
    return ua.first_two(classes) if classes else None


def plant_his_way(a1, a2, meanings, picks, donor_symbols, column, ua_class, rng):
    """Copies of a's classes with the picked meanings replaced by his-way loans from the donor."""
    n1, n2 = np.array(a1).copy(), np.array(a2).copy()
    pos = {m: i for i, m in enumerate(meanings)}
    for m in picks:
        cls = his_loan(donor_symbols[m], column, ua_class, rng)
        if cls is not None:
            n1[pos[m]], n2[pos[m]] = cls
    return n1, n2


def detect(a1, b1, shuffles: int, rng, level: float, alpha: float) -> tuple[bool, bool]:
    p = ua.perm_test(a1, b1, shuffles, rng)["p"]
    return p < level, p < alpha


def _keep_checked(data: ua.Data) -> dict[str, set[str]]:
    """The mappings the 2026-11-28 model reading called right (as ``ua.mappings`` uses them)."""
    ans = {}
    for line in (ua.PRIV / "answers_mappings.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            ans[r["id"]] = r["reply"]
    keep: dict[str, set[str]] = {}
    for which in ("oshl", "cdo"):
        keep[which] = {
            ua.mapping_id(which, c, e)
            for c, e in data.lexicon_map(which).items()
            if ua.parse_yes_no(ans.get(ua.mapping_id(which, c, e), "")) == "YES"
        }
    return keep


def yaqui_planted(cfg: dict) -> dict:
    u = cfg["lab"]["utoaztecan"]
    y = u["yaqui_planted"]
    level = u["alpha"] / len(u["targets"])
    sets, index, table = _stubbs()
    column = table["e"]
    data = ua.Data(cfg)
    ya_spec, donor_spec = u["targets"][y["target"]]
    nums = citing(sets, y["languages"])
    lower = citing(sets, y["lower_languages"])
    strand_of = {n: ua.set_stratum(sets[n], index.get(n, [{}])[0]) for n in nums}

    def frame_for(d: ua.Data):
        la, lb = d.get(ya_spec), d.get(donor_spec)
        ms = ua.shared(la, lb)
        donor_syms = {c: e["symbols"] for c, e in d.lexicon_map("cdo").items()}
        return la, lb, ms, donor_syms

    counts = {
        "sets_found": len(sets),
        "sets_citing_yaqui": len(nums),
        "sets_citing_sonora_yaqui": len(lower),
        "yaqui_sets_by_strand": {
            str(k): sum(v == k for v in strand_of.values()) for k in ("kw", "p", "e", None)
        },
        "yaqui_sets_in_english_index": sum(n in index for n in nums),
    }
    la, lb, ms, donor_syms = frame_for(data)
    frame = set(ms)
    k_sets = {
        "primary (Yaqui, Egyptian strand)": claimed(
            nums, sets, index, data.concept_keys, y["strand"]
        ),
        "Sonora Yaqui only, Egyptian strand": claimed(
            lower, sets, index, data.concept_keys, y["strand"]
        ),
        "Yaqui, all strands": claimed(nums, sets, index, data.concept_keys, None),
        "Yaqui, Semitic strands (not testable against Coptic)": claimed(
            nums, sets, index, data.concept_keys, ["kw", "p"]
        ),
    }
    counts["meanings_claimed"] = {k: len(v) for k, v in k_sets.items()}
    counts["meanings_in_frame"] = {k: len(v & frame) for k, v in k_sets.items()}
    counts["old_k_family_wide"] = len(ua.claimed_meanings(ua.stubbs_text(), data) & frame)

    def run_variant(name, la, lb, ms, donor_syms, picks_fn, how="his") -> dict:
        a1, a2, b1, b2 = ua.pair_arrays(la, lb, ms)
        per_seed, found, at_alpha, tried = [], 0, 0, 0
        for seed in y["seeds"]:
            rng = np.random.default_rng(ua._seed(seed, "yaqui-planted", name, len(ms)))
            f = 0
            for _ in range(y["plantings"]):
                picks = picks_fn(rng)
                if how == "his":
                    n1, _ = plant_his_way(a1, a2, ms, picks, donor_syms, column, y["ua_class"], rng)
                else:
                    n1, _ = ua.plant(b1, b2, a1, a2, len(picks), rng)
                hit, hit_a = detect(n1, b1, y["shuffles"], rng, level, u["alpha"])
                f += hit
                at_alpha += hit_a
                tried += 1
            found += f
            per_seed.append({"seed": seed, "found": f, "rate": round(f / y["plantings"], 3)})
        return {
            "n": len(ms),
            "k": len(picks_fn(np.random.default_rng(0))),
            "planting": how,
            "plantings": tried,
            "found_at_holm_level": found,
            "rate": round(found / tried, 3),
            "rate_at_alpha": round(at_alpha / tried, 3),
            "per_seed": per_seed,
        }

    def at(meanings):
        picks = sorted(meanings & frame, key=ua._mkey)
        return lambda rng: picks

    def random_k(k, ms_):
        return lambda rng: sorted(rng.choice(ms_, size=k, replace=False).tolist(), key=ua._mkey)

    primary = k_sets["primary (Yaqui, Egyptian strand)"]
    kp = len(primary & frame)
    variants = {
        "primary: his Egyptian-strand Yaqui meanings, his table": run_variant(
            "primary", la, lb, ms, donor_syms, at(primary)
        ),
        "Sonora Yaqui only, his table": run_variant(
            "sonora", la, lb, ms, donor_syms, at(k_sets["Sonora Yaqui only, Egyptian strand"])
        ),
        "all strands as if Egyptian, his table": run_variant(
            "all", la, lb, ms, donor_syms, at(k_sets["Yaqui, all strands"])
        ),
        "same k at random meanings, his table": run_variant(
            "random", la, lb, ms, donor_syms, random_k(kp, ms)
        ),
        "same k at random meanings, one regular class swap (2026-11-22 planting)": run_variant(
            "regular", la, lb, ms, donor_syms, random_k(kp, ms), how="regular"
        ),
    }
    checked = ua.Data(cfg)
    checked.keep_mapping = _keep_checked(checked)
    cla, clb, cms, csyms = frame_for(checked)
    variants["primary, checked-mapping frame"] = run_variant(
        "checked",
        cla,
        clb,
        cms,
        csyms,
        (lambda p: lambda rng: p)(sorted(primary & set(cms), key=ua._mkey)),
    )
    first = variants["primary: his Egyptian-strand Yaqui meanings, his table"]
    passed = first["rate"] >= y["bar"]
    return {
        "question": "would the scored Yaqui-Coptic test find a layer of the size his sets claim "
        "for Yaqui, planted by his own Egyptian sound table?",
        "detect_level": level,
        "bar": y["bar"],
        **counts,
        "variants": variants,
        "passed": passed,
        "verdict": (
            "the Yaqui-Coptic negative holds at his Yaqui size"
            if passed
            else "the Yaqui-Coptic negative was uninformative at his Yaqui size"
        ),
    }


# ---------------------------------------------------------------------------------------------
# Task 2: real loans at the claimed density


@functools.cache
def _borrow_sources() -> dict[str, str]:
    with (ua.WOLD / "borrowings.csv").open(encoding="utf-8", newline="") as fh:
        return {r["Target_Form_ID"]: r["Source_languoid"] for r in csv.DictReader(fh)}


def wold_split(rows, params, lang, donor, loan_values, native_values, sources):
    """(loans from ``donor``, native words) of one WOLD language: first usable form per meaning."""
    loans: dict[str, tuple[int, int]] = {}
    native: dict[str, tuple[int, int]] = {}
    for r in rows:
        if r["Language_ID"] != lang or r["Parameter_ID"] not in params:
            continue
        cls = ua.ipa_word(r.get("Segments") or "")
        if cls is None:
            continue
        cid = params[r["Parameter_ID"]]
        if r["Borrowed"] in loan_values and sources.get(r["ID"], "").startswith(donor):
            loans.setdefault(cid, cls)
        elif r["Borrowed"] in native_values:
            native.setdefault(cid, cls)
    return loans, {m: c for m, c in native.items() if m not in loans}


def draw(loans: dict, native: dict, donor: dict, n: int, k: int, rng):
    """Classes of one draw: k loan meanings and n - k native ones, or None if too few."""
    lm = sorted(set(loans) & set(donor), key=ua._mkey)
    nm = sorted(set(native) & set(donor), key=ua._mkey)
    if k > len(lm) or n - k > len(nm):
        return None
    pick = [lm[i] for i in rng.choice(len(lm), k, replace=False)] + [
        nm[i] for i in rng.choice(len(nm), n - k, replace=False)
    ]
    word = {**native, **{m: loans[m] for m in pick[:k]}}
    return np.array([word[m][0] for m in pick]), np.array([donor[m][0] for m in pick])


def multi_draw(splits: dict, donor: dict, n: int, k: int, share: float, min_meanings: int, rng):
    """One frame for the summed test: k meanings at least ``share`` of the varieties borrowed,
    n - k that none borrowed; each variety its loan there, else its native word. None if short."""
    nv = len(splits)
    count = {m: sum(m in lo for lo, _ in splits.values()) for m in donor}
    lm = sorted((m for m, c in count.items() if c / nv >= share), key=ua._mkey)
    nm = sorted(
        (m for m, c in count.items() if c == 0 and any(m in na for _, na in splits.values())),
        key=ua._mkey,
    )
    if k > len(lm) or n - k > len(nm):
        return None
    frame = [lm[i] for i in rng.choice(len(lm), k, replace=False)] + [
        nm[i] for i in rng.choice(len(nm), n - k, replace=False)
    ]
    varieties = []
    for lo, na in splits.values():
        cls = [lo.get(m) or na.get(m) for m in frame]
        mask = np.array([c is not None for c in cls])
        if mask.sum() >= min_meanings:
            varieties.append((mask, np.array([c[0] for c in cls if c is not None])))
    if not varieties:
        return None
    return varieties, np.array([donor[m][0] for m in frame])


class ShortCheck:
    """The real-loan check at any (n, k); lists loaded once."""

    def __init__(self, cfg: dict, data: ua.Data):
        self.cfg, self.data = cfg, data
        u = cfg["lab"]["utoaztecan"]
        self.u, self.s = u, u["short_check"]
        self.level = u["alpha"] / len(u["targets"])
        rows, params, _ = data.wold()
        src = _borrow_sources()
        split = functools.partial(
            wold_split, rows, params, loan_values=set(u["loan_values"]),
            native_values=set(self.s["native_values"]), sources=src,
        )  # fmt: skip
        self.pairs = [(b, d, spec, *split(lang=b, donor=d)) for b, d, spec in self.s["pairs"]]
        mdonor, mspec = self.s["multi_donor"]
        self.multi = (mspec, {v: split(lang=v, donor=mdonor) for v in self.s["multi_varieties"]})
        self.cache: dict = {}

    def _rng(self, *parts):
        return np.random.default_rng(ua._seed(self.s["seed"], *parts))

    def _pairs_arm(self, n: int, k: int, kind: str) -> list[dict]:
        rows = []
        for b, d, spec, loans, native in self.pairs:
            donor = self.data.get(spec)
            rng = self._rng(kind, b, d, n, k)
            hits = hits_a = built = 0
            for _ in range(self.s["draws"]):
                got = draw(loans, native, donor, n, k, rng) if donor else None
                if got is None:
                    break
                p = ua.perm_test(got[0], got[1], self.s["shuffles"], rng)["p"]
                hits += p < self.level
                hits_a += p < self.u["alpha"]
                built += 1
            rows.append({"pair": [b, spec], "loans_available": len(set(loans) & set(donor or {})),
                         "native_available": len(set(native) & set(donor or {})), "draws": built,
                         "found_at_holm_level": hits, "at_alpha": hits_a})  # fmt: skip
        return rows

    def _negatives_arm(self, n: int) -> list[dict]:
        ka = self.u["known_answer"]
        rows = []
        for sa, sb in [*ka["negative"], *ka["decoys"]]:
            la, lb = self.data.get(sa), self.data.get(sb)
            ms = ua.shared(la, lb) if la is not None and lb is not None else []
            if len(ms) < n:
                rows.append({"pair": [sa, sb], "shared": len(ms), "draws": 0, "at_alpha": 0})
                continue
            rng = self._rng("negative", sa, sb, n)
            a1, _, b1, _ = ua.pair_arrays(la, lb, ms)
            hits = 0
            for _ in range(self.s["draws"]):
                idx = rng.choice(len(ms), n, replace=False)
                hits += (
                    ua.perm_test(a1[idx], b1[idx], self.s["shuffles"], rng)["p"] < self.u["alpha"]
                )
            rows.append({"pair": [sa, sb], "shared": len(ms), "draws": self.s["draws"],
                         "at_alpha": int(hits)})  # fmt: skip
        return rows

    def _multi_arm(self, n: int, k: int) -> dict:
        spec, splits = self.multi
        donor = self.data.get(spec)
        rng = self._rng("multi", n, k)
        hits = hits_a = built = 0
        for _ in range(self.s["draws"]):
            got = multi_draw(splits, donor, n, k, self.s["multi_min_share"],
                             self.u["min_meanings"], rng)  # fmt: skip
            if got is None:
                break
            p = ua.multi_perm_test(got[0], got[1], self.s["shuffles"], rng)["p"]
            hits += p < self.level
            hits_a += p < self.u["alpha"]
            built += 1
        return {"donor": spec, "varieties": list(splits), "k": k, "draws": built,
                "found_at_holm_level": hits, "at_alpha": hits_a}  # fmt: skip

    def at(self, n: int, k: int, multi: bool) -> dict:
        key = (n, k, multi)
        if key not in self.cache:
            self.cache[key] = self._multi(n, k) if multi else self._single(n, k)
        return self.cache[key]

    def _single(self, n: int, k: int) -> dict:
        res: dict = {"n": n, "k": k, "multi": False}
        if k < 1:
            return res | {"passed": False, "why": "no claimed meaning of this strand in the frame"}
        loans = self._pairs_arm(n, k, "loans")
        quiet = self._pairs_arm(n, 0, "no-loans")
        neg = self._negatives_arm(n)
        built = [r for r in loans if r["draws"] == self.s["draws"]]
        found = sum(r["found_at_holm_level"] for r in built)
        tried = sum(r["draws"] for r in built)
        false_rows = [r for r in quiet if r["draws"] == self.s["draws"]] + [
            r for r in neg if r["draws"] == self.s["draws"]
        ]
        false = sum(r["at_alpha"] for r in false_rows)
        ftried = sum(r["draws"] for r in false_rows)
        res |= {
            "pairs_built": len(built),
            "found_rate": round(found / tried, 3) if tried else None,
            "false_rate": round(false / ftried, 3) if ftried else None,
            "false_draws": ftried,
            "loans": loans,
            "no_loans": quiet,
            "negatives": neg,
        }
        res["passed"] = bool(
            len(built) >= self.s["min_pairs"]
            and res["found_rate"] >= self.s["detect_bar"]
            and ftried
            and res["false_rate"] <= self.s["false_bar"]
        )
        if not res["passed"]:
            res["why"] = self._why(res)
        return res

    def _multi(self, n: int, k: int) -> dict:
        res: dict = {"n": n, "k": k, "multi": True}
        if k < 1:
            return res | {"passed": False, "why": "no claimed meaning of this strand in the frame"}
        loans, quiet = self._multi_arm(n, k), self._multi_arm(n, 0)
        full = self.s["draws"]
        res |= {
            "pairs_built": int(loans["draws"] == full),
            "found_rate": round(loans["found_at_holm_level"] / full, 3)
            if loans["draws"] == full
            else None,
            "false_rate": round(quiet["at_alpha"] / full, 3) if quiet["draws"] == full else None,
            "false_draws": quiet["draws"],
            "loans": loans,
            "no_loans": quiet,
        }
        res["passed"] = bool(
            res["found_rate"] is not None
            and res["false_rate"] is not None
            and res["found_rate"] >= self.s["detect_bar"]
            and res["false_rate"] <= self.s["false_bar"]
        )
        if not res["passed"]:
            res["why"] = self._why(res, multi=True)
        return res

    def _why(self, res: dict, multi: bool = False) -> str:
        if multi and res["found_rate"] is None:
            return "too few shared loan or native meanings to build the multi-variety known answer"
        if not multi and res["pairs_built"] < self.s["min_pairs"]:
            return f"only {res['pairs_built']} pairs can be built at this size"
        if res["false_rate"] is None:
            return "no no-loan draws could be built"
        parts = []
        if res["found_rate"] < self.s["detect_bar"]:
            parts.append(f"real loans found in {res['found_rate']:.0%}")
        if res["false_rate"] > self.s["false_bar"]:
            parts.append(f"no-loan draws at p < alpha in {res['false_rate']:.0%}")
        return "; ".join(parts)


def target_ks(cfg: dict, data: ua.Data, frames: dict) -> dict[str, dict]:
    """Strand-matched k (primary) and the old all-strand family-wide k, per target."""
    u = cfg["lab"]["utoaztecan"]
    s, y = u["short_check"], u["yaqui_planted"]
    sets, index, _ = _stubbs()
    yaqui = citing(sets, y["languages"])
    every = sorted(sets)
    old = ua.claimed_meanings(ua.stubbs_text(), data)
    res = {}
    for name, f in frames.items():
        if "meanings" not in f:
            continue
        sa, sb = f["pair"]
        strand = s["donor_strand"][sb]
        nums = yaqui if sa == "wold:Yaqui" else every
        mine = claimed(nums, sets, index, data.concept_keys, s["strands"][strand])
        fr = set(f["meanings"])
        res[name] = {"strand": strand, "from": "Yaqui sets" if nums is yaqui else "all sets",
                     "k": len(mine & fr), "k_old": len(old & fr)}  # fmt: skip
    return res


def short_check(cfg: dict) -> dict:
    u = cfg["lab"]["utoaztecan"]
    data = ua.Data(cfg)
    frames = ua.target_frames(data, cfg)
    ks = target_ks(cfg, data, frames)
    chk = ShortCheck(cfg, data)
    first = json.loads((ua.OUT / "result.json").read_text())
    targets, ps = {}, {}
    for name, f in frames.items():
        if name == u["yaqui_planted"]["target"]:
            continue
        row = {"pair": f["pair"], "n": f.get("n"), **ks.get(name, {})}
        if "state" in f:
            targets[name] = row | {"check": None, "verdict": f["state"]}
            continue
        c = chk.at(f["n"], row["k"], f["multi"])
        old = chk.at(f["n"], row["k_old"], f["multi"])
        row["check"] = {k: c.get(k) for k in ("passed", "found_rate", "false_rate", "pairs_built",
                                               "false_draws", "why")}  # fmt: skip
        row["check_at_old_k"] = {k: old.get(k) for k in ("passed", "found_rate", "false_rate")}
        if c["passed"]:
            sc = ua.score_target(name, f, data, cfg, data.borrowed_score())
            row["score"] = {k: sc.get(k) for k in ("n", "score", "p", "z", "p_two", "varieties")}
            row["skew"] = sc.get("skew")
            ps[name] = sc["p"]
        targets[name] = row
    ref = u["yaqui_planted"]["target"]
    ps[ref] = first["targets"][ref]["p"]
    adj = ua.holm({k: ps.get(k, 1.0) for k in frames})
    for name, row in targets.items():
        if "score" not in row:
            if row.get("check") is not None:
                row["verdict"] = "cannot tell (the short-list check missed at this size)"
            continue
        row["p_holm"] = adj[name]
        if adj[name] < u["alpha"]:
            sk = (row.get("skew") or {}).get("borrowable_end")
            row["verdict"] = (
                "signal (multilateral; skew not computed)"
                if row["skew"] is None
                else ("yes" if sk else "signal without the skew (no verdict)")
            )
        else:
            row["verdict"] = "no layer of the (strand-matched) size claimed in these lists"
    sizes = {f"{n}/{k}/{'multi' if m else 'pair'}": v for (n, k, m), v in chk.cache.items()}
    return {
        "question": "a known-answer check that can work on short lists: real loans at the claimed "
        "density found, no-loan draws quiet; targets scored only where it passes",
        "detect_level": chk.level,
        "bars": {k: chk.s[k] for k in ("detect_bar", "false_bar", "min_pairs", "draws")},
        "holm_includes": {ref: ps[ref], "note": "Yaqui-Coptic p from result.json; unscored = 1"},
        "targets": targets,
        "checks": sizes,
        "missing": data.missing,
    }


# ---------------------------------------------------------------------------------------------
# Task 3: a second model on the mapping readings (post hoc; simulated judging)


def read_jsonl(path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def agree_jobs(jobs: list[dict], per_language: int, seed: int) -> list[dict]:
    """A seeded sample per lexicon (Hebrew ``map-oshl-``, Coptic ``map-cdo-``), id + ``#2``."""
    rng = np.random.default_rng(seed)
    res = []
    for which in ("oshl", "cdo"):
        mine = [j for j in jobs if j["id"].startswith(f"map-{which}-")]
        pick = sorted(rng.choice(len(mine), min(per_language, len(mine)), replace=False).tolist())
        res += [{**mine[i], "id": mine[i]["id"] + "#2"} for i in pick]
    return res


def mappings_agree(cfg: dict) -> dict:
    m = cfg["lab"]["utoaztecan"]["mappings_agree"]
    first = read_jsonl(ua.PRIV / "answers_mappings.jsonl")
    second = read_jsonl(AGREE_ANSWERS)
    asked = read_jsonl(AGREE_JOBS)
    res = {
        "label": JUDGING,
        "post_hoc": "asked after the 2026-11-28 sonnet answers were seen",
        "second_model": m["model"],
        "asked": len(asked),
        "answered": len({a["id"] for a in second}),
        "overall": agreement(first, second),
    }
    for which, name in (("oshl", "Biblical Hebrew"), ("cdo", "Coptic")):
        res[name] = agreement(first, [a for a in second if a["id"].startswith(f"map-{which}-")])
    res["unreadable_second"] = sum(parse_yes_no(a["reply"]) is None for a in second)
    res["complete"] = res["answered"] == res["asked"] and res["overall"].get("unreadable") == 0
    return res


# ---------------------------------------------------------------------------------------------
# A second model on the 79 set readings (card 2026-12-05; post hoc; simulated judging)

SETS_JOBS = ua.PRIV / "his_sets_agree_jobs.jsonl"
SETS_ANSWERS = ua.PRIV / "his_sets_agree_answers.jsonl"
SETS_JSON = ua.OUT / "his_sets_agree.json"


def sets_jobs(jobs: list[dict]) -> list[dict]:
    """The set-reading questions (``set-N``), word for word, id + ``#2``."""
    return [{**j, "id": j["id"] + "#2"} for j in jobs if j["id"].startswith("set-")]


def kappa(pairs: list[tuple]) -> dict:
    """Observed agreement and Cohen's kappa over any categories."""
    n = len(pairs)
    if not n:
        return {"items": 0}
    po = sum(x == y for x, y in pairs) / n
    cats = {c for p in pairs for c in p}
    pe = sum(
        (sum(x == c for x, _ in pairs) / n) * (sum(y == c for _, y in pairs) / n) for c in cats
    )
    k = (po - pe) / (1 - pe) if pe < 1 else 1.0
    return {"items": n, "observed": round(po, 3), "kappa": round(k, 3)}


def _readings(rows: list[dict]) -> dict[int, dict | None]:
    res = {}
    for r in rows:
        num = int(r["id"].split("#")[0].removeprefix("set-"))
        res[num] = ua.parse_answer({**r, "id": f"set-{num}"})
    return res


def sets_agreement(records: list[dict], first: list[dict], second: list[dict], table: dict,
                   max_positions: int) -> dict:  # fmt: skip
    """Strand, forms and step 1's rule check under each model's reading of the same sets."""
    a = _readings([r for r in first if r["id"].startswith("set-")])
    b = _readings(second)
    recs = {r["set"]: r for r in records if not r["machine_readable"]}
    both = sorted(n for n in recs if isinstance(a.get(n), dict) and isinstance(b.get(n), dict))
    unread = sorted(n for n in recs if n not in both)

    def strand(x: dict) -> str:
        return str(x.get("stratum") or "unclear").strip().lower()

    def skel(x: dict) -> tuple:
        return tuple(ua.ne_symbols(str(x.get("ne_form") or ""))[:max_positions])

    def uas(x: dict) -> tuple:
        return tuple(ua.ua_symbols(str(x.get("ua_form") or "")))

    ja = {n: ua.judged_record(recs[n], a[n], table, max_positions) for n in both}
    jb = {n: ua.judged_record(recs[n], b[n], table, max_positions) for n in both}

    def tally(js: dict) -> dict:
        read = [j for j in js.values() if j["readable"]]
        return {"read": len(read), "obey_every_position": sum(bool(j["obeys_table"]) for j in read),
                "obey_first_consonant": sum(bool(j["obeys_first"]) for j in read)}  # fmt: skip

    read_both = [n for n in both if ja[n]["readable"] and jb[n]["readable"]]
    return {
        "sets": len(recs),
        "both_readable_replies": len(both),
        "left_out_unreadable": unread,
        "strand": kappa([(strand(a[n]), strand(b[n])) for n in both]),
        "same_near_eastern_consonants": sum(skel(a[n]) == skel(b[n]) for n in both),
        "same_uto_aztecan_consonants": sum(uas(a[n]) == uas(b[n]) for n in both),
        "rule_check_first": tally(ja),
        "rule_check_second": tally(jb),
        "read_under_both": len(read_both),
        "obeys_every_position": kappa(
            [(bool(ja[n]["obeys_table"]), bool(jb[n]["obeys_table"])) for n in read_both]
        ),  # fmt: skip
        "per_set": [
            {
                "set": n,
                "strand": [strand(a[n]), strand(b[n])],
                "read": [ja[n]["readable"], jb[n]["readable"]],
                "obeys": [ja[n].get("obeys_table"), jb[n].get("obeys_table")],
            }
            for n in both
        ],  # fmt: skip
    }


def main(cmd: str) -> int:
    from metadata import config

    cfg = config.load()
    if cmd == "yaqui-planted":
        res = ua._stamp(yaqui_planted(cfg))
        out(PLANTED_JSON).write_text(json.dumps(res, indent=1) + "\n")
        brief = {k: v for k, v in res.items() if k != "variants"}
        print(json.dumps(brief, indent=1))
        for name, v in res["variants"].items():
            print(f"{name}: n {v['n']} k {v['k']} rate {v['rate']} (at alpha {v['rate_at_alpha']})")
        return 0
    if cmd == "short-check":
        res = ua._stamp(short_check(cfg))
        out(SHORT_JSON).write_text(json.dumps(res, indent=1) + "\n")
        for name, r in res["targets"].items():
            print(name, r.get("n"), r.get("k"), r.get("k_old"), r.get("check"),
                  r.get("p_holm"), r.get("verdict"))  # fmt: skip
        return 0
    if cmd == "his-sets-agree-jobs":
        js = sets_jobs(read_jsonl(ua.PRIV / "judge_his_way.jsonl"))
        out(SETS_JOBS).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in js))
        print(f"{len(js)} questions -> {SETS_JOBS}")
        return 0
    if cmd == "his-sets-agree":
        h = cfg["lab"]["utoaztecan"]
        records = read_jsonl(ua.PRIV / "his_way_sample.jsonl")
        first = read_jsonl(ua.PRIV / "answers_his_way.jsonl")
        table, mp = _stubbs()[2], h["his_way"]["max_positions"]
        res = sets_agreement(records, first, read_jsonl(SETS_ANSWERS), table, mp)
        res = ua._stamp({"label": "simulated judging by an AI model (lab.judge): sonnet first, "
                         f"{h['his_way_agree']['model']} second; not a person",
                         "post_hoc": "asked after the 2026-11-23 sonnet readings were seen",
                         "asked": len(read_jsonl(SETS_JOBS)), **res})  # fmt: skip
        out(SETS_JSON).write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps({k: v for k, v in res.items() if k != "per_set"}, indent=1))
        return 0 if not res["left_out_unreadable"] and res["sets"] == res["asked"] else 1
    m = cfg["lab"]["utoaztecan"]["mappings_agree"]
    if cmd == "mappings-agree-jobs":
        js = agree_jobs(read_jsonl(ua.PRIV / "judge_mappings.jsonl"), m["per_language"], m["seed"])
        out(AGREE_JOBS).write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in js))
        print(f"{len(js)} questions -> {AGREE_JOBS}")
        return 0
    res = ua._stamp(mappings_agree(cfg))
    out(AGREE_JSON).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))
    return 0 if res["complete"] else 1
