"""BOM-112 What's left: a checklist drawn from the King James histories themselves.

The Day (1901) list (``lab.dalechecklist_israel``) missed its positive control: the King James
histories carried 69% of it against a bar of 75%. Here the list is drawn from the books that are
its positive control: the King James histories, Joshua to Esther (the third design's control
``kjv_historical_books``). A model (``kjv_list.draw_model``) lists the features of the people's
society each reading section states or shows, as general lines in the Dales' style; the same model
merges them one category at a time; a seeded sample in the Dales' category counts is the list. It
is then read exactly as the Maya and Day lists were (``lab.dalechecklist`` third design), on the
same seven texts. The question: is the Book of Mormon's lead on the Maya list specific to the Maya?
Every answer is **simulated judging by an AI model**.
Card: ``data/private/lab/owner/2026-12-04-kjv-checklist/card.md``.

Usage::

    python -m lab.dalechecklist_kjvlist draw-jobs   # the histories in sections -> draw jobs
    python -m lab.dalechecklist_kjvlist merge-jobs  # after the draw answers: six merge questions
    python -m lab.dalechecklist_kjvlist list        # after the merges: list -> .../kjv_list.json
    python -m lab.dalechecklist_kjvlist jobs        # the reading questions, all seven texts (1 min)
    python -m lab.dalechecklist_kjvlist score       # checks, then counts -> .../kjv_list.json
"""

from __future__ import annotations

import argparse
import json
import random

from lab import dalechecklist as dc
from lab import dalechecklist_israel as il
from lab.paths import NOTES, out
from metadata import config

FOLDER = NOTES / "owner" / "2026-12-04-kjv-checklist"
OUT = dc.PUBLIC / "kjv_list.json"
SIMULATED = il.SIMULATED
CATS = il.CATS
JOBS_DRAW = FOLDER / "jobs_draw.jsonl"
JOBS_MERGE = FOLDER / "jobs_merge.jsonl"
LIST = FOLDER / "list.json"
JOBS_READ = FOLDER / "jobs3_kjvlist.jsonl"
JOBS_READ_SECOND = FOLDER / "jobs3_kjvlist_second.jsonl"
N_MAYA = 131

DRAW = """This is part of a study; your answer is recorded as simulated judging by an AI model.

Below is one section (part {part} of {parts}) of an ancient history book about one people, its \
kings, wars and worship.

<section>
{text}
</section>

List every concrete feature of the society, land, religion, warfare or technology of the people \
whose history this is that this section states or shows (a feature may be shown through events, \
named people or places, not only by a general statement). Write each as one short, general \
sentence in the present tense, in the style of a checklist ("Slavery is practised." "Cities are \
walled." "Priests keep genealogies."), so that it could be checked against any book about any \
people. Do not name Israel, Judah, Hebrews, Jews, the LORD, God by name, any person, any people \
or any place. One feature per line. Put each in one of six categories: political, \
cultural_social, religious, military, physical_geographical, technological_misc.

Answer with one line per feature and nothing else:
category | feature"""


def settings(cfg: dict) -> dict:
    return cfg["lab"]["dale_checklist"]["kjv_list"]


def source_text(cfg: dict) -> str:
    return dc.control_texts(cfg)[settings(cfg)["source_text"]]


def draw_jobs(cfg: dict) -> dict:
    s, s3 = settings(cfg), dc.third(cfg)
    text = source_text(cfg)
    w = text.split()
    cut = dc.sections(text, s3["section_words"], s3["section_overlap_words"])
    rows = [{"id": f"draw|s{k:02d}", "prompt": DRAW.format(part=k, parts=len(cut),
                                                          text=" ".join(w[a:b]))}
            for k, (a, b) in enumerate(cut, 1)]  # fmt: skip
    out(JOBS_DRAW).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    out(JOBS_DRAW.with_name("answers_draw.jsonl")).touch()
    return {"words": len(w), "sections": len(cut), "questions": len(rows), "model": s["draw_model"]}


def _answers(jobs) -> tuple[dict[str, list], list[str], list[str]]:
    """Category | feature answers by id, open ids, unreadable ids (raw text logged)."""
    ans = jobs.with_name(jobs.name.replace("jobs_", "answers_"))
    js = [j["id"] for j in il._load(jobs)]
    got, bad = {}, {}
    for r in il._load(ans):
        p = il.parse_lines(r.get("reply"))
        if p is None:
            bad[r["id"]] = r.get("reply")
        else:
            got[r["id"]] = p
    unread = sorted(set(bad) - set(got))
    if unread:
        out(dc.LOGS / f"kjvlist_unparsed_{jobs.stem}.jsonl").write_text(
            "".join(json.dumps({"id": i, "reply": bad[i]}) + "\n" for i in unread))  # fmt: skip
    return got, [i for i in js if i not in got and i not in bad], unread


