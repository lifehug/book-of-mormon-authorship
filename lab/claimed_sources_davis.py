"""BOM-126 What's left (2026-12-04): Davis's fourteen elements, and the story-order comparison.

William Davis (2012) lists fourteen elements shared by Faithful's trial at Vanity Fair in
*The Pilgrim's Progress* and Abinadi's before King Noah (Mosiah 11-18), and says no other narrative
follows Bunyan's in all fourteen as closely. Here each element is checked in Abinadi's story, in
Faithful's, in Stephen's (Acts 6-9, Davis's account of Bunyan's base) and in 30 martyr narratives
drawn from a hand-keyed American edition of Foxe, by **simulated judging by an AI model** (sonnet;
opus as a blind second reading). The study's story-order comparison (``semantic.skeleton``: event
lists by its own prompt, aligned with its own threshold, order tested by shuffling) is run on the
same texts, Abinadi against each. The card is
``data/private/lab/owner/2026-12-04-claimed-sources-davis-donofrio/card.md``; settings
``lab.claimed_sources.davis``. Texts and jobs stay on local disk
(``data/corpus/lab/claimed_sources/``); the result holds ids, element numbers, counts, scores and p.

Usage::

    python -m lab.claimed_sources_davis jobs    # texts, element jobs and event-list jobs
    python -m lab.claimed_sources_davis score   # -> data/lab/reruns/claimed_sources/davis.json
"""

from __future__ import annotations

import argparse
import json
import random
import re
import subprocess
from collections import Counter
from pathlib import Path

from lab import door
from lab.claimed_sources import OUT
from lab.paths import FAST, out
from metadata import config
from semantic import skeleton

WORK = FAST / "claimed_sources"
RESULT = OUT / "davis.json"
CHECK = Path("data/semantic/skeleton/check.json")

ELEMENTS_PROMPT = """Below is a narrative, and a numbered list of fourteen story elements.

For each element, answer YES if the narrative tells it of its central figure (or figures), in any \
words, and NO if it does not. Do not count something merely threatened, foretold, compared or \
mentioned in passing. After YES, give a pointer of at most eight words to where it happens.

Reply with exactly fourteen lines and nothing else, in the form "<number>: YES - <pointer>" or \
"<number>: NO".

Elements:
{elements}

Narrative:
{text}"""


def settings(cfg: dict) -> dict:
    return cfg["lab"]["claimed_sources"]["davis"]


def clean(text: str) -> str:
    """Long s, the TCP gap and note marks taken out, whitespace joined."""
    text = text.replace("ſ", "s").replace("•", " ")
    text = re.sub(r"〈[^〉]*〉", " ", text)
    return " ".join(text.split())


def versified(path: Path, book: str, first: int, last: int) -> str:
    """Modern chapters ``first`` to ``last`` of ``book``, each verse as ``c:v text``."""
    lines = path.read_text(encoding="utf-8").splitlines()
    i = lines.index(f"{book} Chapter {first}")
    got: list[str] = []
    for ln in lines[i:]:
        m = re.match(r"^(\S.*) Chapter (\d+)$", ln)
        if m and (m.group(1) != book or int(m.group(2)) > last):
            break
        if not m and ln.strip():
            got.append(ln.strip())
    return " ".join(got)


def kjv(spans: list[list]) -> str:
    rows = [json.loads(x) for x in Path("data/kjv/kjv.jsonl").read_text().splitlines()]
    got = []
    for book, c1, v1, c2, v2 in spans:
        for r in rows:
            if r["book"] == book and (c1, v1) <= (r["chapter"], r["verse"]) <= (c2, v2):
                got.append(f"{r['chapter']}:{r['verse']} {r['text']}")
    return " ".join(got)


def between(text: str, start: str, end: str) -> str:
    a = text.find(start)
    b = text.find(end, a)
    if a < 0 or b < 0:
        raise ValueError(f"markers not found: {start!r} .. {end!r}")
    return text[a : b + len(end)]


