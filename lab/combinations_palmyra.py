"""BOM-123, Palmyra: "secret combination(s)" in the Palmyra Freeman of 1829, read as before.

Vogel (1989) drew his examples from Palmyra's papers: the Freeman, the Wayne Sentinel and the
Reflector. None is in Chronicling America, so the first scan held no New York paper of 1827-1830
but one. The Sentinel and the Reflector are not offered to programs (NYS Historic Newspapers
answers with a Cloudflare check; fultonhistory.com's robots.txt allows only Google's crawler).
Nineteen 1829 issues of the anti-Masonic Palmyra Freeman are (``lab.sources``, group
``palmyra_papers``: the Batavia library's scans, as archived by the Wayback Machine).

Their own OCR layer interleaves columns, so each page image is read again with Tesseract
(``ocr``; local, resumes; the texts are derived files beside the scans). A page whose text
repeats an earlier page of the same issue (``dup_share`` of its word 8-grams) is set aside, so a
page scanned twice counts once. Then ``count`` finds every use with the first design's phrase rule
(``lab.combinations.phrase``), per issue and per million words, and writes the questions for
``lab.judge`` with the second design's wide window and prompt (``lab.combinations_judge``:
**simulated judging by an AI model**, no title or year in the prompt). ``score`` reads the labels.
Vogel's own six Palmyra and Batavia citations (``VOGEL_ITEMS``, keyed from his footnote 3) are
looked up: held or not, found or not, and the label. Settings are
``lab.combinations.palmyra``; the result holds dates, counts and labels, no text.

Usage::

    python -m lab.combinations_palmyra ocr     # Tesseract every page (about 15 minutes, resumes)
    python -m lab.combinations_palmyra count   # uses per issue -> private jobs file; counts printed
    python -m lab.combinations_palmyra score   # labels -> reruns/secret_combinations/palmyra.json
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from pathlib import Path

from lab import combinations as c1
from lab import combinations_judge as cj
from lab.paths import out
from lab.sources import OPEN
from metadata import config

CARD = Path("data/private/lab/owner/2026-12-04-secret-combinations-palmyra")
JOBS = CARD / "jobs.jsonl"
ANSWERS = CARD / "answers.jsonl"
RESULT = c1.OUT / "palmyra.json"

# Vogel 1989, p. 18 n. 3 and p. 25: (paper, date as he gives it, place). His text gives the
# Freeman's "secret combination to destroy liberty and religion" as 17 November 1828, his note
# as 17 November 1829; both are listed.
VOGEL_ITEMS = [
    ("Morgan Investigator", "1827-03-29", "Batavia, N.Y."),
    ("Palmyra Freeman", "1828-11-17", "Palmyra, N.Y."),
    ("Palmyra Freeman", "1829-11-17", "Palmyra, N.Y."),
    ("Palmyra Freeman", "1828-12-02", "Palmyra, N.Y."),
    ("Palmyra Freeman", "1829-11-10", "Palmyra, N.Y."),
    ("Wayne Sentinel", "1828-07-18", "Palmyra, N.Y."),
    ("Palmyra Reflector", "1829-09-30", "Palmyra, N.Y."),
    ("Palmyra Reflector", "1829-10-21", "Palmyra, N.Y."),
]


def settings(cfg: dict) -> dict:
    return cfg["lab"]["combinations"]["palmyra"]


def folder(cfg: dict) -> Path:
    return OPEN / settings(cfg)["group"]


def issue_date(name: str) -> str | None:
    """``PALMYRA_FREEMAN_10_Nov_1829.pdf`` -> ``1829-11-10``."""
    m = re.search(r"_(\d{1,2})_([A-Z][a-z]{2})_(\d{4})", name)
    return datetime.strptime(" ".join(m.groups()), "%d %b %Y").strftime("%Y-%m-%d") if m else None


def grams(text: str, n: int) -> set[tuple[str, ...]]:
    w = re.findall(r"[a-z]+", text.lower())
    return {tuple(w[i : i + n]) for i in range(len(w) - n + 1)}


def repeats(pages: list[str], n: int, share: float) -> list[int]:
    """Indexes of pages whose word ``n``-grams are at least ``share`` an earlier page's."""
    seen: list[set] = []
    dup = []
    for i, t in enumerate(pages):
        g = grams(t, n)
        if g and any(len(g & s) / len(g) >= share for s in seen):
            dup.append(i)
        else:
            seen.append(g)
    return dup


def _ocr_one(job: tuple[str, str, int]) -> str:
    pdf, dest, psm = job
    d = Path(dest)
    if (d / "done").exists():
        return dest
    out(d / "x")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdfimages", "-j", pdf, f"{tmp}/p"], check=True, capture_output=True)
        for img in sorted(Path(tmp).glob("p-*")):
            base = d / img.stem.replace("p-", "page-")
            if not base.with_suffix(".txt").exists():
                subprocess.run(["tesseract", str(img), str(base), "--psm", str(psm)],
                               check=True, capture_output=True)  # fmt: skip
    out(d / "done").write_text("")
    return dest