def parse_draw(reply, job=None):
    """For the judge runner: the category | feature lines, or None."""
    return il.parse_lines(reply)


def parse_read(reply, job):
    """For the judge runner: the third design's reading reply, or None."""
    return dc.parse_reply3(reply or "", len(job["items"]))


def merge_jobs(cfg: dict) -> dict:
    got, left, unread = _answers(JOBS_DRAW)
    if left or unread:
        return {"refused": "draw answers open or unreadable", "open": left, "unreadable": unread}
    rows, by = [], {}
    for c in CATS:
        lines = [f"{c} | {f}" for k in sorted(got) for cat, f in got[k] if cat == c]
        by[c] = len(lines)
        rows.append({"id": f"merge|{c}", "prompt": il.MERGE.format(lines="\n".join(lines))})
    out(JOBS_MERGE).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    out(JOBS_MERGE.with_name("answers_merge.jsonl")).touch()
    return {"drawn_lines": sum(by.values()), "by_category": by}


def make_list(cfg: dict) -> dict:
    s = settings(cfg)
    got, left, unread = _answers(JOBS_MERGE)
    if left or unread or len(got) != len(CATS):
        return {"refused": "merge answers open or unreadable", "open": left, "unreadable": unread}
    # a merged line keeps the category of the question it was merged in
    merged = [(c, f) for c in CATS for _cat, f in got[f"merge|{c}"]]
    res = {
        **il.sample(merged, s["category_counts"], s["seed"]),
        "merged": len(merged),
        "drawn_by": s["draw_model"],
        "source": s["source_text"],
        "label": SIMULATED
        + ": the feature lines are a model's, drawn from the King James histories",
    }
    out(LIST).write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n")
    return res


def reading_jobs(cfg: dict) -> dict:
    """The third design's questions with this list in place of the Dales' items (as the Day
    list's ``reading_jobs``, on this folder's files)."""
    saved = (il.LIST, il.JOBS_READ, il.JOBS_READ_SECOND)
    il.LIST, il.JOBS_READ, il.JOBS_READ_SECOND = LIST, JOBS_READ, JOBS_READ_SECOND
    try:
        return il.reading_jobs(cfg)
    finally:
        il.LIST, il.JOBS_READ, il.JOBS_READ_SECOND = saved


def lead(sets: dict[str, set], items: list[str], book: str, rivals: list[str]) -> float:
    """The book's count minus the best rival's, as a share of the items, on ``items``."""
    c = {t: sum(i in sets[t] for i in items) for t in [book, *rivals]}
    return (c[book] - max(c[r] for r in rivals)) / len(items)


def lead_difference(
    maya: dict[str, set],
    mine: dict[str, set],
    maya_items: list[str],
    my_items: list[str],
    rivals: list[str],
    n: int,
    seed: int,
) -> dict:
    """Maya lead minus this list's lead, with a 95% range: each list's items resampled on its
    own, the best rival re-chosen in every resample."""  # fmt: skip
    rng = random.Random(seed)
    point = lead(maya, maya_items, dc.BOM, rivals) - lead(mine, my_items, dc.BOM, rivals)
    vals = []
    for _ in range(n):
        a = [maya_items[rng.randrange(len(maya_items))] for _ in maya_items]
        b = [my_items[rng.randrange(len(my_items))] for _ in my_items]
        vals.append(lead(maya, a, dc.BOM, rivals) - lead(mine, b, dc.BOM, rivals))
    vals.sort()
    lo, hi = vals[int(0.025 * n)], vals[min(n - 1, int(0.975 * n))]
    return {"point": round(point, 4), "ci95": [round(lo, 4), round(hi, 4)],
            "reading": "more specific to the Maya" if lo > 0
            else "not specific to the Maya"}  # fmt: skip


