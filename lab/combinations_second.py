"""BOM-123 What's left (2026-12-04): a second model's blind reading of the referent labels.

The second design (``lab/combinations_judge.py``) labelled each use of "secret combination(s)" by
**simulated judging by an AI model** (sonnet). This asks a different model (opus) the same
questions, word for word, on a fixed sample: every sampled use of 1827 to 1830 (the uses that
decide the verdict), every Book of Mormon, Joseph Smith and control use, ``other_years`` seeded
uses from the other years, and the first check's titled passages. A model, not a person, does this
check. The card is ``data/private/lab/owner/2026-12-04-secret-combinations-second-reading/card.md``;
settings ``lab.combinations.second``. The result holds ids, labels, counts and kappa, no text.

Usage::

    python -m lab.combinations_second jobs    # -> jobs_second.jsonl, jobs_check.jsonl (card folder)
    python -m lab.combinations_second score   # -> .../secret_combinations/second_reading.json
"""

from __future__ import annotations

import argparse
import json
import random
import subprocess
from collections import Counter
from pathlib import Path

from lab import combinations_judge as cj
from lab.paths import NOTES, out
from metadata import config

CARD = NOTES / "owner" / "2026-12-04-secret-combinations-second-reading"
FIRST = cj.CARD
RESULT = cj.c1.OUT / "second_reading.json"
JUDGED = cj.RESULT


def settings(cfg: dict) -> dict:
    return cfg["lab"]["combinations"]["second"]


