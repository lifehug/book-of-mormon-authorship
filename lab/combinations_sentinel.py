"""BOM-123, Palmyra (2026-12-05): "secret combination(s)" in the Wayne Sentinel, 1823-1830.

Vogel (1989) cites the Wayne Sentinel, E. B. Grandin's Palmyra weekly. Its full-issue OCR for
1823-1830 is already held (``data/newspapers/wayne_sentinel/``, the BOM-14 cleaned text; the raw
text is counted beside it as a check on the cleaning). The Palmyra Reflector (all 453 pages of 65
issues, saved by the owner) is counted the same way from the PDFs' own OCR layer
(pdftotext). Each use is found with the first design's
phrase rule and labelled with the second design's prompt and window (``lab.combinations_judge``;
**simulated judging by an AI model**, sonnet, with a blind second reading by opus). A counter check
comes first: on this OCR, "anti-mason" words must rise after Morgan as they did in print. The card
is ``data/private/lab/owner/2026-12-05-secret-combinations-sentinel/card.md``; settings
``lab.combinations.sentinel``. The result holds dates, counts and labels, no text.

Usage::

    python -m lab.combinations_sentinel count   # uses per issue -> private jobs file; prints counts
    python -m lab.combinations_sentinel score   # -> reruns/secret_combinations/sentinel.json
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

from lab import combinations as c1
from lab import combinations_judge as cj
from lab import combinations_second as second
from lab.paths import NOTES, out
from metadata import config

CARD = NOTES / "owner" / "2026-12-05-secret-combinations-sentinel"
JOBS = CARD / "jobs.jsonl"
RESULT = c1.OUT / "sentinel.json"
PAGE = re.compile(r"_(\d{8})_p(\d+)\.txt$")
ANTI = re.compile(r"anti.?ma[sf]on")


def settings(cfg: dict) -> dict:
    return cfg["lab"]["combinations"]["sentinel"]


def answers_path(model: str) -> Path:
    return CARD / f"answers_{model}.jsonl"


def sentinel_pages(folder: Path) -> list[dict]:
    """One row per page file: paper, date (YYYY-MM-DD), page, normalised text."""
    rows = []
    for f in sorted(folder.glob("*.txt")):
        m = PAGE.search(f.name)
        if not m:
            continue
        d = m.group(1)
        rows.append(
            {
                "paper": "sentinel",
                "date": f"{d[:4]}-{d[4:6]}-{d[6:]}",
                "page": int(m.group(2)),
                "text": c1.normalise(f.read_text("utf-8", "replace")),
            }
        )
    return rows


_DATE = re.compile(r"(18[23]\d)[-_]?(\d{2})[-_]?(\d{2})")


def reflector_pages(folder: Path) -> list[dict]:
    """Every saved Reflector page, from the PDFs' own OCR layer (reading order, not layout);
    [] when the folder is not on this machine."""
    if not folder.exists():
        return []
    rows = []
    for f in sorted(folder.glob("*.pdf")):
        m = _DATE.search(f.name)
        txt = subprocess.run(["pdftotext", str(f), "-"], capture_output=True, text=True).stdout
        rows.append(
            {
                "paper": "reflector",
                "date": f"{m.group(1)}-{m.group(2)}-{m.group(3)}" if m else f.stem,
                "page": int(pm.group(1)) if (pm := re.search(r"p(\d+)\.pdf$", f.name)) else 1,
                "text": c1.normalise(txt),
            }
        )
    return rows


def tally(pages: list[dict], d: dict, w: int) -> tuple[dict, list[dict]]:
    """Per paper and year: pages, words, uses, mason and anti-mason words; and the jobs."""
    years: dict = defaultdict(lambda: Counter())
    jobs = []
    for p in pages:
        y = years[(p["paper"], p["date"][:4])]
        low = p["text"]
        y["pages"] += 1
        y["words"] += len(low.split())
        y["mason_words"] += len(re.findall(r"\bma[sf]on", low))
        y["anti_mason_words"] += len(ANTI.findall(low))
        for j, u in enumerate(cj.wide_uses(low, d, w)):
            y["uses"] += 1
            jobs.append(
                {
                    "id": f"{p['paper']}|{p['date']}|{p['page']}|{j}",
                    "prompt": cj.prompt(u["left"], u["mid"], u["right"]),
                }
            )
    return {f"{k[0]}|{k[1]}": dict(v) for k, v in sorted(years.items())}, jobs


def rate(n: int, words: int) -> float | None:
    return round(1e6 * n / words, 3) if words else None


def counter_check(years: dict, s: dict, paper: str = "sentinel") -> dict:
    def span(a: int, b: int) -> tuple[int, int]:
        rows = [
            v
            for k, v in years.items()
            if k.startswith(paper + "|") and a <= int(k.split("|")[1]) <= b
        ]
        return sum(r.get("anti_mason_words", 0) for r in rows), sum(r["words"] for r in rows)

    (kb, wb), (ka, wa) = span(*s["before"]), span(*s["after"])
    rb, ra = rate(kb, wb), rate(ka, wa)
    ok = ka > 0 and (kb == 0 or ra / rb >= s["anti_ratio_min"])
    return {
        "before": {"years": s["before"], "anti_mason": kb, "words": wb, "per_million": rb},
        "after": {"years": s["after"], "anti_mason": ka, "words": wa, "per_million": ra},
        "bar_ratio": s["anti_ratio_min"],
        "passed": ok,
    }


def count(cfg: dict) -> dict:
    s, d, v = settings(cfg), c1.settings(cfg), cj.v2(cfg)
    pages = sentinel_pages(Path(s["folder"])) + reflector_pages(Path(s["reflector"]))
    years, jobs = tally(pages, d, v["window_words"])
    raw_years, raw_jobs = tally(sentinel_pages(Path(s["raw_folder"])), d, v["window_words"])
    out(JOBS).write_text("".join(json.dumps(j) + "\n" for j in jobs))
    return {
        "years": years,
        "raw_text_uses_by_year": {k: r.get("uses", 0) for k, r in raw_years.items()},
        "raw_text_uses": len(raw_jobs),
        "uses": len(jobs),
        "reflector_pages": sum(p["paper"] == "reflector" for p in pages),
        "reflector_dates": [p["date"] for p in pages if p["paper"] == "reflector"],
        "counter_check": counter_check(years, s),
    }


def labels_of(model: str) -> dict[str, str]:
    raw, _ = cj.load_answers(answers_path(model))
    got = {i: cj.parse_reply(r) for i, r in raw.items()}
    return {i: x for i, x in got.items() if x}


def freeman_second() -> dict:
    """The Freeman's uses (lab.combinations_palmyra, sonnet) read again blind by opus."""
    from lab import combinations_palmyra as pal

    a, b = (cj.load_answers(f)[0] for f in (pal.ANSWERS, pal.CARD / "answers_opus.jsonl"))
    pa = {i: cj.parse_reply(r) for i, r in a.items()}
    pb = {i: cj.parse_reply(r) for i, r in b.items()}
    return {
        "uses": len(pa),
        "labels_first": dict(Counter(pa.values())),
        "labels_second": dict(Counter(pb.values())),
        "same_label": sum(pa[i] == pb.get(i) for i in pa),
    }


