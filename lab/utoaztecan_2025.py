"""BOM-117: Stubbs's 2025 book, *Changes in Languages from Nephi to Now* (3rd ed., PDF).

The card, written first, is ``data/private/lab/owner/2026-12-05-stubbs-2025/card.md``; settings
are ``lab.utoaztecan.stubbs2025`` in the config. The book is copyrighted and held privately: the
public result keeps set numbers, flags and counts, never his forms or wording. No Book of Mormon
text is read.

1. His current sound table (Appendix F) against the 2015 Appendix A, cell by cell, with the same
   parser every earlier BOM-117 result used.
2. His own showcase (the numbered examples of chapters 5-7, each tied to a 2015 set number),
   checked his way: the step-1 rule check and rival count (``lab.utoaztecan``).
3. A permutation: the showcase's Near Eastern forms shuffled against its Uto-Aztecan forms within
   each strand; how often shuffled partners still follow his table.
4. Revisions: does each example keep the forms of the 2015 set of the same number?

Usage::

    python -m lab.utoaztecan_2025 run   # all four -> data/lab/setting/uto_aztecan/stubbs2025.json
"""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.stats import fisher_exact

from lab import utoaztecan as ua
from lab.paths import NOTES, out
from metadata import config

BOOK_TXT = NOTES / "sources" / "stubbs" / "stubbs2025_changes_in_languages_3rd.txt"
PRIV = NOTES / "owner" / "2026-12-05-stubbs-2025"
RESULT = ua.OUT / "stubbs2025.json"

_EX = re.compile(r"^\s*(\d{1,3})\((\d{1,4})[a-z]?\)\s*(.*)$")
_SECTION = re.compile(r"^(\d\.\d) ")
_LABELS = {
    "hebrew", "aramaic", "arabic", "semitic", "sem", "syriac", "egyptian", "eg", "coptic",
    "proto-semitic", "old", "canaanite", "phoenician", "akkadian", "ugaritic", "unattested",
    "semitic-p", "semitic-kw", "lehi", "mulek", "christian", "palestinian", "samaritan",
    "sem/hebrew", "semitic/hebrew", "hebrew/semitic", "aramaic/syriac", "f.", "pl:", "pl",
    "demotic", "late", "middle", "biblical", "eg(h)", "egyptian(h)",
    "participle", "construct", "impfv", "pfv", "plural", "sg", "sg.", "infinitive",
}  # fmt: skip


def book_lines(path: Path = BOOK_TXT) -> list[str]:
    return path.read_text(encoding="utf-8").replace("\f", "").split("\n")


# ---------------------------------------------------------------------------------------------
# 1. The table


def table_2025(lines: list[str]) -> dict:
    """Appendix F parsed by the 2015 parser (its heading renamed, its end marked)."""
    i = ua._find(lines, r"^APPENDIX F: Sound Correspondences")
    j = ua._find(lines, r"Appendix G", i)
    block = ["APPENDIX A: Sound Correspondences"] + lines[i + 1 : j] + ["APPENDIX B"]
    return ua.parse_table(block)


def compare_tables(a: dict, b: dict) -> dict:
    cells_a = {(s, r): v for s, col in a.items() for r, v in col.items()}
    cells_b = {(s, r): v for s, col in b.items() for r, v in col.items()}
    keys = set(cells_a) | set(cells_b)
    differ = sorted(f"{s}:{r}" for s, r in keys if cells_a.get((s, r)) != cells_b.get((s, r)))
    return {
        "cells_2015": len(cells_a),
        "cells_2025": len(cells_b),
        "cells_differing": differ,
        "identical": not differ,
    }


def stated_totals(lines: list[str]) -> dict:
    """His own totals, as numbers (no wording kept)."""
    text = " ".join(lines)
    sets = re.search(r"exhibiting (\d{3,4}) sets", text)
    egypt = re.search(r"less than 25% of the (\d{3})\+", text)
    return {
        "sets_in_2023_edition": int(sets.group(1)) if sets else None,
        "egyptian_in_2023_edition_at_least": int(egypt.group(1)) if egypt else None,
    }


# ---------------------------------------------------------------------------------------------
# 2. The showcase


def examples(lines: list[str]) -> list[dict]:
    """Numbered examples of chapters 5-7: {n, set, section, ne_part, ua_part} (first per set)."""
    start = ua._find(lines, r"^\s*Chapter Five\s*$")
    end = ua._find(lines, r"^\s*Chapter Eight\s*$", start)
    found, section, seen = [], None, set()
    i = start
    while i < end:
        line = lines[i]
        sec = _SECTION.match(line)
        if sec:
            section = sec.group(1)
        m = _EX.match(line)
        if m:
            body = m.group(3)
            if ">" not in body and i + 1 < end and lines[i + 1].strip().startswith(">"):
                body += " " + lines[i + 1].strip()
                i += 1
            num = int(m.group(2))
            if num not in seen and ">" in body:
                seen.add(num)
                ne, _, rest = body.partition(">")
                found.append(
                    {"n": int(m.group(1)), "set": num, "section": section, "ne_part": ne,
                     "ua_part": rest}
                )  # fmt: skip
            elif num not in seen:
                seen.add(num)
                found.append(
                    {"n": int(m.group(1)), "set": num, "section": section, "ne_part": body,
                     "ua_part": ""}
                )  # fmt: skip
        i += 1
    return found