def _jobs(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def pick(labels_by_id: dict[str, list], bom_ids: list[str], s: dict) -> list[str]:
    """The sample: every use in ``years``, every Book of Mormon and control use, and
    ``other_years`` seeded uses from the rest (sorted ids, so the draw is reproducible)."""
    lo, hi = s["years"]
    inside = sorted(i for i, (y, _, _) in labels_by_id.items() if lo <= y <= hi)
    rest = sorted(i for i, (y, _, _) in labels_by_id.items() if not lo <= y <= hi)
    drawn = random.Random(s["seed"]).sample(rest, min(s["other_years"], len(rest)))
    return inside + sorted(bom_ids) + sorted(drawn)


def make_jobs(cfg: dict) -> dict:
    s = settings(cfg)
    judged = json.loads(JUDGED.read_text())
    sample = {j["id"]: j for j in _jobs(FIRST / "jobs_sample.jsonl")}
    bom = {j["id"]: j for j in _jobs(FIRST / "jobs_bom.jsonl")}
    ids = pick(judged["labels_by_id"], list(bom), s)
    jobs = [sample.get(i) or bom[i] for i in ids]
    cj.write_jobs(out(CARD / "jobs_second.jsonl"), jobs)
    cj.write_jobs(out(CARD / "jobs_check.jsonl"), _jobs(FIRST / "jobs_check.jsonl"))
    return {"second": len(jobs), "check": len(_jobs(FIRST / "jobs_check.jsonl"))}


def kappa(pairs: list[tuple[str, str]]) -> float | None:
    """Cohen's kappa for two raters' labels on the same items."""
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return round((po - pe) / (1 - pe), 4) if pe < 1 else None


def agreement(first: dict[str, str], second: dict[str, str]) -> dict:
    both = sorted(set(first) & set(second))
    pairs = [(first[i], second[i]) for i in both]
    mason = [(a == "freemasonry", b == "freemasonry") for a, b in pairs]
    pairs_m = [(str(a), str(b)) for a, b in mason]
    return {
        "items": len(both),
        "same_label": sum(a == b for a, b in pairs),
        "raw_agreement": round(sum(a == b for a, b in pairs) / len(both), 4) if both else None,
        "kappa_labels": kappa(pairs),
        "freemasonry_or_not_agreement": (
            round(sum(a == b for a, b in mason) / len(both), 4) if both else None
        ),
        "kappa_freemasonry_or_not": kappa(pairs_m),
        "disagreements": dict(
            sorted(Counter(f"{a} -> {b}" for a, b in pairs if a != b).items(), key=lambda x: -x[1])
        ),
    }


def share(ids: list[str], labels: dict[str, str], weight: dict[str, float]) -> dict:
    got = [i for i in ids if i in labels]
    w = sum(weight[i] for i in got)
    m = [i for i in got if labels[i] == "freemasonry"]
    return {
        "judged": len(got),
        "freemasonry": len(m),
        "share": round(len(m) / len(got), 4) if got else None,
        "weighted_share": round(sum(weight[i] for i in m) / w, 4) if w else None,
    }


def readable(reply: str | None, job: dict | None = None) -> str | None:
    """The label, or None (the wave's judge script sets unreadable replies aside)."""
    return cj.parse_reply(reply)


def labels_of(path: Path) -> tuple[dict[str, str], int]:
    raw, _ = cj.load_answers(path)
    got = {i: cj.parse_reply(r) for i, r in raw.items()}
    return {i: v for i, v in got.items() if v}, sum(v is None for v in got.values())


def score(cfg: dict) -> dict:
    s = settings(cfg)
    judged = json.loads(JUDGED.read_text())
    lab_y = judged["labels_by_id"]
    uses, done = judged["sample"]["uses_by_year"], judged["sample"]["judged_by_year"]
    weight = {i: uses[str(y)] / done[str(y)] for i, (y, _, _) in lab_y.items()}
    first = {i: v[2] for i, v in lab_y.items()}
    first_bom, _ = labels_of(FIRST / "answers_bom.jsonl")
    first.update(first_bom)
    second, unparsed = labels_of(CARD / "answers_second.jsonl")
    ids = [j["id"] for j in _jobs(CARD / "jobs_second.jsonl")]
    lo, hi = s["years"]
    late = [i for i in ids if i in lab_y and lo <= lab_y[i][0] <= hi]
    bom = [i for i in ids if i.startswith("bom|")]
    both_mason = {
        i: ("freemasonry" if first.get(i) == second.get(i) == "freemasonry" else "other")
        for i in late
        if i in second
    }
    # the first check's bars, on opus's answers to the same titled passages
    saved = cj.CARD
    try:
        cj.CARD = CARD
        chk = cj.check(cfg)
    finally:
        cj.CARD = saved
    return {
        "judging": "simulated judging by an AI model: first reading sonnet, second reading "
        f"{s['model']} (lab.judge); a model, not a person",
        "config_sha256": config.sha256_of_config(),
        "commit": subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip(),
        "sample": {
            "questions": len(ids),
            "in_years": len(late),
            "book_of_mormon_and_controls": sum(i not in lab_y for i in ids),
            "answered": sum(i in second for i in ids),
            "unparsed_set_aside": unparsed,
        },
        "known_answer_second_model": chk,
        "agreement_all": agreement({i: first[i] for i in ids if i in first}, second),
        "agreement_1827_1830": agreement({i: first[i] for i in late if i in first}, second),
        "share_1827_1830": {
            "first_sonnet": share(late, first, weight),
            "second_opus": share(late, second, weight),
            "both_say_freemasonry": share(late, both_mason, weight),
            "bar": "Vogel's 'almost exclusively' = at least 0.9; half or fewer = no",
        },
        "book_of_mormon": {
            "uses": len(bom),
            "first_sonnet": dict(Counter(first[i] for i in bom if i in first)),
            "second_opus": dict(Counter(second[i] for i in bom if i in second)),
        },
        "labels_by_id": {i: [first.get(i), second.get(i)] for i in ids},
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["jobs", "score"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "jobs":
        print(json.dumps(make_jobs(cfg), indent=1))
    else:
        res = score(cfg)
        out(RESULT).write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps({k: res[k] for k in ("sample", "share_1827_1830")}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
