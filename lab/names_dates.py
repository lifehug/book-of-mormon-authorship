"""BOM-108 addendum (2026-12-09): the dates behind the name lists, for the timeline figure.

The Studies page's BOM-108 timeline shows when each name list's people lived beside the Book of
Mormon's own story dates. Every date in it comes from here:

- Hebrew inscription names (DAHPN, the list ``hebrew_inscr``): each name's attestations carry the
  dictionary's own date ("8. Jh.", "Ende 7. Jh.", "ca. 600 v. Chr."); counted per century BC.
- Late Period Egyptian names (Trismegistos People, the ``late`` command's wide list): the same
  persons that list keeps (Egypt or Nubia, dated wholly in its window), counted per century of
  their TM dates, on the same ids as the result file it sits beside.
- Nibley's Egyptian pairs: Piye from his Trismegistos record (``Pai-anch (Piye)``, TM person
  87037); Herihor, who is not in the Trismegistos records fetched, from the Thesaurus Linguae
  Aegyptiae Late Egyptian sentence naming him, with TLA's date for that text.
- Fixed dates, each with its source: the Middle Kingdom list's span (PNM's own scope, 11th to
  17th Dynasties, in years from Shaw's standard chronology), the King James Bible, the 1820s, and
  the Book of Mormon's story dates as the 1830 text states them (checked in the text here).

The output holds dates, counts and short labels only.
"""

from __future__ import annotations

import json
import re
from collections import Counter

from lab import names as nm
from lab import names_late as nl

JH = re.compile(r"(\d{1,2})\.(?!\s*(?:Hälfte|Viertel))")
YEAR_BC = re.compile(r"(\d{3,4})(?:\s*[-–]\s*(\d{3,4}))?\s*v\.\s*Chr")

# Fixed dates. Each carries the source it is read from.
FIXED = {
    "middle_kingdom": {
        "from_bc": 2055,
        "to_bc": 1550,
        "label": "Middle Kingdom and Second Intermediate Period (11th to 17th Dynasties)",
        "source": "PNM's scope, its dating thesaurus entry 43823 '11th - 17th Dyn.'; years from "
        "I. Shaw (ed.), The Oxford History of Ancient Egypt (2000), chronology: Middle Kingdom "
        "2055-1650 BC, Second Intermediate Period 1650-1550 BC",
    },
    "kjv": {"year_ad": 1611, "label": "King James Bible", "source": "first printed 1611"},
    "eighteen_twenties": {
        "from_ad": 1820,
        "to_ad": 1830,
        "label": "the 1820s; the Book of Mormon printed 1830",
        "source": "title page of the 1830 edition (data/bom/1830)",
    },
}
# The book's own story dates: (key, year, BC or AD, label, the 1830 wording that states it).
STORY = (
    (
        "lehi_leaves",
        600,
        "BC",
        "Lehi leaves Jerusalem, 600 years before Christ",
        "six hundred years from the time that my father left Jerusalem",
    ),
    (
        "record_sealed",
        420,
        "AD",
        "Moroni seals the record, more than 420 years after Christ",
        "more than four hundred and twenty years has passed away, since the sign was given",
    ),
)


def dahpn_centuries() -> dict:
    """Names in DAHPN's epigraphic list with an attestation dated in each century BC."""
    entries = json.loads((nm.N / "dahpn_epigraphic.json").read_text())
    per: Counter = Counter()
    dated = 0
    for e in entries:
        text = re.sub(r"<[^>]+>", "", e.get("distribution", ""))
        cents: set[int] = set()
        for chunk in text.split("(")[1:]:
            head = re.split(r"[,)]", chunk, maxsplit=1)[0]
            if "Jh" in head and "n. Chr" not in head:
                cents |= {int(c) for c in JH.findall(head) if 1 <= int(c) <= 15}
            for a, b in YEAR_BC.findall(head):
                for y in (a, b):
                    if y:
                        cents.add((int(y) - 1) // 100 + 1)
        if cents:
            dated += 1
        per.update(cents)
    return {
        "names": len(entries),
        "names_dated": dated,
        "names_per_century_bc": {str(c): per[c] for c in sorted(per)},
        "rule": "a name counts once in each century BC in which DAHPN dates one of its "
        "attestations ('8. Jh.', 'Ende 7. Jh.', 'ca. 600 v. Chr.'); undated ones are left out",
    }


def tm_centuries(cfg: dict, max_id: int | None) -> dict:
    """Persons of the Late Period list's wide window, per century BC of their TM dates."""
    w = cfg["lab"]["names"]["late_period"]
    lo, hi = w["centuries_bc_wide"]
    parts = nl.finished_parts(max_id=max_id)
    keep: dict[int, set[int]] = {}
    piye = None
    for pid, person in nl.read_people(parts):
        dates = [d["value"] for d in person.get(nl.DATE, [])]
        if pid == 87037:
            piye = {
                "tm_person_id": pid,
                "name": person[nl.PERSON_NAME][0]["value"],
                "tm_date": " ".join(dates),
                "centuries_bc": sorted(int(c) for _, c in nl.CENTURY.findall(" ".join(dates))),
            }
        hit = nl.select([(pid, person)], [lo, hi], w)
        if hit:
            keep[pid] = {int(c) for _, c in nl.CENTURY.findall(" ".join(dates))}
    per = Counter(c for cs in keep.values() for c in cs)
    return {
        "window_bc_centuries": [lo, hi],
        "ids_covered": len(parts) * nl.PART,
        "persons": len(keep),
        "persons_per_century_bc": {str(c): per[c] for c in sorted(per)},
        "piye": piye,
        "rule": "persons the late command keeps for its wide list (before classical names are "
        "dropped), each counted once in every century BC of its TM date",
    }


def herihor() -> dict:
    """Herihor's date from the TLA Late Egyptian sentence that names him."""
    got = []
    for line in (nm.N / "tla_late_egyptian.jsonl").read_text().splitlines():
        row = json.loads(line)
        if re.search(r"herihor", row.get("translation", ""), re.I):
            got.append((int(row["dateNotBefore"]), int(row["dateNotAfter"])))
    lo = min(a for a, _ in got)
    return {
        "tla_sentences": len(got),
        "date_not_before": lo,
        "date_not_after": max(b for _, b in got),
        "century_bc": (-lo - 1) // 100 + 1,
        "source": "Thesaurus Linguae Aegyptiae, Late Egyptian sentences "
        "(names/tla_late_egyptian.jsonl), the sentence naming Herihor; its earliest date",
    }


def story() -> list[dict]:
    """The book's own dates, each checked against the 1830 text's wording."""
    text = re.sub(
        r"\s+",
        " ",
        " ".join(json.loads(x).get("text", "") for x in nm.EDITION.read_text().splitlines()),
    )
    out = []
    for key, year, era, label, words in STORY:
        if words not in text:
            raise ValueError(f"not in the 1830 text: {words!r}")
        out.append({"key": key, "year": year, "era": era, "label": label, "words": words})
    return out


def run(cfg: dict) -> dict:
    final = nm.OUT / "late_period.json"
    late = json.loads(
        (final if final.exists() else nm.OUT / "late_period_provisional.json").read_text()
    )
    max_id = late["coverage"]["ids_covered"]
    return {
        "hebrew_inscriptions": dahpn_centuries(),
        "late_period": tm_centuries(cfg, max_id),
        "herihor": herihor(),
        "fixed": FIXED,
        "story": story(),
        "jaredites": "the book gives the Jaredites no date",
    }