_GLOSS = re.compile(r"[‘'](.+?)[’']")


def ne_form(part: str) -> str:
    """The first form token after any language label, before the first gloss quote."""
    head = re.split(r"[‘]", part)[0]
    head = head.replace(";", " ").replace(",", " ")
    for w in head.split():
        if w.lower().strip("()") in _LABELS or w in ("/", "=", "-", "+"):
            continue
        if any(c.isalpha() or c in "’ʕђ" for c in w):
            return w
    return ""


def gloss(part: str) -> str:
    m = _GLOSS.search(part)
    return m.group(1) if m else ""


def _norm(s: str) -> str:
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-zʕђ’ŋïčšṣṭ]", "", s.lower().replace("'", "’"))


def score_example(ex: dict, ctx: dict) -> dict:
    """One example his way: strand, readable, rule check, meaning level, rival counts, revisions."""
    h, table, sets, index = ctx["h"], ctx["table"], ctx["sets"], ctx["index"]
    s15 = sets.get(ex["set"])
    strand = ctx["section_strands"].get(ex["section"] or "")
    if strand is None and s15 is not None:
        strand = ua.set_stratum(s15, index.get(ex["set"], [{}])[0])
    column = table.get(strand or "", {})
    ne = ne_form(ex["ne_part"])
    uaf = ua._ua_form(re.split(r"[‘]", ex["ua_part"])[0]) if ex["ua_part"] else ""
    ne_gloss, ua_gloss = gloss(ex["ne_part"]), gloss(ex["ua_part"])
    ne_syms = ua.ne_symbols(ne)
    rows = [ua.table_row(c, column) for c in ne_syms][: h["max_positions"]]
    ua_syms = ua.ua_symbols(uaf)
    rec = {
        "n": ex["n"], "set": ex["set"], "section": ex["section"], "stratum": strand,
        "ne": ne, "ne_gloss": ne_gloss, "ua": uaf, "ua_gloss": ua_gloss,
        "ne_rows": rows, "ua_symbols": ua_syms, "in_2015": s15 is not None,
    }  # fmt: skip
    if s15 is not None:
        body = _norm(" ".join(s15["lines"]))
        rec["ua_form_in_2015"] = bool(_norm(uaf)) and _norm(uaf) in body
        ne15 = index.get(ex["set"], [{}])[0].get("ne") or ""
        rec["ne_skeleton_as_2015"] = bool(ne_syms) and (
            ne_syms[:3] == ua.ne_symbols(ne15)[:3] or _norm(ne) in body
        )
    readable = bool(strand and column and rows and ua_syms and ne_gloss and ua_gloss)
    readable = readable and None not in rows
    rec["machine_readable"] = readable
    if not readable:
        return rec
    rec["obeys_table"] = ua.obeys(rows, ua_syms, column)
    rec["obeys_first"] = ua.obeys(rows[:1], ua_syms, column)
    rec["obeys_final_loss"] = ua.obeys(rows, ua_syms, column, final_loss=True)
    level = ua.closeness(ne_gloss, ua_gloss, ctx["keyed"], ctx["links"])
    rec["meaning_level"] = level
    source = "cdo" if strand == "e" else "oshl"
    counts = ua.alternatives(
        rows, ua_syms, column, level, ua_gloss, ctx["lex"][source], ctx["keyed"], ctx["links"]
    )
    rec["alternatives_lexicon"] = source
    rec["alternatives_sound"] = counts["sound"]
    rec["alternatives"] = counts["both"]
    return rec


def permutation(records: list[dict], table: dict, shuffles: int, seed: int) -> dict:
    """Shuffle Near Eastern rows against Uto-Aztecan forms within each strand."""
    rng = np.random.default_rng(seed)
    readable = [r for r in records if r["machine_readable"]]
    res = {}
    total_real, total_null = 0, np.zeros(shuffles, dtype=int)
    for strand in sorted({r["stratum"] for r in readable}):
        rs = [r for r in readable if r["stratum"] == strand]
        col = table[strand]
        m = len(rs)
        ok = np.zeros((m, m), dtype=bool)  # ok[i, j]: NE of i -> UA of j follows his table
        for i, a in enumerate(rs):
            for j, b in enumerate(rs):
                ok[i, j] = ua.obeys(a["ne_rows"], b["ua_symbols"], col)
        real = int(ok.diagonal().sum())
        null = np.array([ok[np.arange(m), rng.permutation(m)].sum() for _ in range(shuffles)])
        total_real += real
        total_null += null
        res[strand] = {
            "sets": m,
            "real": real,
            "shuffled_mean": round(float(null.mean()), 2),
            "all_pairs_rate": round(float(ok.mean()), 4),
            "p": float((null >= real).sum() + 1) / (shuffles + 1),
        }
    res["all"] = {
        "sets": len(readable),
        "real": total_real,
        "shuffled_mean": round(float(total_null.mean()), 2),
        "p": float((total_null >= total_real).sum() + 1) / (shuffles + 1),
        "shuffles": shuffles,
    }
    return res


