"""BOM-112 follow-up: a checklist drawn from a book on ancient Israel, read as the Dales' list was.

The Dales drew 131 statements from Coe's *The Maya*. Here a list of the same size and shape is
drawn from Edward Day, *The Social Life of the Hebrews* (1901, public domain; ``lab.sources``
``day_social_life_hebrews_1901``): a model (``israel.draw_model``) lists the features each section
of Day states, as general lines in the Dales' style; the same model merges them; a seeded sample
in the Dales' category counts is the list. It is drawn without looking at any scored text (the
Dales kept only what the Book of Mormon matched; that would put the book first by construction).
The list is then read exactly as the third design of ``lab.dalechecklist`` read the Maya list:
the same prompt, sections, batch rule, 20 decoys, reader and second reader, on the same seven
texts. Every answer is **simulated judging by an AI model**.
Card: ``data/private/lab/owner/2026-12-04-israel-checklist/card.md``.

Usage::

    python -m lab.dalechecklist_israel draw-jobs   # Day in sections -> private draw jobs (seconds)
    python -m lab.dalechecklist_israel merge-job   # after the draw answers: one merge question
    python -m lab.dalechecklist_israel list        # after the merge answer: list -> .../israel.json
    python -m lab.dalechecklist_israel jobs        # the reading questions, all seven texts (1 min)
    python -m lab.dalechecklist_israel score       # checks, then counts -> .../israel.json
"""

from __future__ import annotations

import argparse
import json
import random
import re
from pathlib import Path

from lab import dalechecklist as dc
from lab import dalechecklist_coding as coding
from lab.paths import NOTES, out
from metadata import config

FOLDER = NOTES / "owner" / "2026-12-04-israel-checklist"
OUT = dc.PUBLIC / "israel.json"
SIMULATED = "simulated judging by an AI model"
CATS = ("political", "cultural_social", "religious", "military", "physical_geographical",
        "technological_misc")  # fmt: skip
JOBS_DRAW = FOLDER / "jobs_draw.jsonl"
JOBS_MERGE = FOLDER / "jobs_merge.jsonl"
LIST = FOLDER / "list.json"
JOBS_READ = FOLDER / "jobs3_israel.jsonl"
JOBS_READ_SECOND = FOLDER / "jobs3_israel_second.jsonl"


def settings(cfg: dict) -> dict:
    return cfg["lab"]["dale_checklist"]["israel"]


def day_text(cfg: dict) -> str:
    """Day's body: from the first 'PART I' heading after the contents to the first appendix."""
    lines = Path(settings(cfg)["source"]).read_text(encoding="utf-8").splitlines()
    start = next(i for i, ln in enumerate(lines) if i > 240 and re.match(r"^PART\s+I\s*$", ln))
    end = next(i for i, ln in enumerate(lines) if i > start and re.match(r"^APPENDIX\s*$", ln))
    return " ".join(" ".join(lines[start:end]).split())


DRAW = """This is part of a study; your answer is recorded as simulated judging by an AI model.

Below is one section (part {part} of {parts}) of a scholar's book on the social life of the \
ancient Hebrews.

<section>
{text}
</section>

List every concrete feature of the society, land, religion, warfare or technology of the ancient \
Hebrews that this section states, as the section describes it for the time before the Babylonian \
exile. Write each as one short, general sentence in the present tense, in the style of a \
checklist ("Slavery is practised." "Cities are walled." "Priests keep genealogies."), so that it \
could be checked against any book about any people. Do not name Israel, Hebrews, Jews, Yahweh, \
any person, any people or any place. One feature per line. Put each in one of six categories: \
political, cultural_social, religious, military, physical_geographical, technological_misc.

Answer with one line per feature and nothing else:
category | feature"""

MERGE = """This is part of a study; your answer is recorded as simulated judging by an AI model.

Below are feature lines listed from the sections of one book about ancient society, each with a \
category. Several lines say the same thing in other words. Merge them into a list of distinct \
features: where two or more lines state the same feature, keep one line for it (you may reword it \
to cover them, keeping it short and general); keep every feature that is distinct; do not add \
features that are not in the list. Keep each feature's category (if merged lines differ, choose \
the best one).

{lines}

Answer with one line per distinct feature and nothing else:
category | feature"""