def score(cfg: dict) -> dict:
    s = settings(cfg)
    cnt = count(cfg)
    ids = [json.loads(x)["id"] for x in JOBS.read_text().splitlines() if x.strip()]
    first, sec = (labels_of(m) for m in s["models"])
    by_year = {}
    for k, r in cnt["years"].items():
        paper, y = k.split("|")
        mine = [i for i in ids if i.startswith(f"{paper}|{y}")]
        both = [i for i in mine if first.get(i) == sec.get(i) == "freemasonry"]
        by_year[k] = {
            **{
                x: r.get(x, 0)
                for x in ("pages", "words", "uses", "mason_words", "anti_mason_words")
            },
            "uses_per_million_words": rate(r.get("uses", 0), r["words"]),
            "labels_first": dict(Counter(first[i] for i in mine if i in first)),
            "labels_second": dict(Counter(sec[i] for i in mine if i in sec)),
            "both_say_freemasonry": len(both),
        }
    late = [i for i in ids if i.startswith("sentinel|") and 1827 <= int(i[9:13]) <= 1830]
    vogel = [i for i in ids if i.startswith("sentinel|1828-07-18")]
    return {
        "judging": f"simulated judging by an AI model (lab.judge): {s['models'][0]}, blind "
        f"second reading {s['models'][1]}; models, not persons",
        "config_sha256": config.sha256_of_config(),
        "commit": subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip(),
        "source": "Wayne Sentinel 1823-1830, NYS Historic Newspapers OCR, BOM-14 cleaned "
        "(data/newspapers/wayne_sentinel/)"
        + (
            "; Palmyra Reflector, all 453 pages of 65 issues (1829-1831)"
            if cnt["reflector_pages"]
            else "; the Palmyra Reflector is not on this machine"
        ),
        "counter_check": cnt["counter_check"],
        "uses": cnt["uses"],
        "answered": {m: len(x) for m, x in zip(s["models"], (first, sec), strict=True)},
        "raw_text_uses": cnt["raw_text_uses"],
        "raw_text_uses_by_year": cnt["raw_text_uses_by_year"],
        "by_year": by_year,
        "sentinel_1827_1830": {
            "uses": len(late),
            "freemasonry_first": sum(first.get(i) == "freemasonry" for i in late),
            "freemasonry_second": sum(sec.get(i) == "freemasonry" for i in late),
        },
        "agreement": second.agreement({i: first[i] for i in ids if i in first}, sec),
        "vogel_1828_07_18": {
            "held": any(k == "sentinel|1828" for k in cnt["years"]),
            "uses": len(vogel),
            "labels_first": [first.get(i) for i in vogel],
            "labels_second": [sec.get(i) for i in vogel],
        },
        "freeman_1829_second_reading": freeman_second(),
        "vogel_reflector": {
            d_: {
                "pages_held": cnt["reflector_dates"].count(d_),
                "uses": sum(i.startswith(f"reflector|{d_}") for i in ids),
            }
            for d_ in ("1829-09-30", "1829-10-21")
        },
        "labels_by_id": {i: [first.get(i), sec.get(i)] for i in ids},
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["count", "score"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "count":
        c = count(cfg)
        print(
            json.dumps(
                {k: c[k] for k in ("uses", "raw_text_uses", "reflector_pages", "counter_check")},
                indent=1,
            )
        )
    else:
        res = score(cfg)
        out(RESULT).write_text(json.dumps(res, indent=1) + "\n")
        print(
            json.dumps(
                {
                    k: res[k]
                    for k in ("uses", "sentinel_1827_1830", "agreement", "vogel_1828_07_18")
                },
                indent=1,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
