"""BOM-135 What's left (2026-12-04): Chapin's heads and the group against 2 Nephi 28, by verse.

The reader who proposed that 2 Nephi 28 follows Stephen Chapin's 1809 farewell sermon did not set
out his own verse-by-verse matching, so it is made here by two models independently (**simulated
judging by an AI model**; sonnet decides, opus is a blind second reading). Step 1: each of
Chapin's ten numbered heads (three proofs, seven lessons), cut from the kept sermon text, is set
against the 32 numbered verses of the chapter. Step 2: every text of the comparison group (the
stored anchored outlines of ``lab.sermon_outline``, Chapin's own outline included) is set against
the same verses point by point. A text scores by the points matched to a verse and by the longest
run of matched points whose verses rise (order p by shuffling). The card is
``data/private/lab/owner/2026-12-04-sermon-outline-verses/card.md``; settings
``lab.sermon_outline.verses``. Jobs and answers quote licensed volumes and stay on local disk; the
result holds verse numbers, counts, ranks, p-values and kappa.

Usage::

    python -m lab.sermon_verses jobs     # -> data/corpus/lab/sermon_outline/jobs_verses_*.jsonl
    python -m lab.sermon_verses score    # -> data/lab/reruns/sermon_outline/verses.json
"""

from __future__ import annotations

import argparse
import bisect
import json
import random
import re
import subprocess
from collections import Counter
from pathlib import Path

from lab import sermon_outline as so
from lab.paths import out
from metadata import config

RESULT = so.OUT / "verses.json"
GROUP_SKIP = {"target", "chapter_1830", "decoy"}

HEAD_PROMPT = """Below are the numbered verses of a chapter, and then a section of another text.

Which verses of the chapter make the same point as the section? A verse counts only if it makes \
the section's point, not if it merely shares a topic or a word with it.

Reply with one line and nothing else: VERSES: followed by the verse numbers separated by commas, \
or VERSES: NONE.

Chapter:
{verses}

Section:
{section}"""

POINTS_PROMPT = """Below are the numbered verses of a chapter, and then a numbered list of points \
made by another text, in that text's order.

For each point, which verses of the chapter make the same point? A verse counts only if it makes \
the point, not if it merely shares a topic or a word with it.

Reply with one line per point and nothing else, in the form "<point number>: <verse numbers \
separated by commas>" or "<point number>: NONE".

Chapter:
{verses}

Points:
{points}"""


def settings(cfg: dict) -> dict:
    return cfg["lab"]["sermon_outline"]["verses"]


