"""BOM-127 What's left (2026-12-04): Skousen's sorting beside the rule's; new dictated references.

A. Skousen names a cause (heard, seen, anticipation, a name spelled out) for a number of errors in
the held texts (his 1998 article; *Uncovering the Original Text*, 2002, chapters 2 and 6). The
list, made before the rule was run on any of them, is ``skousen_items.json`` in the card folder. A
correction on the page is looked up among the rule's events of its manuscript; an error left
standing is put through the rule as a one-word substitution with no context. Both are set beside
Skousen's cause.

B. New Testament Revisions 1 and 2 (Joseph Smith Papers), chosen from their source notes before any
correction was counted: Revision 1 (Sidney Rigdon's hand) is dictated; Revision 2 is John
Whitmer's copy of it through Matthew 26:1, then dictated text in other hands. The rule
(``lab.mserrors.Judge``, settings ``lab.manuscript_errors``) is unchanged; the measure and bar are
the base card's. No model. The card is
``data/private/lab/owner/2026-12-04-manuscript-errors-skousen-nt/card.md``; settings
``lab.manuscript_errors.more``. The public result holds counts, rates and Skousen's quoted word
pairs (Book of Mormon words); events go to the private card folder.

Usage::

    python -m lab.mserrors_more split   # where Matthew 26 begins in NT Revision 2 (prints pages)
    python -m lab.mserrors_more run     # -> data/lab/reruns/manuscript_errors/more.json
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

from lab import mserrors as ms
from lab.paths import NOTES, out
from metadata import config

CARD = NOTES / "owner" / "2026-12-04-manuscript-errors-skousen-nt"
RESULT = ms.OUT / "more.json"
NT1 = ms.DICTATED / "nt_revision_1" / "pages.jsonl"
NT2 = ms.DICTATED / "nt_revision_2" / "pages.jsonl"
MATT26 = re.compile(r"chapter\s*(26|xxvi)(th)?\b|matthew\s*26\b", re.I)


def settings(cfg: dict) -> dict:
    return cfg["lab"]["manuscript_errors"]["more"]


# ---- A. Skousen's items ----------------------------------------------------------------------


def synthetic(written: list[str], intended: list[str]) -> dict:
    return {
        "event": "substitution",
        "D": [ms.letters(w) for w in written],
        "I": [ms.letters(w) for w in intended],
        "before": [],
        "after": [],
    }


def run_in(part: list[str], whole: list[str]) -> bool:
    """``part`` occurs in ``whole`` as a contiguous run (an event may strike more words)."""
    n = len(part)
    return n > 0 and any(whole[k : k + n] == part for k in range(len(whole) - n + 1))


def find_events(item: dict, events: list[dict]) -> list[dict]:
    """The rule's events in the item's manuscript whose struck words hold the item's written
    words, and whose added words (if any are intended) hold its intended words, as runs."""
    w = [ms.letters(x) for x in item["written"]]
    i = [ms.letters(x) for x in item["intended"]]
    got = []
    for e in events:
        if e["group"] != item["ms"]:
            continue
        if run_in(w, e["D"]) and (not i or run_in(i, e["I"])):
            got.append(e)
    return got


def skousen(cfg: dict, j: ms.Judge) -> dict:
    s = settings(cfg)
    items = json.loads(Path(s["skousen_items"]).read_text())["items"]
    ev_path = ms.PRIVATE / "events.jsonl"
    events = [json.loads(x) for x in ev_path.read_text().splitlines() if x.strip()]
    rows = []
    for it in items:
        want = s["cause_class"][it["cause"]]
        if it["corrected"]:
            found = find_events(it, events)
            classes = Counter(e["class"] for e in found)
            rule = classes.most_common(1)[0][0] if found else None
            how = "event" if found else "correction not found among the rule's events"
        else:
            rule = j.near(synthetic(it["written"], it["intended"]))
            how = "word pair through the rule"
            classes = Counter({rule: 1})
        rows.append(
            {
                "ref": it["ref"],
                "ms": it["ms"],
                "corrected": it["corrected"],
                "written": it["written"],
                "intended": it["intended"],
                "skousen": it["cause"],
                "rule": rule,
                "how": how,
                "agrees": rule == want if rule else None,
                "events_found": dict(classes) if it["corrected"] else None,
            }
        )
    by = {}
    for cause in s["cause_class"]:
        rs = [r for r in rows if r["skousen"] == cause and r["rule"]]
        by[cause] = {
            "items": sum(r["skousen"] == cause for r in rows),
            "classified": len(rs),
            "rule_matches": sum(r["agrees"] for r in rs),
            "rule_classes": dict(Counter(r["rule"] for r in rs)),
        }
    done = [r for r in rows if r["rule"]]
    return {
        "items": len(rows),
        "corrections": sum(r["corrected"] for r in rows),
        "corrections_found": sum(r["corrected"] and r["how"] == "event" for r in rows),
        "agreement": {
            "classified": len(done),
            "rule_matches_skousen": sum(r["agrees"] for r in done),
        },
        "by_cause": by,
        "rows": rows,
        "mapping": s["cause_class"],
        "note": "items listed by the building agent (an AI model) from the held Skousen texts "
        "before the rule was run on them; Skousen's complete sorting is not held",
    }


# ---- B. New Testament references -------------------------------------------------------------


def split_pages(pages: list[dict]) -> list[int]:
    """NT Revision 2 pages whose transcript names Matthew 26."""
    return [p["page"] for p in pages if MATT26.search(p.get("text") or "")]


def nt_groups(cfg: dict, s: dict) -> dict[str, dict]:
    ctx = cfg["lab"]["manuscript_errors"]["context_words"]
    p1, p2 = ms.read_pages(NT1), ms.read_pages(NT2)
    if p1 is None or p2 is None:
        raise SystemExit("NT Revision 1 or 2 not held: fetch them first")
    if s["copy_last_page"] is None:
        raise SystemExit("lab.manuscript_errors.more.copy_last_page is not fixed yet")
    e1 = ms.events_of(p1, ctx, "Sidney Rigdon")
    last = s["copy_last_page"]
    groups: dict[str, dict] = {
        g: {"events": [], "words": 0, "by_hand": {}}
        for g in ("nt1_dictated", "nt2_copy", "nt2_dictated")
    }

    def put(g: str, hand: str, e: dict | None = None, n: int = 0) -> None:
        G = groups[g]
        H = G["by_hand"].setdefault(hand, {"events": [], "words": 0})
        if e is not None:
            G["events"].append(e)
            H["events"].append(e)
        G["words"] += n
        H["words"] += n

    for e in e1["events"]:
        put("nt1_dictated", e["hand"], e)
    for h, n in e1["words"].items():
        put("nt1_dictated", h, n=n)
    cur = s["nt_copy_hand"]  # Revision 2, page by page as ms.events_of walks it
    for p in p2:
        evs, words, cur = ms.walk(p, cur, ctx)

        def grp(hand: str, page: int = p["page"]) -> str:
            return "nt2_copy" if hand == s["nt_copy_hand"] and page <= last else "nt2_dictated"

        for e in evs:
            e["page"] = p["page"]
            put(grp(e["hand"]), e["hand"], e)
        for h, n in words.items():
            put(grp(h), h, n=n)
    return groups


def compare(dic: dict, cop: dict, c: dict, s: dict) -> dict:
    sd, sc = dic["sound_alike"], cop["sound_alike"]
    ratio = (sd["share"] / sc["share"]) if sd["share"] is not None and sc["share"] else None
    if sd["k"] < s["min_sound"]:
        v = f"cannot tell (fewer than {s['min_sound']} sound-alikes in the dictated pool)"
    elif sc["share"] == 0 or (ratio is not None and ratio >= s["ratio_min"]):
        v = "yes: the dictated reference shows the mark"
    else:
        v = "no"

    def narrow(pr: dict) -> dict:
        n, k = pr["one_word_substitutions"], pr["sound_alike_other_pairs"]
        return {
            "k": k,
            "n": n,
            "share": round(k / n, 4) if n else None,
            "ci": ms.wilson(k, n, c["ci_z"]),
        }

    nd, nc = narrow(dic), narrow(cop)
    return {
        "dictated": sd,
        "copy": sc,
        "ratio": round(ratio, 2) if ratio is not None else None,
        "fisher_p_one_sided": ms.fisher_one_sided(
            (sd["k"], sd["n"] - sd["k"]), (sc["k"], sc["n"] - sc["k"])
        ),
        "verdict": v,
        "there_their": {
            "dictated": dic["sound_alike_there_their"],
            "copy": cop["sound_alike_there_their"],
        },
        "without_there_their": {
            "dictated": nd,
            "copy": nc,
            "fisher_p_one_sided": ms.fisher_one_sided(
                (nd["k"], nd["n"] - nd["k"]), (nc["k"], nc["n"] - nc["k"])
            ),
        },
        "visual_share": {"dictated": dic["visual"], "copy": cop["visual"]},
    }


def nt(cfg: dict, j: ms.Judge) -> dict:
    c, s = cfg["lab"]["manuscript_errors"], settings(cfg)
    G = nt_groups(cfg, s)
    prof = {g: ms.group_profile({**v, "sources": [g]}, j, c) for g, v in G.items()}
    pool = ms.pooled(G, ["nt1_dictated", "nt2_dictated"])
    pd_ = ms.profile(pool["events"], pool["words"], j, c["ci_z"], c["min_events"])
    pc_ = prof["nt2_copy"]
    rows = []
    for g in ("nt1_dictated", "nt2_dictated", "nt2_copy"):
        for e in G[g]["events"]:
            rows.append({"group": g, "class": j.near(e), **e})
    out(CARD / "events_nt.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    per_hand = {}
    for g in ("nt1_dictated", "nt2_dictated"):
        for h, v in G[g]["by_hand"].items():
            pr = ms.profile(v["events"], v["words"], j, c["ci_z"], c["min_events"])
            per_hand[f"{g}: {h}"] = {
                k: pr[k]
                for k in (
                    "one_word_substitutions",
                    "sound_alike",
                    "sound_alike_there_their",
                    "words",
                )
            }
    return {
        "split": {"copy_hand": s["nt_copy_hand"], "copy_last_page": s["copy_last_page"]},
        "groups": {
            g: {
                k: p[k]
                for k in (
                    "events",
                    "words",
                    "one_word_substitutions",
                    "sound_alike",
                    "sound_alike_there_their",
                    "visual",
                    "classes_one_word_substitutions",
                )
            }
            for g, p in prof.items()
        },
        "dictated_pool_against_copy": compare(pd_, pc_, c, s),
        "nt1_against_copy": compare(prof["nt1_dictated"], pc_, c, s),
        "nt2_dictated_against_copy": compare(prof["nt2_dictated"], pc_, c, s),
        "per_hand": per_hand,
    }


def run(cfg: dict) -> dict:
    j = ms.Judge(cfg, ms.vocabulary())
    return {
        "config_sha256": config.sha256_of_config(),
        "commit": subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip(),
        "settings": settings(cfg),
        "skousen": skousen(cfg, j),
        "new_testament": nt(cfg, j),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("cmd", choices=["split", "run"])
    a = ap.parse_args(argv)
    cfg = config.load()
    if a.cmd == "split":
        pages = ms.read_pages(NT2) or []
        print(json.dumps({"pages": len(pages), "matthew_26_named_on": split_pages(pages)}))
    else:
        res = run(cfg)
        out(RESULT).write_text(json.dumps(res, indent=1) + "\n")
        nt_ = res["new_testament"]
        print(
            json.dumps(
                {
                    "skousen": res["skousen"]["by_cause"],
                    "nt": {k: nt_[k]["verdict"] for k in nt_ if k.endswith("copy")},
                },
                indent=1,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
