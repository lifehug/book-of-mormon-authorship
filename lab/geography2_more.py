"""BOM-116 "What's left": two scholars' readings of the book's map beside the model's, and
invented worlds drawn on maps by their authors.

Part 1. Sorenson's *Mormon's Map* (2000) and Clark's "A Key for Evaluating Nephite Geographies"
(1989), both held privately, are cut into passages and keyed by a model (**simulated judging by
an AI model**: sonnet first, a blind second reading of every passage by opus) into the second
design's typed relations (``lab.geography2.VOCAB``): what each author says the Book of Mormon
text states about where its places lie. The first reading of Clark's article must recover
Clark's ten points as keyed by hand (``clark_key.json``). The model's own reading of the book
(the table behind ``result.json``) is then scored against each scholar's table, and the two
scholars against each other as the yardstick.

Part 2. Candidate worlds whose authors drew them on maps (Hardy's Wessex, Trollope's
Barsetshire, Baum's later Oz, Cabell's Poictesme, Brontë's Glass Town, Dunsany, three of
Morris), screened by the added panel's direction-phrase rule; those that pass are read with the
second design's windows and prompts (sonnet; blind second reading of a seeded fifth by opus) and
Part B is run over all three invented panels.

Card: ``data/private/lab/owner/2026-12-04-geography-whats-left/card.md``; settings
``lab.geography2.whats_left``. Results hold names, references and numbers, never passages; the
judge jobs quote passages and stay in the card's private folder.

Usage::

    python -m lab.geography2_more scholars-jobs   # cut both texts, write judge jobs (seconds)
    python -m lab.geography2_more scholars-run    # keyed tables, kappa, known answer, scores (seconds)
    python -m lab.geography2_more maps-screen     # screen the maps-panel candidates (1 min)
    python -m lab.geography2_more maps-jobs       # windows and judge jobs of those that pass (2 min)
    python -m lab.geography2_more maps-run        # Part B over all three invented panels (minutes)
    python -m lab.geography2_more set-aside ANSWERS.jsonl  # move unreadable replies aside (seconds)
"""  # noqa: E501

from __future__ import annotations

import argparse
import copy
import html
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

from lab import geography2 as g2
from lab.paths import NOTES, out
from metadata import config

OUT = g2.OUT
CARD = NOTES / "owner" / "2026-12-04-geography-whats-left"
CACHE = g2.CACHE
PARSE_LOG = g2.LOGS / "geography2_more_parse_failures.jsonl"
DIRS = g2.DIRS
GEO = Path("data/corpus/lab/sources/geography2")


def settings(cfg: dict) -> dict:
    return cfg["lab"]["geography2"]["whats_left"]


def repo(p: str) -> Path:
    """Paths are relative to the repository root, where every lab command runs."""
    return Path(p)


# --------------------------------------------------------------------------- Part 1: texts