def foxe_sections(text: str, f: dict) -> list[dict]:
    """Narrative sections: from a short heading line naming a martyrdom, trial, examination and
    the like, to the next heading of any kind; ``min_words`` to ``max_words`` words."""
    lines = text.splitlines()
    narr, anyh = re.compile(f["heading"]), re.compile(f["any_heading"])
    heads = [
        i
        for i, ln in enumerate(lines)
        if 0 < len(ln.strip()) <= f["max_heading_chars"] and anyh.search(ln.strip())
    ]
    got = []
    for k, i in enumerate(heads):
        if not narr.search(lines[i]):
            continue
        j = heads[k + 1] if k + 1 < len(heads) else len(lines)
        body = clean("\n".join(lines[i:j]))
        n = len(body.split())
        if f["min_words"] <= n <= f["max_words"]:
            got.append({"line": i + 1, "heading": clean(lines[i])[:120], "words": n, "text": body})
    return got


def texts(cfg: dict) -> dict[str, dict]:
    s = settings(cfg)
    vp = Path(s["versified"])
    got = {
        "abinadi": {"text": versified(vp, *s["abinadi"]), "kind": "target"},
        "decoy_alma_43": {"text": versified(vp, *s["decoy"]), "kind": "decoy"},
        "stephen_acts": {"text": kjv(s["stephen"]), "kind": "comparison"},
    }
    fa = s["faithful"]
    row = door.catalog({fa["work_id"]})[fa["work_id"]]
    got["faithful"] = {
        "text": clean(between(door.text_of(row), fa["start"], fa["end"])),
        "kind": "named",
        "work_id": fa["work_id"],
    }
    fx = s["foxe"]
    frow = door.catalog({fx["work_id"]})[fx["work_id"]]
    secs = foxe_sections(door.text_of(frow), fx)
    drawn = random.Random(fx["seed"]).sample(secs, min(fx["sample"], len(secs)))
    for sec in sorted(drawn, key=lambda x: x["line"]):
        got[f"foxe_line_{sec['line']}"] = {
            "text": sec["text"],
            "kind": "foxe",
            "heading": sec["heading"],
            "line": sec["line"],
        }
    got["_foxe_sections"] = {"count": len(secs), "kind": "meta"}
    return got


def element_jobs(tx: dict[str, dict], s: dict) -> list[dict]:
    el = "\n".join(f"{i} {e}" for i, e in enumerate(s["elements"], 1))
    return [
        {"id": f"elements|{k}", "prompt": ELEMENTS_PROMPT.format(elements=el, text=v["text"])}
        for k, v in tx.items()
        if v["kind"] != "meta"
    ]


def event_jobs(tx: dict[str, dict], cfg: dict) -> list[dict]:
    sk = cfg["skeleton"]
    jobs = []
    for k, v in tx.items():
        if v["kind"] == "meta":
            continue
        blocks = skeleton.cut(v["text"].split(), sk["block_words"])
        for i, b in enumerate(blocks):
            jobs.append(
                {
                    "id": f"events|{k}|{i}|{len(blocks)}",
                    "prompt": skeleton.PROMPT.format(n=sk["max_events"], text=b),
                }
            )
    return jobs


def parse_elements(reply: str | None, job: dict | None = None) -> list[bool] | None:
    """Fourteen YES/NO answers, or None (set aside and asked again)."""
    if not reply:
        return None
    got = {}
    for ln in reply.splitlines():
        m = re.match(r"^\s*\**\s*(\d+)\s*\**\s*[:.)\-]\s*\**\s*(YES|NO)\b", ln, re.I)
        if m and 1 <= int(m.group(1)) <= 14:
            got[int(m.group(1))] = m.group(2).upper() == "YES"
    return [got[i] for i in range(1, 15)] if len(got) == 14 else None


def parse_events(reply: str | None, job: dict | None = None) -> list[str] | None:
    return skeleton.parse_events(reply, 12) if reply else None


def readable(reply: str | None, job: dict | None = None) -> object | None:
    """The wave's judge script: None marks a reply to set aside and ask again."""
    if job and job["id"].startswith("events|"):
        return parse_events(reply, job)
    return parse_elements(reply, job)


