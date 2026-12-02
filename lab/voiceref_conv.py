"""BOM-100 follow-up: one voice reference tuned to convergence, and the 55-author check.

The equal-dose references of ``lab.voiceref`` (2,048 / 8,192 tokens, 3 steps) barely moved from
the base model. This tunes **one** reference on a large scripture-voice sample by writers dead
before September 1827 (the study's register-placebo primary group, ``data/benchmark/part2/
placebo.json``, minus BOM-99's set writers), in the two-voices form (lower case, long-s repaired,
King James 5-grams dropped), epoch by epoch until a held-out tail of each writer stops improving
(``lab.voice_reference.converged``; the best epoch's weights kept). Then:

(a) it scores the held-out chunks of the ``lab.twovoices_alm`` runs, and ``lab.voiceref.analyse``
runs unchanged with it in place of the equal-dose R_out (cross-voice, same-voice, placebo, W1-W3);

(b) the 55-author check: the study's 125M pool table (``data/benchmark/alm_<size>_pool.json``,
1,070 tests x 55 models, author loss minus base loss) is re-referenced, score minus d, d = the
reference's loss minus the base model's on that test (both on the test in the reference's form).
d is one number per test, so unscaled attributions cannot change (checked); on the study's
strict per-model scale (``eval.list_size.scale_scores``, the BOM-90 split) they can, so accuracy
on the study's random and similar lists (``eval.list_size.lists``) is compared there, by author.

Card, written first: ``data/private/lab/owner/2026-12-02-voice-reference-converged/card.md``.
Weights and losses in ``data/corpus/lab/voice_reference/converged/`` (not git); the result holds
ids and numbers only. The Book of Mormon is not read, trained on or scored.

Usage::

    python -m lab.voiceref_conv plan    # the sample: writers, tokens, validation (CPU, seconds)
    python -m lab.voiceref_conv train   # Mac GPU (queue): train, score chunks and tests; resumes
    python -m lab.voiceref_conv run     # -> lab.voice_reference.converged.out (seconds)
"""

from __future__ import annotations

import argparse
import json
import subprocess
import time
from pathlib import Path

import numpy as np

from lab import twovoices as tv
from lab import twovoices_alm as alm2
from lab import voiceref as vref
from lab.paths import out
from metadata import config

WORK = vref.WORK / "converged"
BOM = "the Book of Mormon is not read, trained on or scored by this run (lesson 11)"


def settings(cfg: dict) -> dict:
    return cfg["lab"]["voice_reference"]["converged"]


# ------------------------------------------------------------------------------ the sample


def split_val(ids: list[int], share: float) -> tuple[list[int], list[int]]:
    """(train, validation): the last ``share`` of ``ids`` (at least one token) is validation."""
    k = max(1, round(len(ids) * share))
    return ids[:-k], ids[-k:]


def sample(cfg: dict) -> dict[str, list[int]]:
    """{writer: token ids} of the configured placebo writers, all their study texts, in the
    two-voices form (``tv.tokens``, ``tv.drop_kjv``). ``ValueError`` if a writer is missing."""
    from tokenizers import Tokenizer

    from eval.part2_decoys import _placebo_words
    from timelocked_lm.release import TOKENIZER

    n = cfg["lab"]["two_voices"]["kjv_ngram"]
    vocab, grams = tv.kjv_vocab_and_grams(n)
    tok = Tokenizer.from_file(str(TOKENIZER))
    got = _placebo_words()
    res = {}
    for w in settings(cfg)["writers"]:
        texts = got.get(f"primary:{w}")
        if texts is None:
            raise ValueError(f"{w} is not in the placebo primary group")
        words = []
        for ws in texts:
            words += tv.drop_kjv(tv.tokens(" ".join(ws), vocab)[0], grams, n)
        res[w] = tok.encode(" ".join(words)).ids
    return res


def plan_summary(ids: dict[str, list[int]], share: float) -> dict:
    rows = {}
    for w, x in ids.items():
        tr, va = split_val(x, share)
        rows[w] = {"tokens": len(x), "train": len(tr), "validation": len(va)}
    return {"writers": rows, "train_tokens": sum(r["train"] for r in rows.values()),
            "validation_tokens": sum(r["validation"] for r in rows.values())}  # fmt: skip