_LINE = re.compile(r"^\W*(" + "|".join(CATS) + r")\W*\|\s*(.+?)\s*$", re.I)


def parse_lines(reply: str | None) -> list[tuple[str, str]] | None:
    rows = []
    for ln in (reply or "").splitlines():
        m = _LINE.match(ln.strip())
        if m:
            rows.append((m.group(1).lower(), m.group(2).strip()))
    return rows or None


def _load(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []


def _answers(jobs: Path) -> tuple[dict[str, list], list[str], list[str]]:
    ans = jobs.with_name(jobs.name.replace("jobs_", "answers_"))
    js = [j["id"] for j in _load(jobs)]
    got, bad = {}, {}
    for r in _load(ans):
        p = parse_lines(r.get("reply"))
        if p is None:
            bad[r["id"]] = r.get("reply")
        else:
            got[r["id"]] = p
    unread = sorted(set(bad) - set(got))
    if unread:
        out(dc.LOGS / f"israel_unparsed_{jobs.stem}.jsonl").write_text(
            "".join(json.dumps({"id": i, "reply": bad[i]}) + "\n" for i in unread))  # fmt: skip
    return got, [i for i in js if i not in got and i not in bad], unread


def draw_jobs(cfg: dict) -> dict:
    s = settings(cfg)
    text = day_text(cfg)
    w = text.split()
    cut = dc.sections(text, s["draw_section_words"], dc.third(cfg)["section_overlap_words"])
    rows = [{"id": f"draw|s{k:02d}", "prompt": DRAW.format(part=k, parts=len(cut),
                                                          text=" ".join(w[a:b]))}
            for k, (a, b) in enumerate(cut, 1)]  # fmt: skip
    out(JOBS_DRAW).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    out(JOBS_DRAW.with_name("answers_draw.jsonl")).touch()
    return {"words": len(w), "sections": len(cut), "questions": len(rows), "model": s["draw_model"]}


def merge_job(cfg: dict) -> dict:
    got, left, unread = _answers(JOBS_DRAW)
    if left or unread:
        return {"refused": "draw answers open or unreadable", "open": left, "unreadable": unread}
    lines = [f"{c} | {f}" for k in sorted(got) for c, f in got[k]]
    row = {"id": "merge", "prompt": MERGE.format(lines="\n".join(lines))}
    out(JOBS_MERGE).write_text(json.dumps(row, ensure_ascii=False) + "\n")
    out(JOBS_MERGE.with_name("answers_merge.jsonl")).touch()
    return {
        "drawn_lines": len(lines),
        "by_category": {c: sum(x == c for k in got for x, _ in got[k]) for c in CATS},
    }


def sample(merged: list[tuple[str, str]], counts: list[int], seed: int) -> dict:
    """The Dales' shape: per category its count, a seeded sample (all, if fewer)."""
    rng = random.Random(seed)
    keep, short = [], {}
    for c, n in zip(CATS, counts, strict=True):
        pool = [f for cat, f in merged if cat == c]
        pick = sorted(rng.sample(range(len(pool)), min(n, len(pool))))
        keep += [(c, pool[i]) for i in pick]
        if len(pool) < n:
            short[c] = n - len(pool)
    items = {f"I:{k:03d}": {"category": c, "feature": f} for k, (c, f) in enumerate(keep, 1)}
    return {
        "items": items,
        "shortfall": short,
        "merged_by_category": {c: sum(x == c for x, _ in merged) for c in CATS},
    }


def make_list(cfg: dict) -> dict:
    s = settings(cfg)
    got, left, unread = _answers(JOBS_MERGE)
    if left or unread or "merge" not in got:
        return {"refused": "merge answer open or unreadable", "open": left, "unreadable": unread}
    merged = got["merge"]
    res = {
        **sample(merged, s["category_counts"], s["seed"]),
        "merged": len(merged),
        "drawn_by": s["draw_model"],
        "source": s["source"],
        "label": SIMULATED + ": the feature lines are a model's, drawn from Day 1901",
    }
    out(LIST).write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
    return res


def _feature(i: str, items: dict) -> str:
    return coding.DECOY_FEATURE[i] if i.startswith("D:") else items[i]["feature"]


def reading_jobs(cfg: dict) -> dict:
    """The third design's questions with the Israel list in place of the Dales' items."""
    s3 = dc.third(cfg)
    items = json.loads(LIST.read_text())["items"]
    groups = dc.batches(list(items), list(coding.DECOY_FEATURE), s3["max_items_per_question"],
                        s3["seed"])  # fmt: skip
    main, second, per = [], [], {}
    for name, text in dc.control_texts(cfg).items():
        if text is None:
            per[name] = "not attempted (text not held)"
            continue
        w = text.split()
        cut = dc.sections(text, s3["section_words"], s3["section_overlap_words"])
        n2 = s3["second_reader_sections"][dc.BOM if name == dc.BOM else "control"]
        pick = dc._sample(len(cut), n2, s3["seed"], name)
        for k, (a, b) in enumerate(cut, 1):
            body = " ".join(w[a:b])
            for g, group in enumerate(groups, 1):
                feats = "\n".join(f"F{n:02d}. {_feature(i, items)}" for n, i in enumerate(group, 1))
                job = {
                    "id": f"{name}|s{k:02d}|b{g}",
                    "items": group,
                    "prompt": dc.PROMPT3.format(
                        part=k,
                        parts=len(cut),
                        words=b - a,
                        text=body,
                        features=feats,
                        loc=s3["location_words"],
                    ),
                }
                main.append(job)
                if k - 1 in pick:
                    second.append(job)
        per[name] = {"sections": len(cut), "second_reader_sections": [x + 1 for x in pick]}
    for path, rows in ((JOBS_READ, main), (JOBS_READ_SECOND, second)):
        out(path).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
        out(dc.answers_for(path)).touch()
    return {"questions": len(main), "second_reader_questions": len(second), "per_text": per,
            "batches": [len(g) for g in groups], "reader": s3["reader_model"],
            "second_reader": s3["second_reader_model"]}  # fmt: skip


def summary(name: str, per: dict[str, dict], n_items: int, decoy_bar: float) -> dict:
    mine = {k.split("|", 1)[1]: v for k, v in per.items() if k.startswith(name + "|")}
    sup = sorted(i for i, v in mine.items() if v["supports"] and i.startswith("I:"))
    dec = sorted(i for i, v in mine.items() if v["supports"] and i.startswith("D:"))
    n_dec = sum(i.startswith("D:") for i in mine)
    rej = (n_dec - len(dec)) / n_dec if n_dec else None
    return {"supported": len(sup), "share": round(len(sup) / n_items, 3),
            "decoys_supported": dec, "decoy_rejection": None if rej is None else round(rej, 3),
            "decoy_guard_met": rej is not None and rej >= decoy_bar, "items": sup}  # fmt: skip


def score(cfg: dict) -> dict:
    s, s3 = settings(cfg), dc.third(cfg)
    lst = json.loads(LIST.read_text())
    n = len(lst["items"])
    r = dc.read_answers3(JOBS_READ, "israel")
    r2 = dc.read_answers3(JOBS_READ_SECOND, "israel_second")
    for stage, x in (("reading", r), ("second reader", r2)):
        no = dc._refuse_open(stage, x)
        if no:
            return {**no, "label": SIMULATED}
    per = dc.per_item(r)
    texts = sorted({k.split("|", 1)[0] for k in per})
    res = {t: summary(t, per, n, s3["decoy_bar"]) for t in texts}
    where = dc.outside_quotes(per, dc._norm3(dc.bom_text(drop_quotes=True)))
    keep = [i for i in res[dc.BOM]["items"] if where.get(i) == "outside"]
    res[dc.BOM + "_without_quoted_chapters"] = {
        "supported": len(keep),
        "share": round(len(keep) / n, 3),
    }
    kjv = res["kjv_historical_books"]
    agree = dc.agreement(r, r2, dc.BOM)
    checks = {
        "kjv_positive_control": {
            "share": kjv["share"],
            "bar": s["kjv_bar"],
            "met": kjv["share"] >= s["kjv_bar"],
        },
        "decoys": {t: v["decoy_guard_met"] for t, v in res.items() if "decoy_guard_met" in v},
        "second_reader_book_of_mormon": {
            **agree,
            "bar": s3["second_reader_kappa_bar"],
            "met": agree["kappa"] is not None and agree["kappa"] >= s3["second_reader_kappa_bar"],
        },
    }
    controls_agree = {t: dc.agreement(r, r2, t) for t in texts if t != dc.BOM}
    maya = json.loads((dc.PUBLIC / "result.json").read_text())["controls_third_design"]["texts"]
    side = {t: {"israel_items": res[t]["supported"], "israel_share": res[t]["share"],
                "maya_items": maya.get(t, {}).get("positive_supported"),
                "maya_share": round(maya[t]["positive_supported"] / 131, 3) if t in maya else None}
            for t in res}  # fmt: skip
    nonbible = [t for t in texts if t not in (dc.BOM, "kjv_historical_books")]
    best_i = max(nonbible, key=lambda t: res[t]["supported"])
    mc = {t: v["positive_supported"] for t, v in maya.items() if "positive_supported" in v}
    best_m = max(nonbible, key=lambda t: mc[t])
    lead = {"israel": {"book": res[dc.BOM]["supported"], "best_non_bible": best_i,
                       "its_count": res[best_i]["supported"],
                       "lead": res[dc.BOM]["supported"] - res[best_i]["supported"],
                       "rank": 1 + sum(res[t]["supported"] > res[dc.BOM]["supported"]
                                       for t in texts)},
            "maya": {"book": mc[dc.BOM], "best_non_bible": best_m, "its_count": mc[best_m],
                     "lead": mc[dc.BOM] - mc[best_m],
                     "rank": 1 + sum(mc[t] > mc[dc.BOM] for t in texts if t in mc)}}  # fmt: skip
    passed = (
        checks["kjv_positive_control"]["met"]
        and checks["decoys"].get(dc.BOM, False)
        and checks["second_reader_book_of_mormon"]["met"]
    )
    return {"label": SIMULATED + " (reader " + s3["reader_model"] + ", second reader "
            + s3["second_reader_model"] + ")", "source": s["source"], "items": n,
            "shortfall": lst["shortfall"], "checks": checks, "checks_passed": bool(passed),
            "texts": res, "side_by_side": side, "lead": lead,
            "controls_second_reader": controls_agree, "rule": s3["rule"]}  # fmt: skip


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["draw-jobs", "merge-job", "list", "jobs", "score"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "draw-jobs":
        res = draw_jobs(cfg)
    elif a.cmd == "merge-job":
        res = merge_job(cfg)
    elif a.cmd == "list":
        res = make_list(cfg)
        if "refused" not in res:
            pub = {"list": {k: v for k, v in res.items() if k != "merged"}, "merged": res["merged"]}
            out(OUT).write_text(json.dumps({**pub, **config.stamp()}, indent=1,
                                           ensure_ascii=False) + "\n")  # fmt: skip
            res = {k: v for k, v in res.items() if k != "items"}
    elif a.cmd == "jobs":
        res = reading_jobs(cfg)
    else:
        res = score(cfg)
        if "refused" not in res:
            old = json.loads(OUT.read_text()) if OUT.exists() else {}
            old["reading"] = {**res, **config.stamp()}
            out(OUT).write_text(json.dumps(old, indent=1, ensure_ascii=False) + "\n")
            res = {k: v for k, v in res.items() if k not in ("texts",)}
    print(json.dumps(res, indent=1, ensure_ascii=False))
    return 1 if "refused" in res else 0


if __name__ == "__main__":
    raise SystemExit(main())
