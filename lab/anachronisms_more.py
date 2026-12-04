"""BOM-113 follow-ups: a second reading of Roper's items by another model, and two other settings.

1. **Second reading.** BOM-113's known-answer and Roper-item questions (sonnet's) are answered
   again by ``lab.anachronisms.second_reading.model``, blind: the same prompt files, copied
   unchanged. Agreement and Cohen's kappa on the five-way code, the strict yes/no and the loose
   yes/no, over all items and over the subsets "Old World only" and the loose yeses.
2. **Other settings.** The same Roper questions with only the setting sentence and the scale
   replaced: eastern North America (BOM-137's wording, ``lab.anachronism_rules.second_setting``)
   and the Great Lakes (``lab.anachronisms.other_settings.great_lakes``). Each setting first codes
   twelve known items of its own (``KNOWN_SETTING``).

Every answer is **simulated judging by an AI model**. Card:
``data/private/lab/owner/2026-12-04-roper-second-reading/card.md``. Prompts quote the 1830 text and
stay in the card folder; public files hold ids, codes and counts.

Usage::

    python -m lab.anachronisms_more jobs    # both parts' private jobs (seconds)
    python -m lab.anachronisms_more score   # -> data/lab/setting/anachronisms/second_reading.json
                                            #    and .../other_settings.json
"""

from __future__ import annotations

import argparse
import json

from lab import anachronisms as an
from lab.dalechecklist_bibleworld import kappa
from lab.paths import LOGS, NOTES, out
from metadata import config

FOLDER = NOTES / "owner" / "2026-12-04-roper-second-reading"
SECOND_OUT = an.OUT / "second_reading.json"
SETTINGS_OUT = an.OUT / "other_settings.json"
SIMULATED = "simulated judging by an AI model"
SETTING_NAMES = ("eastern_north_america", "great_lakes")

SCALE_REGION = (
    "region_in_period = attested in the claimed region (as stated above) within the claimed "
    "period; americas_other_time_or_place = attested in the Americas, but not in that region "
    "within that period; old_world_only = attested before the end of the claimed period somewhere "
    "in the Old World, not in the Americas; not_attested = not attested anywhere before the end "
    "of the claimed period; not_applicable = not a physical thing or practice that archaeology "
    "could attest."
)
CODES_REGION = ("region_in_period", "americas_other_time_or_place", "old_world_only",
                "not_attested", "not_applicable")  # fmt: skip

# Written 2026-12-04 by the AI agent before any question (card): codes taken as uncontroversial.
_COMMON = {
    "cacao": "americas_other_time_or_place",
    "llama": "americas_other_time_or_place",
    "wheat": "old_world_only",
    "war chariot": "old_world_only",
    "silk from silkworms": "old_world_only",
    "gunpowder": "not_attested",
    "telescope": "not_attested",
    "printing press with movable type": "not_attested",
}
KNOWN_SETTING = {
    "eastern_north_america": {"native copper ornaments": "region_in_period",
                              "earthen burial mounds": "region_in_period",
                              "squash (Cucurbita pepo)": "region_in_period",
                              "domesticated sunflower": "region_in_period", **_COMMON},
    "great_lakes": {"native copper": "region_in_period",
                    "earthen burial mounds": "region_in_period",
                    "pottery": "region_in_period", "dugout canoe": "region_in_period", **_COMMON},
}  # fmt: skip


def setting_text(cfg: dict, name: str) -> str:
    if name == "eastern_north_america":
        return cfg["lab"]["anachronism_rules"]["second_setting"]["setting"]
    return cfg["lab"]["anachronisms"]["other_settings"]["great_lakes"]


def _load(p) -> list[dict]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []


def _write(stage: str, rows: list[dict]) -> dict:
    p = out(FOLDER / f"jobs_{stage}.jsonl")
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    out(FOLDER / f"answers_{stage}.jsonl").touch()
    return {"questions": len(rows)}


def swap(prompt: str, old_setting: str, new_setting: str) -> str:
    """The original prompt with only the setting sentence and the scale replaced (each once)."""
    lead = "A book claims this setting: "
    a, b = f"{lead}{old_setting}.", f"{lead}{new_setting}."
    for old in (a, an.SCALE_TEXT):
        if prompt.count(old) != 1:
            raise ValueError(f"expected one occurrence of {old[:40]!r}")
    return prompt.replace(a, b).replace(an.SCALE_TEXT, SCALE_REGION)