def ocr(cfg: dict) -> int:
    s = settings(cfg)
    jobs = [(str(p), str(folder(cfg) / "ocr" / p.stem), s["tesseract_psm"])
            for p in sorted(folder(cfg).glob("*.pdf"))]  # fmt: skip
    with ProcessPoolExecutor(s["workers"]) as ex:
        for d in ex.map(_ocr_one, jobs):
            print("read", d, flush=True)
    return len(jobs)


def issues(cfg: dict) -> list[dict]:
    """Each issue's kept pages, normalised, with the repeated pages set aside."""
    s = settings(cfg)
    got = []
    for p in sorted(folder(cfg).glob("*.pdf")):
        d = folder(cfg) / "ocr" / p.stem
        pages = [x.read_text("utf-8", "replace") for x in sorted(d.glob("page-*.txt"))]
        dup = repeats(pages, s["dup_ngram"], s["dup_share"])
        keep = [c1.normalise(t) for i, t in enumerate(pages) if i not in dup]
        got.append({"issue": p.stem, "date": issue_date(p.name), "pages": len(pages),
                    "repeated_pages": dup, "text": keep})  # fmt: skip
    return got


def count(cfg: dict) -> dict:
    d, v = c1.settings(cfg), cj.v2(cfg)
    rows, jobs = [], []
    for it in issues(cfg):
        uses, words, masonic = 0, 0, 0
        for k, low in enumerate(it["text"]):
            words += len(low.split())
            masonic += len(re.findall(r"\bmason", low))
            for j, u in enumerate(cj.wide_uses(low, d, v["window_words"])):
                uses += 1
                jobs.append({"id": f"palmyra|{it['issue']}|{k}|{j}",
                             "prompt": cj.prompt(u["left"], u["mid"], u["right"])})  # fmt: skip
        rows.append({k: it[k] for k in ("issue", "date", "pages", "repeated_pages")}
                    | {"words": words, "uses": uses, "mason_words": masonic})  # fmt: skip
    c1_jobs = out(JOBS)
    c1_jobs.write_text("".join(json.dumps(j) + "\n" for j in jobs))
    return {"issues": rows, "uses": len(jobs), "words": sum(r["words"] for r in rows),
            "jobs_file": str(JOBS)}  # fmt: skip


def vogel_lookup(rows: list[dict], labels: dict[str, list[str]]) -> list[dict]:
    """Each of Vogel's citations: is the issue held, how many uses, which labels."""
    by = {r["date"]: r for r in rows}
    res = []
    for paper, date, place in VOGEL_ITEMS:
        r = by.get(date) if paper == "Palmyra Freeman" else None
        res.append({"paper": paper, "date": date, "place": place, "held": r is not None,
                    "uses": r["uses"] if r else None,
                    "labels": labels.get(r["issue"], []) if r else None})  # fmt: skip
    return res


def score_of(cnt: dict, answers: dict[str, str | None]) -> dict:
    """Pure: labels per issue and per year from the count and the parsed answers."""
    ids = [i for i in answers]
    labels: dict[str, list[str]] = {}
    for i in ids:
        labels.setdefault(i.split("|")[1], []).append(answers[i] or "unparsed")
    rows = [r | {"labels": dict(Counter(labels.get(r["issue"], [])))} for r in cnt["issues"]]
    by_year: dict[str, dict] = {}
    for r in rows:
        y = by_year.setdefault(r["date"][:4], {"issues": 0, "words": 0, "uses": 0,
                                                "labels": Counter()})  # fmt: skip
        y["issues"] += 1
        y["words"] += r["words"]
        y["uses"] += r["uses"]
        y["labels"].update(labels.get(r["issue"], []))
    for y in by_year.values():
        y["per_million_words"] = round(1e6 * y["uses"] / y["words"], 3) if y["words"] else None
        n = sum(y["labels"].values())
        y["freemasonry_share"] = round(y["labels"]["freemasonry"] / n, 4) if n else None
        y["labels"] = dict(y["labels"])
    return {"issues": rows, "by_year": by_year, "vogel_1989": vogel_lookup(rows, labels)}


def score(cfg: dict) -> dict:
    cnt = count(cfg)
    want = {json.loads(x)["id"] for x in JOBS.read_text().splitlines() if x.strip()}
    raw, models = cj.load_answers(ANSWERS)
    open_ = sorted(want - set(raw))
    ans = {i: cj.parse_reply(raw[i]) for i in want if i in raw}
    res = {
        "judging": "simulated judging by an AI model (lab.judge, model "
        + (", ".join(models) or "-")
        + ")",
        "source": "Palmyra Freeman, 19 issues of 1829 (lab.sources group palmyra_papers)",
        "not_yet_answered": len(open_),
        **score_of(cnt, ans),
    }
    res["config_sha256"] = config.sha256_of_config()
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["ocr", "count", "score"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "ocr":
        print(ocr(cfg), "issues read")
    elif a.cmd == "count":
        res = count(cfg)
        print(json.dumps({k: v for k, v in res.items() if k != "issues"} | {"by_issue": [
            (r["date"], r["pages"], r["repeated_pages"], r["words"], r["uses"])
            for r in res["issues"]]}, indent=1))  # fmt: skip
    else:
        res = score(cfg)
        out(RESULT).write_text(json.dumps(res, indent=1) + "\n")
        print(json.dumps({k: v for k, v in res.items() if k != "issues"}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