def chapter_verses(path: Path, book: str, chapter: int) -> list[str]:
    """The chapter's verses in order from the Gutenberg text (``c:v text`` lines, wrapped)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    start = lines.index(f"{book} Chapter {chapter}")
    verses: list[str] = []
    for ln in lines[start + 1 :]:
        if re.match(r"^\S.* Chapter \d+$", ln):
            break
        m = re.match(rf"^{chapter}:(\d+)\s+(.*)$", ln)
        if m:
            if int(m.group(1)) != len(verses) + 1:
                raise ValueError(f"verse {m.group(1)} out of order")
            verses.append(m.group(2))
        elif ln.strip() and verses:
            verses[-1] += " " + ln.strip()
    return verses


def numbered(verses: list[str]) -> str:
    return "\n".join(f"{i} {v}" for i, v in enumerate(verses, 1))


def heads(text: str, patterns: list[list[str]], proofs_end: str) -> list[tuple[str, str]]:
    """Chapin's heads in order: each runs from its pattern to the next head's (proof 3 to
    ``proofs_end``, the last to the end of the text)."""
    at, pos = [], 0
    for name, pat in patterns:
        m = re.compile(pat).search(text, pos)
        if not m:
            raise ValueError(f"head {name!r} not found after character {pos}")
        at.append((name, m.start()))
        pos = m.end()
    stop = text.find(proofs_end)
    got = []
    for k, (name, s) in enumerate(at):
        e = at[k + 1][1] if k + 1 < len(at) else len(text)
        if name.startswith("proof") and k + 1 < len(at) and not at[k + 1][0].startswith("proof"):
            e = stop if s < stop < e else e
        got.append((name, " ".join(text[s:e].split())))
    return got


_NUM = re.compile(r"\d+(?:\s*[-–]\s*\d+)?")


def verse_list(s: str, n: int) -> list[int] | None:
    """Verse numbers from "3, 5-7" (in range 1..n); [] for NONE; None when unreadable."""
    s = re.sub(r"(?i)^\s*(verses?|vv?\.)\s*", "", s.strip().rstrip("."))
    s = re.sub(r"(?i)\s+and\s+", ", ", s)
    if re.fullmatch(r"(?i)none", s):
        return []
    if not s or re.search(r"[A-Za-z]", s):
        return None
    got = set()
    for tok in _NUM.findall(s):
        parts = re.split(r"\s*[-\u2013]\s*", tok)
        lo, hi = int(parts[0]), int(parts[-1])
        if not 1 <= lo <= hi <= n:
            return None
        got.update(range(lo, hi + 1))
    return sorted(got)


def parse_head(reply: str | None, job: dict | None = None) -> list[int] | None:
    if not reply:
        return None
    n = (job or {}).get("verses", 99)
    m = re.search(r"VERSES:\s*(.*)", reply, re.I)
    return verse_list(m.group(1), n) if m else None


def parse_points(reply: str | None, job: dict | None = None) -> list[list[int]] | None:
    """Per point, its verses; None unless every point has a readable line."""
    if not reply or not job:
        return None
    k, n = job["points"], job["verses"]
    got: dict[int, list[int]] = {}
    for ln in reply.splitlines():
        m = re.match(r"^\s*\**\s*(\d+)\s*\**\s*[:.)\-]\s*(.*)$", ln)
        if m and 1 <= int(m.group(1)) <= k:
            v = verse_list(m.group(2).strip("* "), n)
            if v is None:
                return None
            got[int(m.group(1))] = v
    return [got[i] for i in range(1, k + 1)] if len(got) == k else None


def readable(reply: str | None, job: dict | None = None) -> object | None:
    """The wave's judge script: None marks a reply to set aside and ask again."""
    if job and job.get("kind") == "head":
        return parse_head(reply, job)
    return parse_points(reply, job)


# ---- measures ---------------------------------------------------------------------------


def lis(xs: list[int]) -> int:
    """Longest non-decreasing subsequence."""
    tails: list[int] = []
    for x in xs:
        i = bisect.bisect_right(tails, x)
        tails[i : i + 1] = [x]
    return len(tails)


def order_p(firsts: list[int], shuffles: int, seed: str) -> float:
    if len(firsts) < 2:
        return 1.0
    obs, rng, hits = lis(firsts), random.Random(seed), 0
    xs = list(firsts)
    for _ in range(shuffles):
        rng.shuffle(xs)
        hits += lis(xs) >= obs
    return round((hits + 1) / (shuffles + 1), 4)


def measure(per_point: list[list[int]], shuffles: int, seed: str) -> dict:
    firsts = [v[0] for v in per_point if v]
    return {
        "points": len(per_point),
        "matched": len(firsts),
        "in_order": lis(firsts),
        "order_p": order_p(firsts, shuffles, seed),
        "verses": per_point,
    }


def kappa(pairs: list[tuple[bool, bool]]) -> float | None:
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    pa, pb = sum(a for a, _ in pairs) / n, sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return round((po - pe) / (1 - pe), 4) if pe < 1 else None


def agreement(a: dict[str, list[list[int]]], b: dict[str, list[list[int]]], n: int) -> dict:
    cells, points = [], []
    for name in sorted(set(a) & set(b)):
        for va, vb in zip(a[name], b[name], strict=True):
            cells += [(v in va, v in vb) for v in range(1, n + 1)]
            points.append((bool(va), bool(vb)))
    return {
        "texts": len(set(a) & set(b)),
        "points": len(points),
        "kappa_point_verse_cells": kappa(cells),
        "kappa_point_matched_or_not": kappa(points),
        "point_matched_agreement": (
            round(sum(x == y for x, y in points) / len(points), 4) if points else None
        ),
    }


