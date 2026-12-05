"""BOM-101 full size: score the full-size run's snapshots with the Mac run's commands (lab).

Card: ``data/private/lab/owner/2026-12-05-voice-encoder-full/card.md``; settings
``lab.voice_encoder_full.scored``. Every snapshot of ``data/corpus/lab/voice_encoder_full/run/``
reads the six and seven writers exactly as ``lab.voiceenc_more`` does (its set, chunks, rates and
paired resampling against the second encoder); the snapshots every ``library_every`` steps, plus
the kept one, are scored on the held-out library cross-register AUC and the 'none of these' table
(``lab.voiceenc_eval``'s ``heldout`` and ``nobody``), with the two-voice held-out AUC beside them;
``report`` applies the card's rule to the kept snapshot (the one with the best validation score,
read from the run's log before anything here). The Book of Mormon is not read. Results hold ids and
numbers; vectors stay under ``data/corpus/lab/voice_encoder_full/eval/``.

Usage::

    python -m lab.voiceenc_full_eval embed      # Mac GPU; every snapshot and both study encoders
    python -m lab.voiceenc_full_eval library    # Mac GPU; held-out, two-voice and 'none of these'
    python -m lab.voiceenc_full_eval report     # -> result_voice_encoder_full.json (two_voices)
"""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np

from lab import twovoices as tv
from lab import voiceenc as ve
from lab import voiceenc_eval as vev
from lab import voiceenc_more as vm
from lab.paths import out
from metadata import config

RESULT = tv.OUT / "result_voice_encoder_full.json"


def run_dir(cfg: dict) -> Path:
    return ve.home(cfg, True) / "run"


def evaldir(cfg: dict) -> Path:
    return ve.home(cfg, True) / "eval"


def snapshots(cfg: dict) -> dict[str, Path]:
    """``full_step_XXXXX`` -> weights, every snapshot the run wrote (in step order)."""
    return {f"full_{p.stem}": p for p in sorted(run_dir(cfg).glob("step_*.pt"))}


def olds(cfg: dict) -> dict[str, Path]:
    return {k: Path(p) for k, p in cfg["lab"]["two_voices_enc"]["encoders"].items()}


def kept_step(log_lines: list[str]) -> int | None:
    """The step of the last snapshot the run marked as kept (best validation score)."""
    k = None
    for x in log_lines:
        r = json.loads(x)
        if r.get("kept"):
            k = r["step"]
    return k


def kept(cfg: dict) -> str | None:
    p = run_dir(cfg) / "log.jsonl"
    if not p.exists():
        return None
    s = kept_step(p.read_text().splitlines())
    return None if s is None else f"full_step_{s:05d}"


def library_set(cfg: dict) -> dict[str, Path]:
    """The snapshots scored on the library: every ``library_every`` steps, the kept, the final."""
    every = ve.settings(cfg, True)["scored"]["library_every"]
    snaps = snapshots(cfg)
    pick = {n: p for n, p in snaps.items() if int(n.split("_")[-1]) % every == 0}
    for n in (kept(cfg), next(reversed(snaps), None)):
        if n and n in snaps:
            pick[n] = snaps[n]
    return dict(sorted(pick.items()))


def embed(cfg: dict) -> None:
    _, texts = vm.build(cfg)
    d = evaldir(cfg) / "more"
    for name, path in {**olds(cfg), **snapshots(cfg)}.items():
        if (d / f"{name}.npz").exists():
            print(f"{name}: already embedded, kept (resume)", flush=True)
            continue
        vm.embed(cfg, name, texts, dest=d / f"{name}.npz", path=path)


def voice_heldout(cfg: dict, encs: dict[str, Path]) -> dict:
    """The two-voice AUC on BOM-30's held-out authors with both voices: own scripture-voice
    episode against own ordinary one, decoys other authors' ordinary episodes."""
    v = ve.settings(cfg, True)
    dr = ve.Draws(cfg, full=True)
    vs = dr.voice_verification_set("heldout", v["test_authors"], v["negatives_per_positive"],
                                   "voice_test")  # fmt: skip
    res = {"items": len(vs["items"]), "encoders": {}}
    for name, path in encs.items():
        enc = vev._load(path, cfg)
        res["encoders"][name] = ve.validate(enc, vs, ve.device())
        del enc
    return res


