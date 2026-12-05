"""BOM-126 What's left (2026-12-04): Donofrio's own lists, each phrase scored by how rare it is.

Thomas Donofrio's essay "Early American Influences on the Book of Mormon" (MormonThink) sets
phrases of Mercy Otis Warren's and David Ramsay's histories, Washington's letters and other
founding documents beside Book of Mormon phrases. Each pair is parsed from the saved page (Part II,
the Book of Mormon lists), and every phrase of two or more words is looked for in every library
work of 1780 to 1829 (kept copies, readable, sealed copies out: ``lab.joined.library_rows``). A
Book of Mormon phrase held by at most ``rare_max_works`` works is rare by the study's rule
(``borrowing.max_df``). Per work, how many of the list's Book of Mormon phrases it holds gives the
rank of Warren's and Ramsay's best copies. No model. The card is
``data/private/lab/owner/2026-12-04-claimed-sources-davis-donofrio/card.md``; settings
``lab.claimed_sources.donofrio``. The parsed items (Donofrio's wording) stay in the private
folder; the public result holds Book of Mormon phrases (public domain), references, counts, ids.

Usage::

    python -m lab.claimed_sources_donofrio items   # parse the lists -> private items.json
    python -m lab.claimed_sources_donofrio scan    # the library pass (resumable parts, hours)
    python -m lab.claimed_sources_donofrio score   # -> .../reruns/claimed_sources/donofrio.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from lab import door, joined
from lab.claimed_sources import OUT
from lab.paths import FAST, NOTES, out
from metadata import config

CARD = NOTES / "owner" / "2026-12-04-claimed-sources-davis-donofrio"
WORK = FAST / "claimed_sources" / "donofrio_scan"
RESULT = OUT / "donofrio.json"
BOOKS = (
    r"(?:[1-4]\s?)?(?:Nephi|Jacob|Enos|Jarom|Omni|Words of Mormon|Mosiah|Alma|Helaman|Mormon"
    r"|Ether|Moroni)"
)
BOM_REF = re.compile(rf"\(\s*({BOOKS}\s*\d+\s*[:.]\s*\d+[^)]*)\)\)?\s*$")
SRC_REF = re.compile(r"\(\s*(?:p\.?\s*\d+[^)]*|chap\.?\s*\d+[^)]*|\d+)\s*\)\s*$", re.I)
AUTHORS = {"warren": "^warren, mercy", "ramsay": "^ramsay, david"}


def settings(cfg: dict) -> dict:
    return cfg["lab"]["claimed_sources"]["donofrio"]


def norm(s: str) -> str:
    """Letters only, lower case, "&" as "and"; the longest piece between ellipses."""
    pieces = re.split(r"\.\.\.|…", s)
    best = max(pieces, key=lambda x: len(x.split()))
    best = best.replace("&", " and ")
    return " ".join(re.findall(r"[a-z]+", best.lower()))


def parse(text: str, start: str) -> list[dict]:
    """Items of Part II: a run of source lines, then a run of Book of Mormon lines (each ending
    with a reference). A table opens at a "<source>" line followed by a "Book of Mormon" line; a
    long narrative line (over 300 characters) closes it."""
    lines = [ln.strip() for ln in text[text.index(start) :].splitlines()]
    items: list[dict] = []
    table, src, bom = None, [], []

    def close():
        nonlocal src, bom
        if table and src and bom:
            items.append({"table": table, "source": src, "bom": bom})
        src, bom = [], []

    for k, ln in enumerate(lines):
        if not ln:
            continue
        nxt = next((x for x in lines[k + 1 :] if x), "")
        if nxt == "Book of Mormon" and len(ln) < 60:
            close()
            table = ln
            continue
        if ln == "Book of Mormon":
            continue
        if len(ln) > 300 and not BOM_REF.search(ln):
            close()
            table = None
            continue
        if table is None:
            continue
        m = BOM_REF.search(ln)
        if m:
            bom.append(
                {"phrase": ln[: m.start()].strip(" \"'“”"), "ref": " ".join(m.group(1).split())}
            )
        else:
            if bom:
                close()
            ms = SRC_REF.search(ln)
            src.append(
                {
                    "phrase": (ln[: ms.start()] if ms else ln).strip(" \"'“”"),
                    "page": ms.group(0).strip(" ()") if ms else None,
                }
            )
    close()
    for i, it in enumerate(items, 1):
        it["id"] = i
        for side in ("source", "bom"):
            for p in it[side]:
                p["norm"] = norm(p["phrase"])
    return items


def phrases(items: list[dict], min_words: int) -> list[str]:
    got = {p["norm"] for it in items for side in ("source", "bom") for p in it[side]}
    return sorted(g for g in got if len(g.split()) >= min_words)


_PH: list[str] = []
_BY_START: dict[tuple[str, str], list[tuple[int, list[str]]]] = {}


def _init(ph: list[str]) -> None:
    _PH[:] = ph
    _BY_START.clear()
    for i, p in enumerate(ph):
        w = p.split()
        _BY_START.setdefault((w[0], w[1]), []).append((i, w))


def holds(words: list[str]) -> list[int]:
    """Indexes of the phrases (two or more words) that occur in ``words``: one pass, keyed on
    each phrase's first two words."""
    got: set[int] = set()
    for k in range(len(words) - 1):
        for i, w in _BY_START.get((words[k], words[k + 1]), ()):
            if i not in got and words[k : k + len(w)] == w:
                got.add(i)
    return sorted(got)