def place(rows: dict[str, dict], name: str) -> dict:
    key = {k: (r["in_order"], r["matched"]) for k, r in rows.items()}
    mine = key[name]
    better = sum(v > mine for v in key.values())
    tied = sum(v == mine for k, v in key.items() if k != name)
    return {"place": better + 1, "tied_with": tied, "of": len(rows)}


def verdict(pl: dict, p: float, s: dict, no_share: float, max_p: float) -> str:
    if pl["place"] == 1 and pl["tied_with"] == 0 and p <= max_p:
        return "stands out"
    if pl["place"] > no_share * pl["of"]:
        return "no"
    return "cannot tell"


# ---- jobs and score -----------------------------------------------------------------------


def job_path(kind: str) -> Path:
    return so.WORK / f"jobs_verses_{kind}.jsonl"


def answer_path(kind: str, model: str) -> Path:
    return so.WORK / f"answers_verses_{kind}_{model}.jsonl"


def inputs(cfg: dict) -> tuple[list[str], dict[str, list[str]], list[tuple[str, str]]]:
    s, c = settings(cfg), so.settings(cfg)
    verses = chapter_verses(Path(s["versified"]), *s["chapter"])
    texts = so.stored_texts()
    chapin = texts["chapin"]["text"] if isinstance(texts["chapin"], dict) else texts["chapin"]
    hd = heads(chapin, s["heads"], s["proofs_end"])
    ol = so.outlines_of(
        so.load(so.job_file("anchored")), so.load(so.answer_file("anchored")), c["max_points"]
    )
    if ol["open"]:
        raise SystemExit(f"anchored outlines still open: {ol['open']}")
    return verses, ol["points"], hd


def make_jobs(cfg: dict) -> dict:
    verses, points, hd = inputs(cfg)
    vt, n = numbered(verses), len(verses)
    head_jobs = [
        {
            "id": f"head|{name}",
            "kind": "head",
            "verses": n,
            "prompt": HEAD_PROMPT.format(verses=vt, section=sec),
        }
        for name, sec in hd
    ]
    point_jobs = [
        {
            "id": f"points|{name}",
            "kind": "points",
            "points": len(pts),
            "verses": n,
            "prompt": POINTS_PROMPT.format(
                verses=vt, points="\n".join(f"{i} {p}" for i, p in enumerate(pts, 1))
            ),
        }
        for name, pts in points.items()
        if pts
    ]
    so.write_jobs(job_path("heads"), head_jobs)
    so.write_jobs(job_path("points"), point_jobs)
    return {
        "verses": n,
        "heads": [h for h, _ in hd],
        "head_words": [len(x.split()) for _, x in hd],
        "texts": len(point_jobs),
        "points": sum(j["points"] for j in point_jobs),
    }


def answers(kind: str, model: str) -> dict[str, object]:
    jobs = {j["id"]: j for j in so.load(job_path(kind))}
    got = {}
    for a in so.load(answer_path(kind, model)):
        v = readable(a["reply"], jobs.get(a["id"]))
        if v is not None:
            got[a["id"].split("|", 1)[1]] = v
    return got