def library(cfg: dict) -> None:
    d = evaldir(cfg)
    lib = library_set(cfg)
    vev.heldout(cfg, {**olds(cfg), **lib}, dest=d / "heldout.json", new=kept(cfg) or "")
    out(d / "voice_heldout.json").write_text(
        json.dumps(voice_heldout(cfg, {**olds(cfg), **lib}), indent=1) + "\n"
    )
    vev.nobody(cfg, {**olds(cfg), **lib}, ddir=d / "nobody", dest=d / "nobody.json")


def _read(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def verdict(more: dict, held: dict | None, nob: dict | None, k: str | None, cfg: dict) -> dict:
    """The card's rule on the kept snapshot ``k`` (see the card's "What counts as a gain")."""
    if k is None or k not in more.get("scores", {}):
        return {"answer": "not attempted", "why": "no kept snapshot scored"}
    pd = more["paired"]["difference_from_v2"].get(k, {})
    ns = pd.get("never_seen")
    sc, v2 = more["scores"][k], more["scores"]["v2"]
    if ns is None:
        one = "not attempted"
    elif ns[0] > 0:
        one = "yes"
    elif sc["cross_voice_macro"]["never_seen"] > v2["cross_voice_macro"]["never_seen"]:
        one = "cannot tell"
    else:
        one = "no"
    six = pd.get("six")
    a = bool(six and six[0] > 0 and sc["cross_voice_macro"]["six"]
             > more["scores"]["bom30"]["cross_voice_macro"]["six"])  # fmt: skip
    w = {vv: sc["known_answer"]["cosine"][vv]["macro"] for vv in tv.VOICES}
    best = {vv: max(more["scores"][e]["known_answer"]["cosine"][vv]["macro"]
                    for e in ("bom30", "v2")) for vv in tv.VOICES}  # fmt: skip
    tol = cfg["lab"]["voice_encoder"]["within_voice_tolerance"]
    b = all(w[vv] >= 0.80 and w[vv] >= best[vv] - tol for vv in tv.VOICES)
    c = None
    if held and k in held["encoders"]:
        c = held["encoders"][k]["all"]["auc"] >= held["encoders"]["v2"]["all"]["auc"]
    n = None
    if nob and k in nob["encoders"]:
        n = nob["encoders"][k]["all"]["auc"] >= nob["encoders"]["v2"]["all"]["auc"] - 0.01
    gain = one == "yes" and b and bool(c) and bool(n)
    return {"kept_snapshot": k, "never_seen_vs_v2": one, "never_seen_paired_difference": ns,
            "mac_rule": {"A": a, "B": b, "C": c}, "nobody_within_0.01": n,
            "gain": gain}  # fmt: skip


def report(cfg: dict) -> dict:
    d = evaldir(cfg)
    encs = {**olds(cfg), **snapshots(cfg)}
    more = vm.score(cfg, encs, d / "more")
    held, nob, vh = (
        _read(d / "heldout.json"),
        _read(d / "nobody.json"),
        _read(d / "voice_heldout.json"),
    )
    k = kept(cfg)
    log = run_dir(cfg) / "log.jsonl"
    val = [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
    res = {
        "exploratory": True,
        "issue": "BOM-101",
        "card": "data/private/lab/owner/2026-12-05-voice-encoder-full/card.md",
        "training": _read(run_dir(cfg) / "run.json"),
        "validation": [
            {k2: r[k2] for k2 in r if k2.startswith("validation") or k2 in ("step", "kept")}
            for r in val
            if "validation_auc" in r
        ],  # fmt: skip
        "kept_snapshot": k,
        "library_snapshots": list(library_set(cfg)),
        "writers": more,
        "heldout": held,
        "voice_heldout": vh,
        "nobody": nob,
        "verdict": verdict(more, held, nob, k, cfg),
        "book_of_mormon": "not read or scored",
        **config.stamp(),
    }
    res["commit"] = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True,
                                   text=True).stdout.strip()  # fmt: skip
    out(RESULT).write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["embed", "library", "report"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "embed":
        embed(cfg)
    elif a.cmd == "library":
        library(cfg)
    else:
        res = report(cfg)
        print(json.dumps(res["verdict"], indent=1))
        for n, r in res["writers"]["scores"].items():
            print(n, r["cross_voice_macro"])
        print("->", RESULT)
    return 0


if __name__ == "__main__":
    np.seterr(all="ignore")
    raise SystemExit(main())