def score(cfg: dict) -> dict:
    s, s3 = settings(cfg), dc.third(cfg)
    lst = json.loads(LIST.read_text())
    n = len(lst["items"])
    r = dc.read_answers3(JOBS_READ, "kjvlist")
    r2 = dc.read_answers3(JOBS_READ_SECOND, "kjvlist_second")
    for stage, x in (("reading", r), ("second reader", r2)):
        no = dc._refuse_open(stage, x)
        if no:
            return {**no, "label": SIMULATED}
    per = dc.per_item(r)
    texts = sorted({k.split("|", 1)[0] for k in per})
    res = {t: il.summary(t, per, n, s3["decoy_bar"]) for t in texts}
    where = dc.outside_quotes(per, dc._norm3(dc.bom_text(drop_quotes=True)))
    keep = [i for i in res[dc.BOM]["items"] if where.get(i) == "outside"]
    res[dc.BOM + "_without_quoted_chapters"] = {"supported": len(keep),
                                                "share": round(len(keep) / n, 3)}  # fmt: skip
    kjv = res[s["source_text"]]
    agree = dc.agreement(r, r2, dc.BOM)
    bar2 = s3["second_reader_kappa_bar"]
    checks = {
        "kjv_positive_control": {"share": kjv["share"], "bar": s["kjv_bar"],
                                 "met": kjv["share"] >= s["kjv_bar"]},
        "decoys": {t: v["decoy_guard_met"] for t, v in res.items() if "decoy_guard_met" in v},
        "second_reader_book_of_mormon": {**agree, "bar": bar2,
                                         "met": agree["kappa"] is not None
                                         and agree["kappa"] >= bar2},
    }  # fmt: skip
    passed = bool(checks["kjv_positive_control"]["met"] and checks["decoys"].get(dc.BOM, False)
                  and checks["second_reader_book_of_mormon"]["met"])  # fmt: skip
    maya_t = json.loads((dc.PUBLIC / "result.json").read_text())["controls_third_design"]["texts"]
    maya = {t: {i for i in v["items"] if i.startswith("A:")} for t, v in maya_t.items()}
    maya_items = dc_items_a()
    day = json.loads((dc.PUBLIC / "israel.json").read_text())["reading"]["texts"]
    mine = {t: set(v["items"]) for t, v in res.items() if "items" in v}
    rivals = [t for t in texts if t not in (dc.BOM, s["source_text"])]
    side = {t: {"kjv_list": res[t]["supported"], "maya": len(maya.get(t, ())) if t in maya
                else None, "day": day.get(t, {}).get("supported")}
            for t in texts}  # fmt: skip
    side[dc.BOM + "_without_quoted_chapters"] = {
        "kjv_list": len(keep),
        "maya": maya_t.get(dc.BOM + "_without_quoted_chapters", {}).get("positive_supported"),
        "day": day.get(dc.BOM + "_without_quoted_chapters", {}).get("supported"),
    }
    kjv_set = mine[s["source_text"]]
    leads = {
        "maya": round(lead(maya, maya_items, dc.BOM, rivals), 4),
        "kjv_list": round(lead(mine, sorted(lst["items"]), dc.BOM, rivals), 4),
        "best_rival_kjv_list": max(rivals, key=lambda t: len(mine[t])),
        "best_rival_maya": max(rivals, key=lambda t: len(maya[t])),
        "difference": lead_difference(maya, mine, maya_items, sorted(lst["items"]), rivals,
                                      s["bootstrap"], s["seed"]),
        "rank_kjv_list": 1 + sum(len(mine[t]) > len(mine[dc.BOM]) for t in texts),
    }  # fmt: skip
    return {"label": SIMULATED + " (reader " + s3["reader_model"] + ", second reader "
            + s3["second_reader_model"] + ")", "source": s["source_text"], "items": n,
            "shortfall": lst["shortfall"], "checks": checks, "checks_passed": passed,
            "texts": res, "side_by_side": side, "lead": leads,
            "book_share_of_kjv_supported": round(len(mine[dc.BOM] & kjv_set) / len(kjv_set), 3),
            "controls_second_reader": {t: dc.agreement(r, r2, t) for t in texts if t != dc.BOM},
            "rule": s3["rule"]}  # fmt: skip


def dc_items_a() -> list[str]:
    """The Dales' 131 positive item ids (Appendix A)."""
    rows = json.loads((dc.PUBLIC / "items.json").read_text())["items"]
    ids = [x["id"] for x in rows if x["appendix"] == "A" and x["direction"] == "positive"]
    assert len(ids) == N_MAYA, len(ids)
    return ids


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["draw-jobs", "merge-jobs", "list", "jobs", "score"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "draw-jobs":
        res = draw_jobs(cfg)
    elif a.cmd == "merge-jobs":
        res = merge_jobs(cfg)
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