def score(cfg: dict) -> dict:
    s, c = settings(cfg), so.settings(cfg)
    n = len(chapter_verses(Path(s["versified"]), *s["chapter"]))
    models = s["models"]
    res: dict = {
        "judging": f"simulated judging by an AI model (lab.judge): {models[0]} decides, "
        f"{models[1]} is a blind second reading; models, not persons",
        "config_sha256": config.sha256_of_config(),
        "commit": subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip(),
        "chapter": s["chapter"],
        "verses": n,
    }
    pts = {m: answers("points", m) for m in models}
    hds = {m: answers("heads", m) for m in models}
    both_pts = {
        k: [sorted(set(a) & set(b)) for a, b in zip(pts[models[0]][k], v, strict=True)]
        for k, v in pts[models[1]].items()
        if k in pts[models[0]]
    }
    njobs = len(so.load(job_path("points")))
    for label, table in (
        (models[0], pts[models[0]]),
        (models[1], pts[models[1]]),
        ("both", both_pts),
    ):
        rows = {k: measure(v, s["shuffles"], f"{s['seed']}:{k}") for k, v in table.items()}
        group = {k: r for k, r in rows.items() if k not in GROUP_SKIP}
        out_ = {"texts_answered": len(table), "texts": njobs}
        ka_t, ka_d = rows.get("target"), rows.get("decoy")
        if ka_t and ka_d:
            out_["known_answer"] = {
                "chapter_outline": {
                    k: ka_t[k] for k in ("points", "matched", "in_order", "order_p")
                },
                "decoy_outline": {k: ka_d[k] for k in ("points", "matched", "in_order")},
                "passed": ka_t["in_order"] >= s["ka_min_in_order"]
                and ka_t["order_p"] <= s["ka_bar_p"]
                and ka_d["matched"] <= s["ka_decoy_max"],
            }
        if "chapin" in group and len(group) == njobs - len(GROUP_SKIP):
            # as the base result: Chapin among the 60 baseline pieces and himself (61);
            # Scripture Inquiry placed the same way against the baseline
            base = {k: r for k, r in group.items() if k != "scripture_inquiry"}
            pl = place(base, "chapin")
            ch = group["chapin"]
            out_["chapin_outline"] = {
                **{k: ch[k] for k in ("points", "matched", "in_order", "order_p")},
                **pl,
            }
            checked = out_.get("known_answer", {}).get("passed")
            out_["chapin_outline"]["verdict"] = (
                verdict(pl, ch["order_p"], s, c["no_share"], c["max_order_p"])
                if checked
                else "not scored: this reading's known-answer check missed (reported only)"
            )
            si = group.get("scripture_inquiry")
            if si:
                out_["scripture_inquiry"] = {
                    **{k: si[k] for k in ("points", "matched", "in_order", "order_p")},
                    **place({k: r for k, r in group.items() if k != "chapin"}, "scripture_inquiry"),
                }
            best = sorted(group.items(), key=lambda kv: (-kv[1]["in_order"], -kv[1]["matched"]))
            out_["top"] = [
                {"id": k, **{x: r[x] for x in ("points", "matched", "in_order", "order_p")}}
                for k, r in best[:5]
            ]
            out_["in_order_counts"] = dict(
                sorted(Counter(r["in_order"] for r in group.values()).items())
            )
        out_["rows"] = {
            k: {x: r[x] for x in ("points", "matched", "in_order", "order_p", "verses")}
            for k, r in rows.items()
        }
        res[f"points_{label}"] = out_
    res["chapin_heads"] = {}
    for m in models:
        h = hds[m]
        order = [x[0] for x in cfg["lab"]["sermon_outline"]["verses"]["heads"]]
        per = [h[k] for k in order if k in h]
        res["chapin_heads"][m] = {
            "answered": len(h),
            "by_head": {k: h.get(k) for k in order},
            **(
                {
                    k: v
                    for k, v in measure(per, s["shuffles"], f"{s['seed']}:heads:{m}").items()
                    if k != "verses"
                }
                if len(per) == len(order)
                else {}
            ),
        }
    a, b = hds[models[0]], hds[models[1]]
    res["chapin_heads"]["agreement"] = agreement(
        {"heads": [a[k] for k in a if k in b]}, {"heads": [b[k] for k in a if k in b]}, n
    )
    res["agreement_points"] = agreement(pts[models[0]], pts[models[1]], n)
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["jobs", "score"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "jobs":
        print(json.dumps(make_jobs(cfg), indent=1))
        for kind in ("heads", "points"):
            for m in settings(cfg)["models"]:
                print(so.ask(job_path(kind), answer_path(kind, m), m))
    else:
        res = score(cfg)
        out(RESULT).write_text(json.dumps(res, indent=1) + "\n")
        print(
            json.dumps(
                {k: v for k, v in res.items() if k.startswith(("chapin", "agree"))}, indent=1
            )[:3000]
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