# ------------------------------------------------------------------------------ convergence


def stop_rule(curve: list[float], min_delta: float, patience: int, max_epochs: int
              ) -> tuple[bool, int, str]:  # fmt: skip
    """(stop, best epoch, why) for validation losses ``curve`` (index 0 = before tuning). An
    epoch improves if it is at least ``min_delta`` below the best so far."""
    best, since = 0, 0
    for e in range(1, len(curve)):
        if curve[e] <= curve[best] - min_delta:
            best, since = e, 0
        else:
            since += 1
    if since >= patience:
        return True, best, "converged"
    if len(curve) - 1 >= max_epochs:
        return True, best, "not converged (epoch cap)"
    return False, best, "running"


def _windows(ids: list[int], window: int) -> list[list[int]]:
    return [ids[i : i + window] for i in range(0, len(ids) - window + 1, window)]


def train_converged(cfg: dict, model, ids: dict[str, list[int]], dev: str) -> dict:
    """Tune ``model`` in place to the stop rule; returns the record (curve, best epoch). The
    recipe is ``alm.benchmark.finetune``'s (sequence, batch, AdamW, clip, learning rate) with one
    optimizer through every epoch; the best epoch's weights are loaded back at the end."""
    import torch

    from alm.benchmark import window_losses
    from timelocked_lm.release import EOT, TOKENIZER

    a, t, c = cfg["alm"], cfg["timelocked_lm"], settings(cfg)
    lr = t["finetune_lr"]
    from tokenizers import Tokenizer

    eot = Tokenizer.from_file(str(TOKENIZER)).token_to_id(EOT)
    train_ids, val = [], []
    for x in ids.values():
        tr, va = split_val(x, c["val_share"])
        train_ids += [*tr, eot]
        val += _windows(va, a["score_window"])
    if not val:
        raise ValueError("no full validation window: the sample is too small")
    arr = np.array(train_ids, dtype=np.int32)
    seqs = torch.from_numpy(arr[: len(arr) // a["seq"] * a["seq"]].reshape(-1, a["seq"]))
    seed = config.derive_seed(
        f"{a['train_seed']}:{cfg['lab']['voice_reference']['seed']}:converged", cfg
    )
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    opt = torch.optim.AdamW(model.parameters(), lr=lr, betas=tuple(t["adam_betas"]),
                            weight_decay=t["weight_decay"])  # fmt: skip

    def val_loss() -> float:
        model.eval()
        return float(np.mean([w[0] for w in window_losses(model, val, a["score_window"], dev,
                                                           rows=alm2.SCORE_ROWS)]))  # fmt: skip

    curve, steps, t0 = [val_loss()], 0, time.time()
    best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
    print(f"converged: {len(seqs)} sequences, {len(val)} validation windows, "
          f"epoch 0 loss {curve[0]:.4f}", flush=True)  # fmt: skip
    while True:
        model.train()
        order = rng.permutation(len(seqs))
        for i in range(0, len(order), a["batch"]):
            batch = order[i : i + a["batch"]]
            for j in range(0, len(batch), alm2.MICRO):
                xy = seqs[batch[j : j + alm2.MICRO]].long().to(dev)
                loss = model(xy[:, :-1], xy[:, 1:]) * (len(batch[j : j + alm2.MICRO]) / len(batch))
                loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), t["grad_clip"])
            opt.step()
            opt.zero_grad(set_to_none=True)
            steps += 1
        curve.append(val_loss())
        stop, best, why = stop_rule(curve, c["min_delta"], c["patience"], c["max_epochs"])
        if best == len(curve) - 1:
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
        print(f"  epoch {len(curve) - 1}: validation {curve[-1]:.4f} (best epoch {best}), "
              f"{(time.time() - t0) / 60:.1f} min", flush=True)  # fmt: skip
        if stop:
            break
    model.load_state_dict(best_state)
    model.eval()
    del opt
    alm2.free(dev)
    return {"seed": seed, "lr": lr, "sequences": len(seqs), "steps": steps,
            "steps_per_epoch": -(-len(seqs) // a["batch"]), "validation_windows": len(val),
            "curve": [round(x, 5) for x in curve], "best_epoch": best, "stopped": why,
            "sec": round(time.time() - t0, 1)}  # fmt: skip


# ------------------------------------------------------------------------------ the GPU job


def bench_tests(cfg: dict) -> list[list[int]]:
    """The 1,070 pool tests in record order, each in the reference's form (token ids)."""
    from tokenizers import Tokenizer

    from alm.benchmark import pool_plan
    from timelocked_lm.release import TOKENIZER

    n = cfg["lab"]["two_voices"]["kjv_ngram"]
    vocab, grams = tv.kjv_vocab_and_grams(n)
    tok = Tokenizer.from_file(str(TOKENIZER))
    return [tok.encode(" ".join(tv.drop_kjv(tv.tokens(" ".join(x["words"]), vocab)[0], grams, n)))
            .ids for x in pool_plan(cfg)["tests"]]  # fmt: skip


def _save(path: Path, x: np.ndarray, rec: dict) -> None:
    tmp = path.with_suffix(".tmp.npy")
    np.save(out(tmp), x)
    tmp.replace(path.with_suffix(".npy"))
    out(path.with_suffix(".json")).write_text(json.dumps(rec))  # written last: the done mark


def train(cfg: dict) -> int:
    import torch

    from alm.benchmark import _base, _device, window_losses

    a, c = cfg["alm"], settings(cfg)
    size = cfg["lab"]["two_voices_alm"]["size"]
    dev = _device()
    model = _base(size, cfg).to(dev).eval()
    wpath = WORK / "model.pt"

    def score(tests: list[list[int]]) -> np.ndarray:
        got = window_losses(model, tests, a["score_window"], dev, rows=alm2.SCORE_ROWS)
        if any(not w for w in got):
            raise RuntimeError("a test is shorter than one scoring window")
        return np.array([np.mean(w) for w in got], dtype=np.float64)

    t0 = time.time()
    # the base model first, on the 1,070 tests (needs no training)
    if not (WORK / "bench_base.json").exists():
        tests = bench_tests(cfg)
        print(f"base on {len(tests)} pool tests", flush=True)
        _save(WORK / "bench_base", score(tests), {"tests": len(tests), "model": size,
                                                  "sec": round(time.time() - t0, 1)})  # fmt: skip
    if not (WORK / "model.json").exists():
        ids = sample(cfg)
        out(WORK / "plan.json").write_text(json.dumps(plan_summary(ids, c["val_share"]), indent=1))
        rec = train_converged(cfg, model, ids, dev)
        torch.save({k: v.cpu() for k, v in model.state_dict().items()}, out(WORK / "model.pt.tmp"))
        (WORK / "model.pt.tmp").replace(wpath)
        rec["weights_sha256"] = alm2._sha(wpath)
        out(WORK / "model.json").write_text(json.dumps(rec))
    else:
        model.load_state_dict(torch.load(wpath, map_location="cpu"))
        model.eval()
    p = alm2.plan(cfg)
    for run in c["runs"]:
        if (WORK / f"chunks_{run}.json").exists():
            continue
        tests = [x[3] for x in alm2.tests_of(p["runs"][run]["units"])]
        n_base = len(np.load(alm2.WORK / run / "base.npy"))
        if n_base != len(tests):
            raise RuntimeError(f"{run}: {len(tests)} chunks planned, {n_base} in base.npy")
        t1 = time.time()
        got = score(tests)
        _save(WORK / f"chunks_{run}", got, {"chunks": len(tests),
                                            "sec": round(time.time() - t1, 1)})  # fmt: skip
        print(f"  {run}: {len(tests)} chunks, {time.time() - t1:.0f} s", flush=True)
    if not (WORK / "bench_ref.json").exists():
        tests = bench_tests(cfg)
        t1 = time.time()
        _save(WORK / "bench_ref", score(tests), {"tests": len(tests),
                                                 "sec": round(time.time() - t1, 1)})  # fmt: skip
        print(f"  reference on {len(tests)} pool tests, {(time.time() - t1) / 60:.1f} min",
              flush=True)  # fmt: skip
    print(f"done in {(time.time() - t0) / 60:.1f} min", flush=True)
    return 0


# ------------------------------------------------------------------------------ analysis (a)


def rename(x, old: str, new: str):
    """``x`` with every dict key containing ``old`` renamed (nested)."""
    if isinstance(x, dict):
        return {k.replace(old, new): rename(v, old, new) for k, v in x.items()}
    return x


def two_voices(cfg: dict) -> dict:
    """The earlier card's analysis per run, with the converged reference as the voice reference
    (key ``voice_conv``), beside the equal-dose R_out's scaled cross-voice numbers."""
    p = alm2.plan(cfg)
    prev = {}
    if vref.OUT.exists():
        old = json.loads(vref.OUT.read_text())["runs"]
        prev = {r: {"cross_voice_scaled": v["scorings"]["voice_out_scaled"]["cross_voice"]["macro"],
                    "minus_base_ci": v["scorings"]["voice_out_scaled"]["cross_voice"][
                        "minus_base_scaled_ci"]} for r, v in old.items()}  # fmt: skip
    res: dict = {"runs": {}, "not_attempted": {}}
    judged = {}
    for run in settings(cfg)["runs"]:
        rp = p["runs"][run]
        f = WORK / f"chunks_{run}.npy"
        if not f.exists():
            res["not_attempted"][run] = "reference not scored on this run's chunks"
            continue
        writers = sorted({k.split("|")[0] for k in rp["units"]})
        meta = [(w, v, i) for w, v, i, _ in alm2.tests_of(rp["units"])]
        base = np.load(alm2.WORK / run / "base.npy")
        L = np.stack([np.load(alm2.WORK / run / f"{w}__{v}.npy")
                      for w in writers for v in tv.VOICES], axis=1)  # fmt: skip
        ref = np.load(f)
        r = vref.analyse(L, base, ref, None, meta, writers, cfg)
        crit = judged[run] = vref.judge(r, cfg)
        d = ref - base
        r = rename(r, "voice_out", "voice_conv")
        r.update({"sequences": rp["sequences"], "writers": writers, "criteria": crit,
                  "mean_loss": {"base": round(float(base.mean()), 4),
                                "voice_conv": round(float(ref.mean()), 4)},
                  "mean_reference_minus_base": {v: round(float(d[[m[1] == v for m in meta]]
                                                               .mean()), 4) for v in tv.VOICES},
                  "equal_dose_R_out": prev.get(run)})  # fmt: skip
        res["runs"][run] = r
    res["verdict"] = vref.verdict(judged)
    return res


# ------------------------------------------------------------------------------ analysis (b)


def strict_scale(X: np.ndarray, row_author: list[str], names: list[str], late: set[str]
                 ) -> np.ndarray:  # fmt: skip
    """``eval.list_size.normalised``'s scale for every row: each model's column normed on the
    other author group's rows, a model's own rows left out of its scale."""
    from eval.list_size import scale_scores

    res = np.empty_like(X, dtype=np.float64)
    is_late = np.array([a in late for a in row_author])
    col = {a: i for i, a in enumerate(names)}
    for g in (False, True):
        cohort = X[is_late != g].astype(np.float64).copy()
        for k, a in enumerate(np.array(row_author)[is_late != g]):
            cohort[k, col[a]] = np.nan
        res[is_late == g] = scale_scores(X[is_late == g], cohort)
    return res


def list_accuracy(X: np.ndarray, rows: dict[str, list[int]], names: list[str],
                  lists: dict) -> dict:  # fmt: skip
    """type -> size -> author -> share of the author's tests attributed to it, over its lists
    (lowest score; ties to the first name, as ``eval.list_size``)."""
    col = {a: i for i, a in enumerate(names)}
    res: dict = {}
    for a, by_t in lists.items():
        sub = X[rows[a]]
        for typ, by_n in by_t.items():
            for n, ls in by_n.items():
                hits = [np.mean(np.array(lst)[np.argmin(sub[:, [col[b] for b in lst]], axis=1)]
                                == a) for lst in ls]  # fmt: skip
                res.setdefault(typ, {}).setdefault(n, {})[a] = float(np.mean(hits))
    return res


def boot_diff(d: np.ndarray, B: int, seed: int, level: float) -> list[float]:
    """Interval of the mean of ``d`` (one value per author), authors resampled."""
    rng = np.random.default_rng(seed)
    m = d[rng.integers(0, len(d), size=(B, len(d)))].mean(axis=1)
    return vref.ci(m, level)


def reading(lo: float, hi: float, tol: float) -> str:
    if lo > -tol:
        return "keeps accuracy"
    if hi < 0:
        return "costs accuracy"
    return "cannot tell"


def compare(acc: dict, names: list[str], cfg: dict) -> dict:
    """Per list type and size: base and voice accuracy (scaled and unscaled, mean by author),
    voice minus base scaled with an author-resampled interval and the sign test by author."""
    from eval.clustered import sign_p

    ls, vr = cfg["list_size"], cfg["lab"]["voice_reference"]
    seed = config.derive_seed(f"{vr['seed']}:bench-boot", cfg)
    res: dict = {}
    for typ in acc["base_scaled"]:
        rows = []
        for n in sorted(acc["base_scaled"][typ]):
            g = {k: np.array([acc[k][typ][n][a] for a in names]) for k in acc}
            d = g["voice_scaled"] - g["base_scaled"]
            w, lose = int((d > 0).sum()), int((d < 0).sum())
            lo, hi = boot_diff(d, ls["resamples"], seed, vr["interval"])
            rows.append({"size": n, **{k: round(float(v.mean()), 4) for k, v in g.items()},
                         "voice_minus_base_scaled": round(float(d.mean()), 4),
                         "interval": [lo, hi], "voice_ahead": w, "base_ahead": lose,
                         "tied": len(d) - w - lose, "sign_p": round(sign_p(w, lose), 4),
                         "unscaled_identical": bool(
                             np.array_equal(g["base_unscaled"], g["voice_unscaled"]))})  # fmt: skip
        res[typ] = rows
    return res


def bench(cfg: dict) -> dict:
    from eval.list_size import _load, lists, pool_records

    c = settings(cfg)
    size = c["bench_size"]
    if not (WORK / "bench_ref.json").exists() or not (WORK / "bench_base.json").exists():
        return {"not_attempted": "reference or base not yet scored on the pool tests"}
    recs = pool_records(Path(f"data/benchmark/alm_{size}_pool.json"))
    names = sorted(recs[0]["scores"])
    S = np.array([[r["scores"][b] for b in names] for r in recs])
    d = np.load(WORK / "bench_ref.npy") - np.load(WORK / "bench_base.npy")
    if len(d) != len(recs):
        raise RuntimeError(f"{len(d)} reference losses for {len(recs)} tests")
    row_author = [r["author"] for r in recs]
    rows: dict[str, list[int]] = {}
    for i, a in enumerate(row_author):
        rows.setdefault(a, []).append(i)
    late = {r["author"] for r in recs
            if r["task"].startswith(cfg["list_size"]["normalised"]["later_prefix"])}  # fmt: skip
    lst = lists(_load()["authors"], cfg)
    mats = {"base_unscaled": S, "voice_unscaled": S - d[:, None]}
    mats["base_scaled"] = strict_scale(mats["base_unscaled"], row_author, names, late)
    mats["voice_scaled"] = strict_scale(mats["voice_unscaled"], row_author, names, late)
    acc = {k: list_accuracy(M, rows, names, lst) for k, M in mats.items()}
    cmp_ = compare(acc, names, cfg)
    full = next(r for r in cmp_["random"] if r["size"] == len(names))
    dec = next(r for r in cmp_["similar"] if r["size"] == cfg["list_size"]["decision_size"])
    tol = c["cost_tolerance"]
    repro: dict = {}
    lsj = Path(cfg["list_size"]["out"])
    if lsj.exists():
        cur = json.loads(lsj.read_text())["curves"].get(f"alm_{size}", {})
        repro["list_size_unscaled_max_abs_diff"] = max(
            (abs(r["mean_by_author"] - next(x for x in cmp_[t] if x["size"] == r["size"])
                 ["base_unscaled"]) for t, v in cur.items() for r in v["curve"]), default=None
        )  # fmt: skip
    nj = Path(cfg["list_size"]["normalised"]["out"])
    if nj.exists():
        one = json.loads(nj.read_text())["results"][f"alm_{size}"]["both_directions"]["one"]
        repro["normalised_one"] = {"published_raw": round(one["raw"], 4),
                                   "published_scaled": round(one["scaled"], 4),
                                   "here_raw": full["base_unscaled"],
                                   "here_scaled": full["base_scaled"]}  # fmt: skip
    by_task: dict[str, list[float]] = {}
    for r, x in zip(recs, d, strict=True):
        by_task.setdefault(r["task"], []).append(float(x))
    return {
        "pool_table": f"data/benchmark/alm_{size}_pool.json",
        "authors": len(names),
        "tests": len(recs),
        "scale": "eval.list_size.scale_scores, cohort the other author group (BOM-90 strict)",
        "mean_reference_minus_base": round(float(d.mean()), 4),
        "reference_minus_base_by_task": {
            t: round(float(np.mean(v)), 4) for t, v in sorted(by_task.items())
        },  # fmt: skip
        "unscaled_identical_everywhere": all(
            r["unscaled_identical"] for v in cmp_.values() for r in v
        ),  # fmt: skip
        "curves": cmp_,
        "full_list": full,
        "decision_list": dec,
        "reading_full_list": reading(*full["interval"], tol),
        "reading_decision_list": reading(*dec["interval"], tol),
        "reproduction": repro,
    }


def run_all(cfg: dict) -> dict:
    c = settings(cfg)
    rec = json.loads((WORK / "model.json").read_text()) if (WORK / "model.json").exists() else None
    summ = json.loads((WORK / "plan.json").read_text()) if (WORK / "plan.json").exists() else None
    return {
        "base_model": f"timelocked_lm {cfg['lab']['two_voices_alm']['size']} (125M)",
        "settings": c,
        "book_of_mormon": BOM,
        "sample": summ,
        "training": rec,
        "two_voices": two_voices(cfg) if rec else {"not_attempted": "model not trained"},
        "benchmark_55": bench(cfg),
    }


def table(res: dict) -> str:
    lines = []
    t = res["training"]
    if t:
        lines.append(f"trained: best epoch {t['best_epoch']}, {t['stopped']}; curve {t['curve']}")
    tv_ = res["two_voices"]
    for run, r in tv_.get("runs", {}).items():
        s = r["scorings"]
        cv = s["voice_conv_scaled"]["cross_voice"]
        lines.append(f"{run}: cross-voice scaled base {s['base_scaled']['cross_voice']['macro']}"
                     f" conv {cv['macro']} {cv['macro_ci']} minus base {cv['minus_base_scaled']}"
                     f" {cv['minus_base_scaled_ci']}; same-voice conv "
                     f"{s['voice_conv_scaled']['same_voice_ordinary']['macro']}; "
                     f"{r['criteria']}")  # fmt: skip
    if "verdict" in tv_:
        lines.append(f"two voices verdict: {tv_['verdict']}")
    b = res["benchmark_55"]
    if "full_list" in b:
        for k in ("full_list", "decision_list"):
            r = b[k]
            lines.append(f"55 authors {k} (size {r['size']}): base {r['base_scaled']} voice "
                         f"{r['voice_scaled']} diff {r['voice_minus_base_scaled']} "
                         f"{r['interval']}; unscaled {r['base_unscaled']}")  # fmt: skip
        lines.append(f"reading: {b['reading_full_list']} (full), {b['reading_decision_list']} "
                     f"(12 similar); reproduction {b['reproduction']}")  # fmt: skip
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["plan", "train", "run"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "plan":
        print(json.dumps(plan_summary(sample(cfg), settings(cfg)["val_share"]), indent=1))
        return 0
    if a.cmd == "train":
        return train(cfg)
    res = run_all(cfg)
    res["config_sha256"] = config.sha256_of_config()
    res["commit"] = subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()
    path = Path(settings(cfg)["out"])
    out(path).write_text(json.dumps(res, indent=1) + "\n")
    print(table(res))
    print("->", path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