def jobs(cfg: dict) -> dict:
    sizes = {}
    for stage in ("known", "bom"):
        rows = _load(an.PRIVATE / f"jobs_{stage}.jsonl")
        sizes[f"second_{stage}"] = _write(f"second_{stage}", rows)
    old = cfg["lab"]["anachronisms"]["settings_claimed"]["book_of_mormon"]
    bom = _load(an.PRIVATE / "jobs_bom.jsonl")
    for name in SETTING_NAMES:
        new = setting_text(cfg, name)
        known = [
            {"id": f"known|{k}", "prompt": an._prompt(new, k, [], SCALE_REGION)}
            for k in KNOWN_SETTING[name]
        ]
        sizes[f"{name}_known"] = _write(f"{name}_known", known)
        sizes[f"{name}_bom"] = _write(f"{name}_bom", [{"id": j["id"],
                                                       "prompt": swap(j["prompt"], old, new)}
                                                      for j in bom])  # fmt: skip
    return {"label": SIMULATED + " (prepared)", "files": sizes}


def read(stage: str, codes: tuple[str, ...]) -> dict:
    ids = [j["id"] for j in _load(FOLDER / f"jobs_{stage}.jsonl")]
    got, bad = {}, {}
    for r in _load(FOLDER / f"answers_{stage}.jsonl"):
        p = an.parse_judged(r.get("reply", ""), codes)
        if p is None:
            bad[r["id"]] = r.get("reply")
        else:
            got[r["id"]] = p
    unread = sorted(set(bad) - set(got))
    if unread:
        out(LOGS / f"anachronisms_more_unparsed_{stage}.jsonl").write_text(
            "".join(json.dumps({"id": i, "reply": bad[i]}) + "\n" for i in unread))  # fmt: skip
    return {"answers": got, "open": [i for i in ids if i not in got and i not in bad],
            "unreadable": unread, "jobs": len(ids)}  # fmt: skip


def _state(rs: dict[str, dict]) -> dict | None:
    if any(r["open"] or r["unreadable"] for r in rs.values()):
        return {"refused": "answers open or unreadable; nothing scored",
                "state": {k: {"jobs": r["jobs"], "answered": len(r["answers"]),
                              "open": len(r["open"]), "unreadable": r["unreadable"]}
                          for k, r in rs.items()}}  # fmt: skip
    return None


def agree(a: dict[str, dict], b: dict[str, dict], ids: list[str], strict: str) -> dict:
    x, y = [a[i] for i in ids], [b[i] for i in ids]
    res = {"units": len(ids)}
    for key, f in (("code", lambda v: v["code"]), ("strict", lambda v: str(v["code"] == strict)),
                   ("loose", lambda v: str(v["loose"]))):  # fmt: skip
        p, q = [f(v) for v in x], [f(v) for v in y]
        res[key] = {"agree": sum(u == v for u, v in zip(p, q, strict=True)), "kappa": kappa(p, q)}
    return res


def score_second(cfg: dict) -> dict:
    a = cfg["lab"]["anachronisms"]
    s = a["second_reading"]
    strict = a["judged"]["strict_code"]
    rs = {"known": read("second_known", an.CODES), "bom": read("second_bom", an.CODES)}
    no = _state(rs)
    if no:
        return no
    first_known, first_bom = an.read_judged("known")["answers"], an.read_judged("bom")["answers"]
    kn = rs["known"]["answers"]
    hit = sum(kn[f"known|{k}"]["code"] == v for k, v in an.KNOWN_JUDGE.items())
    items, _ = an.load_list(cfg, "roper")
    second = rs["bom"]["answers"]
    ids = [f"bom|{it['id']}" for it in items]
    status = {f"bom|{it['id']}": it["roper_status"] for it in items}
    owo = [i for i in ids if first_bom[i]["code"] == "old_world_only"]
    loose = [i for i in ids if first_bom[i]["loose"]]
    subsets = {
        "all": ids,
        "first_coded_old_world_only": owo,
        "first_coded_old_world_only_roper_confirmed": [i for i in owo
                                                       if status[i] == "confirmed"],
        "first_loose_yes": loose,
        "first_loose_yes_roper_partial_or_unconfirmed": [i for i in loose if status[i]
                                                         in ("partial", "unconfirmed")],
    }  # fmt: skip
    agreement = {k: agree(first_bom, second, v, strict) for k, v in subsets.items()}
    # where the first reader's "Old World only" codes went under the second
    moved = {c: sum(second[i]["code"] == c for i in owo) for c in an.CODES}
    loose_kept = {k: sum(second[i]["loose"] for i in v) for k, v in subsets.items()
                  if k.startswith("first_loose")}  # fmt: skip
    plain = {it["id"]: second[f"bom|{it['id']}"] for it in items}
    by_status = {
        st: an.code_summary([plain[it["id"]] for it in items if it["roper_status"] == st], strict)
        for st in ("confirmed", "partial", "unconfirmed")
    }
    return {"label": SIMULATED + f" (first reader {a['judge_model']}, second {s['model']}, blind)",
            "known": {"matched": hit, "of": len(an.KNOWN_JUDGE), "bar": a["judge_bar"],
                      "passed": hit / len(an.KNOWN_JUDGE) >= a["judge_bar"]},
            "agreement": agreement,
            "kappa_read": {"good": s["kappa_good"], "soft": s["kappa_soft"]},
            "first_old_world_only_under_second": moved,
            "first_loose_yes_kept_by_second": loose_kept,
            "headline_under_second": {**an.holds(items, plain, cfg), "by_roper_status": by_status},
            "codes": {i: {"first": first_bom[i]["code"], "first_loose": first_bom[i]["loose"],
                          "second": second[i]["code"], "second_loose": second[i]["loose"]}
                      for i in ids},
            "first_known_matched": sum(first_known[f"known|{k}"]["code"] == v
                                       for k, v in an.KNOWN_JUDGE.items())}  # fmt: skip