def _load(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def make_jobs(cfg: dict) -> dict:
    s = settings(cfg)
    tx = texts(cfg)
    out(WORK / "davis_texts.json").write_text(json.dumps(tx, ensure_ascii=False))
    ej, vj = element_jobs(tx, s), event_jobs(tx, cfg)
    for name, jobs in (("elements", ej), ("events", vj)):
        out(WORK / f"jobs_davis_{name}.jsonl").write_text(
            "".join(json.dumps(j, ensure_ascii=False) + "\n" for j in jobs)
        )
    return {
        "texts": {k: len(v["text"].split()) for k, v in tx.items() if v["kind"] != "meta"},
        "foxe_sections_found": tx["_foxe_sections"]["count"],
        "element_jobs": len(ej),
        "event_jobs": len(vj),
    }


# ---- scoring -------------------------------------------------------------------------------


def kappa(pairs: list[tuple[bool, bool]]) -> float | None:
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    pa, pb = sum(a for a, _ in pairs) / n, sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return round((po - pe) / (1 - pe), 4) if pe < 1 else None


def element_table(model: str) -> dict[str, list[bool]]:
    got = {}
    for a in _load(WORK / f"answers_davis_elements_{model}.jsonl"):
        v = parse_elements(a["reply"])
        if v is not None:
            got[a["id"].split("|", 1)[1]] = v
    return got


def element_summary(tab: dict[str, list[bool]], tx: dict, s: dict) -> dict:
    ab = tab.get("abinadi")
    fa = tab.get("faithful")
    rows = {}
    for k, v in tab.items():
        rows[k] = {
            "present": [i + 1 for i, x in enumerate(v) if x],
            "count": sum(v),
            "shared_with_abinadi": sum(a and b for a, b in zip(v, ab, strict=True)) if ab else None,
            "shared_with_faithful": sum(a and b for a, b in zip(v, fa, strict=True))
            if fa
            else None,
        }
    comp = [k for k in rows if tx[k]["kind"] in ("named", "comparison", "foxe")]
    res: dict = {"rows": rows}
    if ab and fa and "decoy_alma_43" in rows:
        res["known_answer"] = {
            "faithful": rows["faithful"]["count"],
            "abinadi": rows["abinadi"]["count"],
            "decoy": rows["decoy_alma_43"]["count"],
            "passed": rows["faithful"]["count"] >= s["ka_min_yes"]
            and rows["abinadi"]["count"] >= s["ka_min_yes"]
            and rows["decoy_alma_43"]["count"] <= s["ka_decoy_max"],
        }
        mine = rows["faithful"]["shared_with_abinadi"]
        res["faithful_place"] = {
            "shared_with_abinadi": mine,
            "place": 1 + sum(rows[k]["shared_with_abinadi"] > mine for k in comp),
            "tied_with": sum(
                rows[k]["shared_with_abinadi"] == mine for k in comp if k != "faithful"
            ),
            "of": len(comp),
        }
        ab_fa = rows["abinadi"]["shared_with_faithful"]
        foxe = [k for k in comp if tx[k]["kind"] == "foxe"]
        res["davis_sentence"] = {
            "abinadi_shares_with_faithful": ab_fa,
            "foxe_sharing_as_many_with_faithful": sum(
                rows[k]["shared_with_faithful"] >= ab_fa for k in foxe
            ),
            "stephen_shares_with_faithful": rows.get("stephen_acts", {}).get(
                "shared_with_faithful"
            ),
            "foxe_judged": len(foxe),
            "foxe_shared_with_faithful": dict(
                sorted(Counter(rows[k]["shared_with_faithful"] for k in foxe).items())
            ),
            "foxe_shared_with_abinadi": dict(
                sorted(Counter(rows[k]["shared_with_abinadi"] for k in foxe).items())
            ),
        }
        res["element_by_element"] = {
            str(i + 1): {
                "abinadi": tab["abinadi"][i],
                "faithful": tab["faithful"][i],
                "stephen": tab.get("stephen_acts", [None] * 14)[i],
                "foxe_with_it": sum(tab[k][i] for k in foxe),
            }
            for i in range(14)
        }
    return res


def events_of(tx: dict) -> tuple[dict[str, list[str]], list[str]]:
    jobs = _load(WORK / "jobs_davis_events.jsonl")
    ans = {a["id"]: a["reply"] for a in _load(WORK / "answers_davis_events_sonnet.jsonl")}
    per: dict[str, dict[int, list[str]]] = {}
    want: Counter = Counter()
    for j in jobs:
        _, name, i, n = j["id"].split("|")
        want[name] = int(n)
        ev = parse_events(ans.get(j["id"]))
        if ev is not None:
            per.setdefault(name, {})[int(i)] = ev
    done = {k: [e for i in sorted(v) for e in v[i]] for k, v in per.items() if len(v) == want[k]}
    return done, sorted(k for k in want if k not in done)


def story_order(tx: dict, cfg: dict) -> dict:
    ev, missing = events_of(tx)
    if "abinadi" not in ev:
        return {"not_attempted": "Abinadi's event lists not complete", "open": missing}
    thr = json.loads(CHECK.read_text())["event_match"]
    vec = {k: skeleton.embed(v, cfg) for k, v in ev.items()}
    comp = [k for k in ev if tx[k]["kind"] in ("named", "comparison", "foxe")]
    rows = {}
    for k in comp:
        seed = config.derive_seed(f"{cfg['skeleton']['shuffle_seed']}:bom126:abinadi:{k}", cfg)
        r = skeleton.compare((vec["abinadi"], vec[k], thr, seed, cfg))
        rows[k] = {
            "score": r["score"],
            "matched": r["matched"],
            "order_p": r["order_p"],
            "events": len(ev[k]),
        }
    ranked = sorted(rows, key=lambda k: -rows[k]["score"])
    for i, k in enumerate(ranked, 1):
        rows[k]["rank"] = i
    res = {
        "event_match": thr,
        "abinadi_events": len(ev["abinadi"]),
        "open": missing,
        "rows": rows,
        "compared": len(rows),
    }
    if "faithful" in rows:
        f = rows["faithful"]
        res["faithful"] = {
            **f,
            "tied_with": sum(rows[k]["score"] == f["score"] for k in rows if k != "faithful"),
            "stands_out": f["rank"] == 1 and (f["order_p"] or 1) <= cfg["skeleton"]["max_order_p"],
        }
        res["top"] = [{"id": k, **rows[k]} for k in ranked[:5]]
    return res


def score(cfg: dict) -> dict:
    s = settings(cfg)
    tx = json.loads((WORK / "davis_texts.json").read_text())
    tabs = {m: element_table(m) for m in (s["model"], s["second_model"])}
    a, b = tabs[s["model"]], tabs[s["second_model"]]
    both = {k: [x and y for x, y in zip(a[k], b[k], strict=True)] for k in a if k in b}
    cells = [(x, y) for k in a if k in b for x, y in zip(a[k], b[k], strict=True)]
    return {
        "judging": f"simulated judging by an AI model (lab.judge): elements {s['model']}, blind "
        f"second reading {s['second_model']}; event lists {s['model']} with the study's prompt",
        "config_sha256": config.sha256_of_config(),
        "commit": subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip(),
        "texts": {
            k: {key: v[key] for key in ("kind", "heading", "line", "work_id") if key in v}
            | {"words": len(v["text"].split())}
            for k, v in tx.items()
            if v["kind"] != "meta"
        },
        "foxe_sections_found": tx["_foxe_sections"]["count"],
        "elements_first": element_summary(a, tx, s),
        "elements_second": element_summary(b, tx, s),
        "elements_both": element_summary(both, tx, s),
        "agreement": {
            "texts": len(both),
            "cells": len(cells),
            "raw": round(sum(x == y for x, y in cells) / len(cells), 4) if cells else None,
            "kappa": kappa(cells),
        },
        "story_order": story_order(tx, cfg),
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
        out(RESULT).write_text(json.dumps(res, indent=1, default=float) + "\n")
        show = {k: res[k] for k in ("agreement",)}
        show["first"] = {k: v for k, v in res["elements_first"].items() if k != "rows"}
        show["story"] = {k: v for k, v in res["story_order"].items() if k != "rows"}
        print(json.dumps(show, indent=1, default=float)[:4000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