def _scan(row: dict) -> tuple[str, list[int] | None]:
    try:
        words = joined.tokens(door.text_of(row))
    except OSError:
        return row["work_id"], None
    return row["work_id"], holds(words)


def rows_for(d: dict) -> list[dict]:
    return joined.library_rows({"year_min": d["year_min"], "year_max": d["year_max"]})


def scan(cfg: dict) -> dict:
    d = settings(cfg)
    items = json.loads((CARD / "items.json").read_text())["items"]
    ph = phrases(items, d["min_words"])
    rows = sorted(rows_for(d), key=lambda r: r["work_id"])
    digest = hashlib.sha256(json.dumps([ph, len(rows)]).encode()).hexdigest()[:12]
    folder = WORK / digest
    out(folder / "phrases.json").write_text(json.dumps(ph))
    parts = [rows[i : i + d["part_size"]] for i in range(0, len(rows), d["part_size"])]
    t0 = time.time()
    print(f"{len(ph)} phrases, {len(rows):,} works, {len(parts)} parts -> {folder}", flush=True)
    with ProcessPoolExecutor(d["workers"], initializer=_init, initargs=(ph,)) as pool:
        for k, part in enumerate(parts):
            f = folder / f"part_{k:04d}.jsonl"
            if f.exists():
                continue
            lines = []
            for wid, got in pool.map(_scan, part, chunksize=16):
                if got is None:
                    lines.append(json.dumps({"work_id": wid, "state": "unreadable"}))
                elif got:
                    lines.append(json.dumps({"work_id": wid, "held": got}))
            tmp = out(folder / f".part_{k:04d}.tmp")
            tmp.write_text("".join(x + "\n" for x in lines))
            tmp.rename(f)
            print(f"  part {k + 1}/{len(parts)} ({time.time() - t0:.0f} s)", flush=True)
    return {"folder": str(folder), "parts": len(parts), "works": len(rows)}


def load_scan(folder: Path) -> tuple[dict[str, list[int]], list[str]]:
    held, bad = {}, []
    for f in sorted(folder.glob("part_*.jsonl")):
        for ln in f.read_text().splitlines():
            r = json.loads(ln)
            if r.get("state") == "unreadable":
                bad.append(r["work_id"])
            else:
                held[r["work_id"]] = r["held"]
    return held, bad


def band(n: int, rare: int) -> str:
    if n == 0:
        return "in no work"
    if n <= rare:
        return f"rare (1 to {rare} works)"
    if n <= 100:
        return f"uncommon ({rare + 1} to 100 works)"
    if n <= 1000:
        return "common (101 to 1,000 works)"
    return "very common (over 1,000 works)"