def _med(xs: list[int]):
    xs = sorted(xs)
    return xs[len(xs) // 2] if xs else None


def summary(records: list[dict], sample: dict) -> dict:
    readable = [r for r in records if r["machine_readable"]]
    obey = sum(r["obeys_table"] for r in readable)
    s_obey, s_n = sample["obey_table_all_positions"], sample["machine_readable"]
    _, p = fisher_exact([[obey, len(readable) - obey], [s_obey, s_n - s_obey]])
    by = {}
    for strand in sorted({r["stratum"] or "none" for r in records}):
        rs = [r for r in records if (r["stratum"] or "none") == strand]
        rd = [r for r in rs if r["machine_readable"]]
        by[strand] = {
            "examples": len(rs),
            "machine_readable": len(rd),
            "obey_table_all_positions": sum(r["obeys_table"] for r in rd),
            "obey_table_first_consonant": sum(r["obeys_first"] for r in rd),
            "alternatives_median": _med([r["alternatives"] for r in rd]),
            "alternatives_sound_only_median": _med([r["alternatives_sound"] for r in rd]),
        }
    in15 = [r for r in records if r["in_2015"]]
    return {
        "examples": len(records),
        "set_numbers_max": max(r["set"] for r in records),
        "set_numbers_in_2015_copy": len(in15),
        "by_stratum": by,
        "machine_readable": len(readable),
        "obey_table_all_positions": obey,
        "obey_table_first_consonant": sum(r["obeys_first"] for r in readable),
        "obey_table_final_loss_allowed": sum(r["obeys_final_loss"] for r in readable),
        "meaning_levels": dict(Counter(r["meaning_level"] for r in readable)),
        "alternatives_median": _med([r["alternatives"] for r in readable]),
        "alternatives_sound_only_median": _med([r["alternatives_sound"] for r in readable]),
        "sets_with_no_alternative": sum(r["alternatives"] == 0 for r in readable),
        "sets_with_10_or_more": sum(r["alternatives"] >= 10 for r in readable),
        "random_2015_sample": {
            "machine_readable": s_n,
            "obey_table_all_positions": s_obey,
            "obey_table_first_consonant": sample["obey_table_first_consonant"],
            "alternatives_median": sample["alternatives_median"],
            "alternatives_sound_only_median": sample["alternatives_sound_only_median"],
        },
        "fisher_p_all_positions_vs_sample": round(float(p), 4),
        "revisions": {
            "ua_form_in_2015_set": sum(bool(r.get("ua_form_in_2015")) for r in in15),
            "ne_skeleton_as_2015": sum(bool(r.get("ne_skeleton_as_2015")) for r in in15),
            "both_as_2015": sum(
                bool(r.get("ua_form_in_2015")) and bool(r.get("ne_skeleton_as_2015")) for r in in15
            ),
            "of": len(in15),
        },
        "per_example": [
            {
                k: r.get(k)
                for k in (
                    "n",
                    "set",
                    "section",
                    "stratum",
                    "machine_readable",
                    "obeys_table",
                    "obeys_first",
                    "obeys_final_loss",
                    "meaning_level",
                    "alternatives_lexicon",
                    "alternatives_sound",
                    "alternatives",
                    "ua_form_in_2015",
                    "ne_skeleton_as_2015",
                )
            }
            for r in records
        ],  # fmt: skip
    }


def run(cfg: dict) -> dict:
    u = cfg["lab"]["utoaztecan"]
    h, s25 = u["his_way"], u["stubbs2025"]
    lines15, lines25 = ua.stubbs_text(), book_lines()
    t15, t25 = ua.parse_table(lines15), table_2025(lines25)
    keyed, links = ua.clics_graph(h["clics_min_families"])
    ctx = {
        "h": h,
        "table": t25,
        "sets": ua.parse_sets(lines15),
        "index": ua.appendix_b(lines15),
        "section_strands": s25["section_strands"],
        "keyed": keyed,
        "links": links,
        "lex": {"oshl": ua.strong_entries(), "cdo": ua.coptic_entries()},
    }
    records = [score_example(ex, ctx) for ex in examples(lines25)]
    out(PRIV / "showcase.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8"
    )
    sample = json.loads((ua.OUT / "his_way.json").read_text(encoding="utf-8"))
    res = {
        "table": compare_tables(t15, t25),
        "stated_totals": stated_totals(lines25),
        "showcase": summary(records, sample),
        "permutation": permutation(records, t25, u["shuffles"], u["seed"]),
        "card": "data/private/lab/owner/2026-12-05-stubbs-2025/card.md",
    }
    return ua._stamp(res)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m lab.utoaztecan_2025", description=__doc__)
    ap.add_argument("command", choices=["run"])
    ap.parse_args(argv)
    res = run(config.load())
    out(RESULT).write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    brief = {k: v for k, v in res["showcase"].items() if k != "per_example"}
    print(json.dumps({"table": res["table"], "showcase": brief, "permutation": res["permutation"]},
                     indent=1))  # fmt: skip
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