def score_settings(cfg: dict) -> dict:
    a = cfg["lab"]["anachronisms"]
    o = a["other_settings"]
    rs = {f"{n}_{st}": read(f"{n}_{st}", CODES_REGION) for n in SETTING_NAMES
          for st in ("known", "bom")}  # fmt: skip
    no = _state(rs)
    if no:
        return no
    items, _ = an.load_list(cfg, "roper")
    strict = "region_in_period"
    own = an.read_judged("control_own")["answers"]
    meso = json.loads(an.JUDGED.read_text())["book_of_mormon"]["all_items"]
    res = {"label": SIMULATED + f" ({o['model']})", "scale": SCALE_REGION, "settings": {},
           "mesoamerica_for_reference": {"by_roper_status": {
               k: {f: v[f] for f in ("n", "strict_confirmed", "loose_confirmed")}
               for k, v in meso["by_roper_status"].items()}}}  # fmt: skip
    for n in SETTING_NAMES:
        kn = rs[f"{n}_known"]["answers"]
        hit = sum(kn[f"known|{k}"]["code"] == v for k, v in KNOWN_SETTING[n].items())
        misses = {k: kn[f"known|{k}"]["code"] for k, v in KNOWN_SETTING[n].items()
                  if kn[f"known|{k}"]["code"] != v}  # fmt: skip
        known = {"matched": hit, "of": len(KNOWN_SETTING[n]), "bar": o["known_bar"],
                 "passed": hit >= o["known_bar"], "misses": misses}  # fmt: skip
        row = {"setting": setting_text(cfg, n), "known": known}
        if known["passed"]:
            bom = {k.split("|", 1)[1]: v for k, v in rs[f"{n}_bom"]["answers"].items()}
            row["by_roper_status"] = {
                st: an.code_summary([bom[it["id"]] for it in items if it["roper_status"] == st],
                                    strict, CODES_REGION)
                for st in ("confirmed", "partial", "unconfirmed")}  # fmt: skip
            row["all"] = an.code_summary([bom[it["id"]] for it in items], strict, CODES_REGION)
            row["holds"] = {
                **an.holds(
                    items,
                    {
                        k: {
                            **v,
                            "code": "mesoamerica_in_period" if v["code"] == strict else v["code"],
                        }
                        for k, v in bom.items()
                    },
                    cfg,
                )
            }
            base = [it for it in items if it.get("thing")]
            bvals = [{**bom[it["id"]], "strict": bom[it["id"]]["code"] == strict} for it in base]
            row["countable_items"] = {
                "n": len(bvals),
                **an.code_summary(bvals, strict, CODES_REGION),
            }
            ctl = {}
            for name in o["controls_same_region"]:
                vals = [
                    {**v, "strict": v["code"] == a["judged"]["strict_code_own"]}
                    for k, v in own.items()
                    if k.split("|")[1] == name
                ]
                ctl[name] = {
                    "strict_vs_book": an.compare(vals, bvals, "strict", a["alpha"]),
                    "loose_vs_book": an.compare(vals, bvals, "loose", a["alpha"]),
                }
            row["controls_same_region_own_answers"] = ctl
            row["codes"] = {it["id"]: bom[it["id"]] for it in items}
        else:
            row["refused"] = "known-answer check below its bar: Roper's items not scored"
        res["settings"][n] = row
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["jobs", "score"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "jobs":
        print(json.dumps(jobs(cfg), indent=1))
        return 0
    rc = 0
    for name, fn, path in (("second reading", score_second, SECOND_OUT),
                           ("other settings", score_settings, SETTINGS_OUT)):  # fmt: skip
        res = fn(cfg)
        if "refused" in res:
            print(name, "refused:", json.dumps(res["state"]))
            rc = 1
            continue
        out(path).write_text(json.dumps({**res, **config.stamp()}, indent=1) + "\n")
        print(name, "->", path)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