def score(cfg: dict) -> dict:
    d = settings(cfg)
    items = json.loads((CARD / "items.json").read_text())["items"]
    ph = phrases(items, d["min_words"])
    rows = sorted(rows_for(d), key=lambda r: r["work_id"])
    digest = hashlib.sha256(json.dumps([ph, len(rows)]).encode()).hexdigest()[:12]
    folder = WORK / digest
    nparts = -(-len(rows) // d["part_size"])
    done = len(list(folder.glob("part_*.jsonl")))
    if done < nparts:
        raise SystemExit(f"scan not complete: {done} of {nparts} parts")
    held, bad = load_scan(folder)
    idx = {p: i for i, p in enumerate(ph)}
    works_with = Counter(i for v in held.values() for i in v)
    meta = {r["work_id"]: r for r in rows}

    def count(p: str) -> int | None:
        return works_with[idx[p]] if p in idx else None

    # known answer: each item's source wording in a held copy of the named author
    copies = {
        a: sorted(w for w, r in meta.items() if re.search(pat, (r.get("author") or "").lower()))
        for a, pat in AUTHORS.items()
    }
    ka = {}
    for a, ids in copies.items():
        its = [it for it in items if it["table"].lower().startswith(a)]
        srcp = [[p["norm"] for p in it["source"] if p["norm"] in idx] for it in its]
        found = [any(idx[p] in held.get(w, []) for p in ps for w in ids) for ps in srcp if ps]
        ka[a] = {
            "items": len(its),
            "with_scannable_source": len(found),
            "found_in_a_held_copy": sum(found),
            "copies_held": len(ids),
            "share": round(sum(found) / len(found), 4) if found else None,
            "passed": bool(found) and sum(found) / len(found) >= d["ka_found"],
        }
    # Book of Mormon phrases: how many works hold each
    bom_rows, seen = [], set()
    for it in items:
        for p in it["bom"]:
            n = count(p["norm"])
            bom_rows.append(
                {
                    "item": it["id"],
                    "table": it["table"],
                    "ref": p["ref"],
                    "phrase": p["norm"],
                    "words": len(p["norm"].split()),
                    "works": n,
                    "band": band(n, d["rare_max_works"])
                    if n is not None
                    else "not scanned (one word)",
                }
            )
            seen.add(p["norm"])
    scanned = [r for r in bom_rows if r["works"] is not None]
    # per work: how many of a table's Book of Mormon phrases it holds; the named copies' place
    ranks = {}
    for a, ids in copies.items():
        want = {
            idx[p["norm"]]
            for it in items
            if it["table"].lower().startswith(a)
            for p in it["bom"]
            if p["norm"] in idx
        }
        per = {w: len(want & set(v)) for w, v in held.items()}
        best = max(ids, key=lambda w: per.get(w, 0)) if ids else None
        mine = per.get(best, 0) if best else 0
        in_copy = {i for w in ids for i in held.get(w, []) if i in want}
        shared = Counter(band(works_with[i], d["rare_max_works"]) for i in in_copy)
        ranks[a] = {
            "list_phrases_in_a_held_copy": len(in_copy),
            "their_bands": dict(shared),
            "rare_ones_in_a_held_copy": sorted(
                ph[i] for i in in_copy if works_with[i] <= d["rare_max_works"]
            ),
            "list_phrases": len(want),
            "best_copy": best,
            "best_copy_holds": mine,
            "works_holding_as_many": sum(v >= mine for w, v in per.items() if w not in ids),
            "works_holding_more": sum(v > mine for w, v in per.items() if w not in ids),
            "works_ranked": len(rows),
            "top_other_works": [
                {
                    "work_id": w,
                    "holds": v,
                    "year": meta[w].get("year"),
                    "title": (meta[w].get("title") or "")[:90],
                }
                for w, v in sorted(per.items(), key=lambda x: -x[1])[:10]
                if w not in ids
            ],
        }
    return {
        "config_sha256": config.sha256_of_config(),
        "commit": subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip(),
        "source": "Donofrio, 'Early American Influences on the Book of Mormon', MormonThink, "
        "Part II (private copy; parsed by rule)",
        "items": len(items),
        "tables": dict(Counter(it["table"] for it in items)),
        "works_scanned": len(rows),
        "works_unreadable": len(bad),
        "known_answer": ka,
        "bom_phrases": {
            "listed": len(bom_rows),
            "scanned": len(scanned),
            "distinct": len(seen),
            "bands": dict(Counter(r["band"] for r in bom_rows)),
            "median_works": sorted(r["works"] for r in scanned)[len(scanned) // 2]
            if scanned
            else None,
            "rare_by_the_study_rule": [r for r in scanned if 0 < r["works"] <= d["rare_max_works"]],
            "in_no_work": [r for r in scanned if r["works"] == 0],
        },
        "named_copies": ranks,
        "rows": bom_rows,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["items", "scan", "score"])
    a = ap.parse_args(argv)
    cfg = config.load()
    d = settings(cfg)
    if a.cmd == "items":
        items = parse(Path(d["page"]).read_text(encoding="utf-8"), d["part2_start"])
        out(CARD / "items.json").write_text(json.dumps({"items": items}, indent=1))
        print(
            json.dumps(
                {
                    "items": len(items),
                    "tables": Counter(i["table"] for i in items),
                    "phrases": len(phrases(items, d["min_words"])),
                },
                indent=1,
            )
        )
    elif a.cmd == "scan":
        print(json.dumps(scan(cfg), indent=1))
    else:
        res = score(cfg)
        out(RESULT).write_text(json.dumps(res, indent=1) + "\n")
        print(
            json.dumps({k: res[k] for k in ("items", "known_answer", "named_copies")}, indent=1)[
                :4000
            ]
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