def pdf_text(path: Path) -> str:
    return subprocess.run(
        ["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True, check=True
    ).stdout


def html_text(path: Path) -> str:
    t = path.read_text(errors="replace")
    t = re.sub(r"(?s)<(script|style).*?</\1>", " ", t)
    t = re.sub(r"<(p|br|div|h\d|li)[^>]*>", "\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n\n", t)


def scholar_body(spec: dict) -> str | None:
    """The part of a scholar's text that is read: from the start marker to the end marker."""
    p = repo(spec["path"])
    if not p.exists():
        return None
    t = pdf_text(p) if p.suffix == ".pdf" else html_text(p)
    a = re.search(spec["start"], t)
    b = re.search(spec["end"], t[a.end() if a else 0 :])
    start = a.start() if a else 0
    return t[start : start + (a.end() - a.start() if a else 0) + (b.start() if b else len(t))]


def chunks(text: str, n_words: int) -> list[str]:
    """Consecutive lines joined up to about ``n_words`` words; a chunk ends at a line end."""
    got, cur, size = [], [], 0
    for line in text.splitlines():
        w = len(line.split())
        if not w:
            continue
        if cur and size + w > n_words:
            got.append("\n".join(cur))
            cur, size = [], 0
        cur.append(line.strip())
        size += w
    if cur:
        got.append("\n".join(cur))
    return got


def scholar_prompt(text: str, author: str) -> str:
    return (
        f"The passage below is from {author}'s study of the internal geography of the Book of "
        "Mormon: the map its own text implies, before any placement on real ground. List every "
        "relation between places in the Book of Mormon's lands that the author says the Book of "
        "Mormon text states or implies, as he reads it. Do not list placements on real-world "
        "ground (Mexico, Guatemala, Tehuantepec, New York and the like), relations he rejects, "
        "or anything from your own knowledge of the Book of Mormon; use only what this passage "
        "says.\n\n" + g2.VOCAB + '\n\nPlace names are the Book of Mormon\'s ("Zarahemla", '
        '"land of Nephi", "east sea", "narrow neck", "river Sidon"), as the passage spells them. '
        "Every item also has ref: the Book of Mormon reference the author cites for it "
        '(e.g. "Alma 22:32"), or null.\n\nReply with a JSON array of objects and nothing else; '
        "[] if the passage states no such relation.\n\nPassage:\n" + text
    )


def scholar_windows(cfg: dict) -> tuple[dict, dict]:
    s = settings(cfg)
    got, missing = {}, {}
    for name, spec in s["scholars"].items():
        body = scholar_body(spec)
        if body is None:
            missing[name] = "not attempted: the source is not on disk"
            continue
        got[name] = [
            {"id": f"{name}:{k:03d}", "text": c, "words": len(c.split())}
            for k, c in enumerate(chunks(body, s["chunk_words"]))
        ]
    return got, missing


def cmd_scholars_jobs(cfg: dict) -> dict:
    s = settings(cfg)
    wins, missing = scholar_windows(cfg)
    jobs = [
        {"id": w["id"], "prompt": scholar_prompt(w["text"], s["scholars"][n]["author"])}
        for n, ws in wins.items()
        for w in ws
    ]
    for reading in ("first", "second"):
        out(CARD / f"jobs_scholars_{reading}.jsonl").write_text(
            "".join(json.dumps(j) + "\n" for j in jobs)
        )
    out(CACHE / "scholar_windows.json").write_text(json.dumps(wins))
    return {
        "texts": {
            n: {"passages": len(ws), "words": sum(w["words"] for w in ws)} for n, ws in wins.items()
        },  # fmt: skip
        "not_attempted": missing,
        "questions_per_reading": len(jobs),
        "models": {"first": s["first_model"], "second": s["second_model"]},
    }


# --------------------------------------------------------------------------- Part 1: tables


def scholar_tables(cfg: dict, reading: str) -> dict:
    """Per scholar: passages answered / unreadable / open, relations (with passage), table."""
    generic = set(cfg["lab"]["geography2"]["generic_places"])
    wins = json.loads((CACHE / "scholar_windows.json").read_text())
    ans = g2.load_answers(CARD / f"answers_scholars_{reading}.jsonl")
    res = {}
    for name, ws in wins.items():
        rels, n_ok, n_bad, n_open, dropped = [], 0, 0, 0, 0
        for w in ws:
            if w["id"] not in ans:
                n_open += 1
                continue
            items = g2.parse_reply(ans[w["id"]])
            if items is None:
                n_bad += 1
                with out(PARSE_LOG).open("a") as fh:
                    fh.write(json.dumps({"id": w["id"], "reading": reading}) + "\n")
                continue
            n_ok += 1
            for it in items:
                names = [it[k] for k in ("a", "b", "river") if it.get(k)]
                if not all(g2.in_window(x, w["text"]) for x in names):
                    dropped += 1
                    continue
                r = dict(it) | {"window": w["id"], "ref": it.get("ref") or w["id"]}
                for k in ("a", "b", "river"):
                    if r.get(k):
                        r[k] = g2.norm(r[k])
                rels.append(r)
        res[name] = {
            "passages_answered": n_ok,
            "unreadable": n_bad,
            "open": n_open,
            "dropped_name_not_in_passage": dropped,
            "relations": rels,
            "table": g2.build_table(rels, generic),
        }
    return res


def _step(a: str, b: str) -> int:
    d = (DIRS.index(a) - DIRS.index(b)) % 8
    return min(d, 8 - d)


def compare(r: dict, t: dict) -> str:
    """One relation ``r`` against one of the same item key in another table: stated,
    contradicted or other value. Keys are compared with ``lab.geography2.item_label``."""
    (_, lr), (_, lt) = g2.item_label(r), g2.item_label(t)
    k = r["kind"]
    if k in ("direction", "flows"):
        d = _step(lr, lt)
        return "stated" if d <= 1 else "contradicted" if d >= 3 else "other value"
    if k == "higher":
        return "stated" if lr == lt else "contradicted"
    if k == "sea":
        if "any" in (lr, lt):
            return "stated"
        d = _step(lr, lt)
        return "stated" if d == 0 else "contradicted" if d >= 3 else "other value"
    if k == "river":
        return "stated" if lr == lt else "other value"
    return "stated"  # days (any number), water, neck, strip, near: the relation is there


def score(ref_table: list[dict], other: list[dict]) -> dict:
    """Every relation of ``ref_table`` looked up in ``other``: stated / contradicted / other
    value / absent (both places named in ``other`` or not). Refs of contradictions kept."""
    by_key: dict[tuple, list[dict]] = {}
    for t in other:
        by_key.setdefault(g2.item_label(t)[0], []).append(t)
    named = {t[k] for t in other for k in ("a", "b", "river") if t.get(k)}
    counts: Counter = Counter()
    contra = []
    for r in ref_table:
        key = g2.item_label(r)[0]
        hits = by_key.get(key, [])
        if not hits:
            places = [r[k] for k in ("a", "b", "river") if r.get(k)]
            counts["absent, places named" if all(p in named for p in places)
                   else "absent, a place not named"] += 1  # fmt: skip
            continue
        verdicts = [compare(r, t) for t in hits]
        v = (
            "stated"
            if "stated" in verdicts
            else "contradicted"
            if "contradicted" in verdicts
            else "other value"
        )
        counts[v] += 1
        if v == "contradicted":
            contra.append(
                {
                    "relation": g2.item_label(r)[0] + (g2.item_label(r)[1],),
                    "refs": r["refs"][:6],
                    "other": [g2.item_label(t)[1] for t in hits],
                    "other_refs": sorted({x for t in hits for x in t["refs"]})[:6],
                }
            )
    n = len(ref_table)
    return {
        "relations": n,
        "counts": dict(counts),
        "coverage": round(counts["stated"] / n, 4) if n else None,
        "contradicted_share": round(counts["contradicted"] / n, 4) if n else None,
        "contradictions": contra,
    }


def on_places(table: list[dict], places: set[str]) -> list[dict]:
    """The relations of ``table`` whose every place is in ``places``."""
    return [r for r in table if all(r[k] in places for k in ("a", "b", "river") if r.get(k))]


def places_of(table: list[dict]) -> set[str]:
    return {r[k] for r in table for k in ("a", "b", "river") if r.get(k)}


def agreed(first: dict, second: dict, generic: set[str]) -> list[dict]:
    """Relations both readings keyed in the same passage with the same label."""
    lab2 = {(r["window"], *g2.item_label(r)[0], g2.item_label(r)[1]) for r in second}
    keep = [r for r in first if (r["window"], *g2.item_label(r)[0], g2.item_label(r)[1]) in lab2]
    return g2.build_table(keep, generic)


def cmd_scholars_run(cfg: dict) -> dict:
    s = settings(cfg)
    generic = set(cfg["lab"]["geography2"]["generic_places"])
    first, second = scholar_tables(cfg, "first"), scholar_tables(cfg, "second")
    res: dict = {
        "label": "keyed by a model from the scholars' texts (simulated judging by an AI model): "
        f"{s['first_model']} first, a blind second reading by {s['second_model']}; exploratory",
        "texts": {},
    }
    waiting = sum(
        t[k] for tabs in (first, second) for t in tabs.values() for k in ("open", "unreadable")
    )
    for n in first:
        f, sc = first[n], second[n]
        res["texts"][n] = {
            "first": {k: f[k] for k in ("passages_answered", "unreadable", "open",
                                        "dropped_name_not_in_passage")}
            | {"relations": len(f["table"])},
            "second": {k: sc[k] for k in ("passages_answered", "unreadable", "open",
                                          "dropped_name_not_in_passage")}
            | {"relations": len(sc["table"])},
            "agreement": g2.kappa(f["relations"], sc["relations"]),
            "agreed_relations": len(agreed(f["relations"], sc["relations"], generic)),
            "by_kind": dict(Counter(r["kind"] for r in f["table"])),
        }  # fmt: skip
    if waiting:
        res["stopped"] = f"not attempted: {waiting} answers open or unreadable (to be re-asked)"
        return res
    # Known answer: Clark's ten points (keyed by hand) recovered from the first reading of
    # Clark's article.
    key = json.loads(g2.CLARK_KEY.read_text())
    feats = [f for rec in key["points"].values() for f in rec["features"]]
    ct = first[s["known_text"]]["table"]
    found = [f for f in feats if any(g2.matches(f, r) for r in ct)]
    points = {
        p: all(any(g2.matches(f, r) for r in ct) for f in rec["features"])
        for p, rec in key["points"].items()
    }
    share = len(found) / len(feats)
    res["known_answer"] = {
        "features": len(feats),
        "found": len(found),
        "share": round(share, 4),
        "bar": s["known_bar"],
        "points_rebuilt": sum(points.values()),
        "points": points,
        "passed": share >= s["known_bar"],
    }
    # The model's reading of the book (first reading, all windows: the table `run` uses).
    book_first, _ = g2.tables_from_answers(cfg, "book")
    book = book_first["book_of_mormon"]["table"]
    res["book_table"] = {"relations": len(book), "by_kind": dict(Counter(r["kind"] for r in book))}
    tabs = {}
    for n in first:
        ok = res["texts"][n]["agreement"]["kappa"] is not None and (
            res["texts"][n]["agreement"]["kappa"] >= s["kappa_bar"]
        )
        tabs[n] = {
            "first_reading": first[n]["table"],
            "agreed": agreed(first[n]["relations"], second[n]["relations"], generic),
        }
        res["texts"][n]["kappa_passed"] = ok
        res["texts"][n]["main_table"] = "first_reading" if ok else "agreed"
    res["scores"] = {}
    for n, t in tabs.items():
        res["scores"][n] = {}
        for which, table in t.items():
            res["scores"][n][which] = {
                "scholar_in_model": score(table, book),
                "model_in_scholar": score(on_places(book, places_of(table)), table),
            }
    names = list(tabs)
    if len(names) == 2:
        a, b = names
        res["scholar_vs_scholar"] = {
            which: {
                f"{a}_in_{b}": score(on_places(tabs[a][which], places_of(tabs[b][which])),
                                     tabs[b][which]),
                f"{b}_in_{a}": score(on_places(tabs[b][which], places_of(tabs[a][which])),
                                     tabs[a][which]),
            }
            for which in ("first_reading", "agreed")
        }  # fmt: skip
        res["scholar_vs_scholar_note"] = (
            "each scholar's relations on places the other names, looked up in the other's table; "
            "the model's line to compare is model_in_scholar and scholar_in_model restricted the "
            "same way"
        )
        for n in names:
            for which in ("first_reading", "agreed"):
                tb = tabs[n][which]
                res["scores"][n][which]["scholar_in_model_on_model_places"] = score(
                    on_places(tb, places_of(book)), book
                )
    if not res["known_answer"]["passed"]:
        res["reading_only"] = (
            "the known-answer check missed its bar: the scholar tables are reported as a reading "
            "only, and no comparison is called a result"
        )
    return res


# --------------------------------------------------------------------------- Part 2: the maps panel


def candidate_files(cfg: dict) -> dict[str, list[str]]:
    return settings(cfg)["maps_panel"]["candidates"]


def cmd_maps_screen(cfg: dict) -> dict:
    s = settings(cfg)["maps_panel"]
    pat = cfg["lab"]["geography2"]["invented_added"]["screen_pattern"]
    bar = cfg["lab"]["geography2"]["invented_added"]["screen_bar"]
    res: dict = {"screen_bar": bar, "files": {}, "worlds": {}, "not_attempted": {}}
    for world, stems in candidate_files(cfg).items():
        passed = []
        for stem in stems:
            p = repo(str(GEO / f"{stem}.txt"))
            if not p.exists():
                res["not_attempted"][stem] = "not attempted: file not on disk"
                continue
            r = g2.screen_rate(g2.gutenberg_body(p.read_text(errors="replace")), pat)
            r["in"] = r["per_10k"] >= bar
            res["files"][stem] = r | {"world": world}
            if r["in"]:
                passed.append(stem)
        res["worlds"][world] = {
            "group": s["groups"].get(world, "invented"),
            "files_in": passed,
            "in": bool(passed),
        }
    return res


def maps_texts(cfg: dict, screen: dict) -> dict:
    """The texts to read: one per world that passed, its passing files joined."""
    s = settings(cfg)["maps_panel"]
    got = {}
    for world, rec in screen["worlds"].items():
        if rec["in"]:
            got[f"{world}_maps"] = {
                "source": "files",
                "paths": [str(repo(str(GEO / f"{f}.txt"))) for f in rec["files_in"]],
                "groups": [s["groups"].get(world, "invented")],
            }
    return got


def cmd_maps_jobs(cfg: dict) -> dict:
    s = settings(cfg)["maps_panel"]
    g = cfg["lab"]["geography2"]
    screen = json.loads((OUT / "maps_screen.json").read_text())
    texts = maps_texts(cfg, screen)
    order = sorted(
        texts,
        key=lambda n: -max(screen["files"][f]["per_10k"]
                           for f in screen["worlds"][n.removesuffix("_maps")]["files_in"]),
    )  # fmt: skip
    wins, missing = g2.all_windows(cfg, texts=texts)
    first, second, counts, total, not_read = [], [], {}, 0, []
    for name in order:
        if name not in wins:
            continue
        rec = wins[name]
        ids = [w["id"] for w in rec["windows"]]
        sec = g2.second_sample(ids, g["second_share"], g["seed"])
        if total + len(ids) + len(sec) > s["max_questions"]:
            not_read.append(name)
            continue
        total += len(ids) + len(sec)
        first += [{"id": w["id"], "prompt": g2.judge_prompt(w, rec["places"])}
                  for w in rec["windows"]]  # fmt: skip
        second += [
            {"id": w["id"] + "#2", "prompt": g2.judge_prompt_second(w, rec["places"])}
            for w in rec["windows"]
            if w["id"] in sec
        ]
        counts[name] = {
            "groups": texts[name]["groups"],
            "words": rec["words"],
            "windows": rec["all_windows"],
            "coded_windows": len(ids),
            "second": len(sec),
            "fixed_place_list": len(rec["places"]),
        }
    out(CARD / "jobs_maps_first.jsonl").write_text("".join(json.dumps(j) + "\n" for j in first))
    out(CARD / "jobs_maps_second.jsonl").write_text("".join(json.dumps(j) + "\n" for j in second))
    out(CACHE / "windows_maps.json").write_text(json.dumps({n: wins[n] for n in counts}))
    return {
        "texts": counts,
        "not_read_over_cap": not_read,
        "not_attempted": missing,
        "questions": {"first": len(first), "second": len(second)},
        "models": {"first": g["judge_model"], "second": s["second_model"]},
    }


def cmd_maps_run(cfg: dict) -> dict:
    s = settings(cfg)["maps_panel"]
    g = cfg["lab"]["geography2"]
    wins = json.loads((CACHE / "windows_maps.json").read_text())
    ans: dict[str, str] = {}
    for f in sorted(CARD.glob("answers_maps_*.jsonl")):  # first reading, its parts, second
        if not f.stem.endswith("_unreadable"):
            ans |= g2.load_answers(f)
    first = g2.coded_tables(wins, ans, cfg, log=PARSE_LOG)
    second = g2.coded_tables(wins, ans, cfg, second=True, log=PARSE_LOG)
    res: dict = {
        "label": "coded by the model judge (simulated judging by an AI model); exploratory",
        "texts": {},
    }
    sampled = {
        n: g2.second_sample([w["id"] for w in rec["windows"]], g["second_share"], g["seed"])
        for n, rec in wins.items()
    }
    sec_ids = set().union(*sampled.values()) if sampled else set()
    waiting = 0
    for n, t in first.items():
        t2 = second[n]
        not_sampled = len(wins[n]["windows"]) - len(sampled[n])
        v = {
            "windows_answered": t["windows_answered"],
            "unparseable": t["unparseable"],
            "open": t["open"],
            "second_unparseable": t2["unparseable"],
            "second_open": t2["open"] - not_sampled,
            "relations": len(t["table"]),
            "agreement": g2.kappa(
                [r for r in t["relations"] if r["window"] in sec_ids], t2["relations"]
            ),
        }
        res["texts"][n] = v
        waiting += v["unparseable"] + v["open"] + v["second_unparseable"] + v["second_open"]
    if waiting:
        res["stopped"] = f"not attempted: {waiting} answers open or unreadable (to be re-asked)"
        return res
    # Every earlier text, the added panel, and this one; Oz's first two books leave when the
    # later Oz books are in (a world counts once); renamed real land is beside, never in the AUC.
    c = copy.deepcopy(cfg)
    added_ans = g2.load_answers(g2.CARD_ADDED / "answers_invented.jsonl")
    added_w = json.loads((CACHE / "windows_added.json").read_text())
    added = {n: t["table"] for n, t in g2.coded_tables(added_w, added_ans, cfg).items()}
    earlier = {
        n: t["table"]
        for which in ("check", "panel")
        for n, t in g2.tables_from_answers(cfg, which)[0].items()
    }
    mine = {n: t["table"] for n, t in first.items()}
    groups = {n: rec["groups"] for n, rec in json.loads(
        (OUT / "maps_jobs.json").read_text())["texts"].items()}  # fmt: skip
    texts = g["texts"] | g["invented_added"]["texts"]
    for n in mine:
        texts = texts | {n: {"groups": groups[n]}}
    c["lab"]["geography2"]["texts"] = texts
    drop = {x for n in mine for x in s["replaces"].get(n.removesuffix("_maps"), [])}
    panel = {n: t for n, t in (earlier | added | mine).items() if n not in drop}
    book_first, _ = g2.tables_from_answers(cfg, "book")
    book = {"book_of_mormon": book_first["book_of_mormon"]["table"]}
    pb = g2.part_b(c, {n: t for n, t in panel.items()
                       if "renamed_real" not in texts[n]["groups"]}, book)  # fmt: skip
    res["left_out_as_same_world"] = sorted(drop & set(earlier | added))
    res["part_b_all_panels"] = pb
    n_book = pb["book_statements"]
    res["renamed_real_beside"] = {
        n: g2.subsampled(t, n_book, g, g["seed"])
        for n, t in mine.items()
        if "renamed_real" in groups[n]
    }
    inv_rated = [
        n
        for n, v in pb["texts"].items()
        if "invented" in v["groups"]
        and v["rate"] is not None
        and v["statements"] >= g["part_b_min_statements"]
    ]
    res["invented_worlds_with_a_rate"] = sorted(inv_rated)
    res["finding"] = (
        "enough invented worlds to measure"
        if len(inv_rated) >= g["part_b"]["min_texts"]
        else "fewer than the needed invented worlds state enough geography to measure "
        "self-contradiction, even worlds drawn on maps by their authors"
    )
    return res


# --------------------------------------------------------------------------- unreadable replies


def set_aside(answers: Path) -> dict:
    """Move every reply that cannot be read out of ``answers`` into ``<stem>_unreadable.jsonl``,
    so the next judge pass asks it again; an unreadable reply is never counted. Ids ending in
    ``#2`` are second readings in the line format; all others are JSON arrays."""
    if not answers.exists():
        return {"kept": 0, "set_aside": 0}
    keep, bad = [], []
    for line in answers.read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        parse = g2.parse_reply_second if r["id"].endswith("#2") else g2.parse_reply
        (keep if parse(r["reply"]) is not None else bad).append(line)
    if bad:
        side = answers.with_name(answers.stem + "_unreadable.jsonl")
        with out(side).open("a") as fh:
            fh.write("".join(x + "\n" for x in bad))
        tmp = answers.with_suffix(".tmp")
        out(tmp).write_text("".join(x + "\n" for x in keep))
        tmp.replace(answers)
    return {"kept": len(keep), "set_aside": len(bad)}


# --------------------------------------------------------------------------- main


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument(
        "cmd",
        choices=["scholars-jobs", "scholars-run", "maps-screen", "maps-jobs", "maps-run"]
        + ["set-aside"],
    )
    ap.add_argument("answers", nargs="?", type=Path)
    a = ap.parse_args(argv)
    if a.cmd == "set-aside":
        print(json.dumps(set_aside(a.answers)))
        return 0
    cfg = config.load()
    fn, path = {
        "scholars-jobs": (cmd_scholars_jobs, OUT / "scholars_jobs.json"),
        "scholars-run": (cmd_scholars_run, OUT / "result_scholars.json"),
        "maps-screen": (cmd_maps_screen, OUT / "maps_screen.json"),
        "maps-jobs": (cmd_maps_jobs, OUT / "maps_jobs.json"),
        "maps-run": (cmd_maps_run, OUT / "result_maps_panel.json"),
    }[a.cmd]
    res = fn(cfg)
    g2.write(path, res)
    brief = {k: v for k, v in res.items() if k not in ("scores", "scholar_vs_scholar", "files")}
    print(json.dumps(brief, indent=1, default=str)[:5000])
    return 1 if "stopped" in res else 0


if __name__ == "__main__":
    raise SystemExit(main())
