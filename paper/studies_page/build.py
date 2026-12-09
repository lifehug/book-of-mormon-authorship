"""Build lifehug.com/book-of-mormon-research/index.html from paper/blog-tests.md.

One accordion row per test that has run or is running. Row title = the claim tested. Simple view:
a short box from the side-by-side table and the section's "What it means" paragraph. Full view: the
section's whole write-up, rendered from the draft so numbers never drift.

Each row's id is a descriptive slug and its title a question (SLUG, SEO_TITLE below, written by the
owner on the live page, 2026-12-06); its BOM numbers link to their GitHub issues (ISSUE), and every
"BOM-NNN" in the text that has a row links to that row. A row missing any of these stops the build.
Usage::

    uv run python paper/studies_page/build.py paper/blog-tests.md \
        <lifehug.com checkout>/book-of-mormon-research/index.html
"""

import html
import json
import re
import sys
from datetime import date

from markdown_it import MarkdownIt

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
import figures  # noqa: E402

REF = re.compile(r"\[\[ref:([^\]]+)\]\]")

SRC, OUT = sys.argv[1], sys.argv[2]
md = MarkdownIt("commonmark", {"typographer": True}).enable(
    ["table", "replacements", "smartquotes"]
)
text = open(SRC, encoding="utf-8").read()

# ---- the side-by-side tables: group, then rows keyed by every BOM id in the first cell
groups, rows = [], {}
group = None
for line in text.splitlines():
    m = re.match(r"^### (\d)\. (.+)$", line)
    if m:
        group = m.group(2)
        groups.append(group)
        continue
    if group and line.startswith("| BOM-"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        ids = re.findall(r"BOM-\d+", cells[0])
        for i in ids:
            rows[i] = {
                "group": group,
                "ids": ids,
                "claim": cells[1],
                "who": cells[2],
                "before": cells[3],
                "here": cells[4],
                "status": cells[5],
            }
    if line.startswith("## Results so far"):
        group = None

# ---- the write-up sections, in draft order
body = re.sub(
    r"(?ms)^## (?!#).*?(?=^### |\Z)", "", text.split("## Results so far", 1)[1]
)  # every ### section; ## parts (TBD, how to check) dropped
sections = []
for chunk in re.split(r"(?m)^### ", body)[1:]:
    head, _, rest = chunk.partition("\n")
    ids = re.findall(r"BOM-\d+", head)
    if not ids:
        continue
    title = re.sub(r"\s*\((BOM-\d+(, )?)+\)\s*$", "", head).strip()
    sections.append({"ids": ids, "title": title, "md": rest.strip()})

# ---- hypotheses where the shared table row does not say it for this section alone
CLAIM = {
    "BOM-109": "Where ancient America, the Bible's world and the 1820s disagree, "
    "which one does the book side with?",
    "BOM-136": "Genuine ancient texts from Babylon to China, and books that claim to be older "
    "than they are, would show as many anachronisms as the book",
    "BOM-137": "Counting only things the story's own people have (not visions, quotations, "
    "figures, names or notes), the book's anachronisms fall to the level of ancient texts",
    "BOM-100": "Scoring against a scripture-voice model takes the voice out and leaves the person",
    "BOM-101": "A style encoder trained against the voice can find the person across it",
    "BOM-112": "131 details of the book match the ancient Maya (Dale and Dale)",
}
# ---- the page's name and dates (owner, 2026-12-06, when he published it under Musings)
PAGE = "https://lifehug.com/book-of-mormon-research/"
PUBLISHED = date(2026, 12, 6)


def page_title(n):
    return f"Book of Mormon Research: {n} Claims Tested Against 60,000 Pre-1830 Books"


def page_desc(n):
    return (
        f"{n} Book of Mormon claims — language, sources, chiasmus, stylometry, names, "
        "geography, and anachronisms — tested against 60,000 pre-1830 books with open code "
        "and data."
    )


# ---- each row's id (a descriptive slug) and title (a question), keyed by the row's first BOM id.
# Taken from the owner's hand edits of the live page (lifehug.com 2615e26). A new row needs one of
# each, in the same style; the build stops without them.
SLUG = {
    "BOM-120": "mosiah-priority-therefore-wherefore",
    "BOM-119": "early-modern-english-did-go",
    "BOM-102": "hebraisms-translation",
    "BOM-118": "archaic-english-before-1740",
    "BOM-132": "nephi-hebrew-parents",
    "BOM-126": "revolution-histories-bunyan-abinadi",
    "BOM-124": "new-testament-wording-before-christ",
    "BOM-103": "1820s-new-york-religious-debates",
    "BOM-123": "secret-combinations-freemasonry",
    "BOM-122": "isaiah-adam-clarke-commentary",
    "BOM-130": "2-nephi-28-universalism-sources",
    "BOM-135": "2-nephi-28-chapin-sermon",
    "BOM-128": "eat-drink-be-merry-bible-blends",
    "BOM-131": "2-nephi-28-luke-12-commentaries",
    "BOM-129": "few-stripes-universalism-debate",
    "BOM-127": "manuscript-dictation-errors",
    "BOM-121": "distinct-speaker-voices-stylometry",
    "BOM-107": "chiasmus",
    "BOM-125": "dictated-received-books",
    "BOM-106": "oral-speech-vs-writing",
    "BOM-105": "joseph-smith-revelations-vs-letters",
    "BOM-104": "books-of-moses-abraham-lectures-on-faith",
    "BOM-100": "scripture-voice-reference-model",
    "BOM-101": "cross-genre-style-encoder",
    "BOM-114": "alma-11-weights-measures",
    "BOM-108": "book-of-mormon-names",
    "BOM-110": "great-lakes-palmyra-place-names",
    "BOM-115": "warfare-fortifications",
    "BOM-111": "animals-plants-metals-anachronisms",
    "BOM-116": "mesoamerica-heartland-geography",
    "BOM-112": "ancient-maya-parallels-dale",
    "BOM-113": "roper-confirmed-anachronisms",
    "BOM-109": "ancient-america-vs-bible-vs-1820s",
    "BOM-117": "uto-aztecan-hebrew-egyptian",
    "BOM-134": "zero-anachronisms-ancient-texts",
    "BOM-136": "ancient-texts-pseudepigrapha-anachronisms",
    "BOM-137": "in-story-anachronisms-translation-words",
    "BOM-80": "older-books-1800s-newspapers-sources",
}

SEO_TITLE = {
    "BOM-120": "Mosiah priority: do “therefore” and “wherefore” switch in dictation order?",
    "BOM-119": "Early Modern English: is the Book of Mormon’s “did go” grammar 1500s English?",
    "BOM-102": "Hebraisms: does the Book of Mormon read like a Hebrew translation?",
    "BOM-118": "Archaic English: had 64 Book of Mormon words and phrases died out before 1740?",
    "BOM-132": "Could words like “parents” stand in Nephi’s Hebrew?",
    "BOM-126": (
        "Do Book of Mormon phrases come from Revolutionary War histories or Bunyan’s "
        "<em>Pilgrim’s Progress</em>?"
    ),
    "BOM-124": (
        "Why does New Testament wording appear in the Book of Mormon centuries before Christ?"
    ),
    "BOM-103": "Does the Book of Mormon answer the religious debates of 1820s New York?",
    "BOM-123": "Did “secret combinations” mean Freemasonry in 1830?",
    "BOM-122": "Do Book of Mormon Isaiah changes follow Adam Clarke’s Bible commentary?",
    "BOM-130": (
        "Does 2 Nephi 28 draw on <em>Scripture Inquiry</em> (1828) and 1800s Universalist sermons?"
    ),
    "BOM-135": "Does 2 Nephi 28 follow the outline of Stephen Chapin’s 1809 farewell sermon?",
    "BOM-128": "Are Bible blends like “eat, drink, and be merry, for tomorrow we die” 1820s idiom?",
    "BOM-131": "Does 2 Nephi 28 read Luke 12 the way Matthew Henry and Adam Clarke did?",
    "BOM-129": (
        "Are “a few stripes” and other New Testament phrases used in their 1820s "
        "Universalist sense?"
    ),
    "BOM-127": "Original manuscript errors: are they errors of dictation and hearing?",
    "BOM-121": (
        "Stylometry: do Book of Mormon speakers have more distinct voices than a "
        "novelist’s characters?"
    ),
    "BOM-107": "Does the Book of Mormon have deliberate chiasmus?",
    "BOM-125": "Is the Book of Mormon unlike other dictated or “received” books?",
    "BOM-106": "Oral composition: does the text carry the marks of speech rather than writing?",
    "BOM-105": "Do Joseph Smith’s revelations and letters look like two different writers?",
    "BOM-104": (
        "Do the Books of Moses and Abraham share the voice, and did Sidney Rigdon write "
        "the <em>Lectures on Faith</em>?"
    ),
    "BOM-100": (
        "Does scoring against a scripture-voice model strip out the voice and leave the author?"
    ),
    "BOM-101": "Can a style encoder trained to ignore genre find the author across voices?",
    "BOM-114": "Do the weights and measures in Alma 11 match ancient systems?",
    "BOM-108": "Are Book of Mormon names Hebrew, Egyptian, or invented?",
    "BOM-110": "Do Book of Mormon place names come from towns near Palmyra and the Great Lakes?",
    "BOM-115": "Is Book of Mormon warfare ancient, or 1820s mound-builder forts?",
    "BOM-111": "Do Book of Mormon animals, plants, and metals fit ancient America?",
    "BOM-116": "Does Book of Mormon geography fit Mesoamerica or the Great Lakes (Heartland)?",
    "BOM-112": "Do 131 details of the Book of Mormon match the ancient Maya (Dale and Dale)?",
    "BOM-113": "Are 174 of 226 claimed Book of Mormon anachronisms now confirmed?",
    "BOM-109": (
        "Where ancient America, the Bible’s world, and the 1820s disagree, which does the "
        "book side with?"
    ),
    "BOM-117": "Do Uto-Aztecan languages carry Hebrew and Egyptian loanwords?",
    "BOM-134": "Would a genuine ancient text really have zero anachronisms?",
    "BOM-136": (
        "Do genuine ancient texts and pseudepigrapha show as many anachronisms as the "
        "Book of Mormon?"
    ),
    "BOM-137": (
        "Counting only in-story things (not visions, quotes, or figures), do Book of "
        "Mormon anachronisms drop to ancient levels?"
    ),
    "BOM-80": "Is a Book of Mormon source hiding in pre-1780 books or 1800-1830 newspapers?",
}

# ---- each BOM id's GitHub issue number (the lab log the row header links to)
ISSUE = {
    "BOM-120": 131,
    "BOM-119": 130,
    "BOM-102": 113,
    "BOM-118": 129,
    "BOM-132": 144,
    "BOM-126": 137,
    "BOM-124": 135,
    "BOM-103": 114,
    "BOM-123": 134,
    "BOM-122": 133,
    "BOM-130": 142,
    "BOM-135": 147,
    "BOM-128": 140,
    "BOM-131": 143,
    "BOM-129": 141,
    "BOM-127": 138,
    "BOM-121": 132,
    "BOM-107": 118,
    "BOM-125": 136,
    "BOM-106": 117,
    "BOM-105": 116,
    "BOM-99": 110,
    "BOM-104": 115,
    "BOM-100": 111,
    "BOM-101": 112,
    "BOM-114": 125,
    "BOM-108": 119,
    "BOM-110": 121,
    "BOM-115": 126,
    "BOM-111": 122,
    "BOM-116": 127,
    "BOM-112": 123,
    "BOM-113": 124,
    "BOM-109": 120,
    "BOM-117": 128,
    "BOM-134": 146,
    "BOM-136": 148,
    "BOM-137": 149,
    "BOM-80": 91,
    "BOM-82": 93,
    "BOM-83": 94,
    "BOM-85": 96,
}

# ---- outcome labels (the editor's reading of each section; to be checked by the owner)
NOT_TESTABLE = {"BOM-103", "BOM-109", "BOM-116", "BOM-131", "BOM-128"}
PARTLY = {"BOM-102"}
RUNNING: dict[str, str] = {"BOM-108": "Running"}
NEW = {
    "BOM-109"
}  # shares a table row with BOM-112 (Dale and Dale), but is this project's own design


def label(ids):
    for i in ids:
        if i in RUNNING:
            return RUNNING[i], "run"
    if any(i in NOT_TESTABLE for i in ids):
        return "Couldn't be tested", "nt"
    if any(i in PARTLY for i in ids):
        return "Partly answered", "pa"
    return "Answered", "ok"


def kind(who, ids):
    """Rerun of a published claim, a reader's claim, or a new question of this project."""
    w = who.lower()
    if "reader" in w:
        return "A reader's claim", "rd"
    if not w or "this project" in w or "the owner" in w or "owner met" in w:
        return "New question", "nq"
    return "Published claim, rerun", "pc"


def inline(s):
    return md.renderInline(s)


def para(md_text, starts):
    """The paragraph that opens with one of ``starts`` (bold lead), without the lead."""
    for p in re.split(r"\n\s*\n", md_text):
        p1 = " ".join(p.split())
        for st in starts:
            if p1.startswith(st):
                return p1[len(st) :].strip()
    return ""


def sentences(s, n):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z*\"'(])", s)
    return " ".join(parts[:n])


REPO = "https://github.com/lifehug/book-of-mormon-authorship/blob/master/"
ROOT = __import__("pathlib").Path(__file__).resolve().parents[2]


def _link(m):
    """``data/...`` or ``lab/x.py`` in a code span becomes a link to that file on GitHub; a
    ``python -m lab.x`` command links to its module. Private paths (data/private) stay plain."""
    code = m.group(1)
    raw = html.unescape(code)
    mod = re.match(r"(?:python -m )?(lab|eval|sweep|metadata)\.(\w+)", raw)
    path = raw.strip().rstrip("/") if not mod else f"{mod.group(1)}/{mod.group(2)}.py"
    path = path.split(" ")[0]
    if path.startswith("data/private") or not (ROOT / path).exists():
        return m.group(0)
    return f'<a href="{REPO}{path}"><code>{code}</code></a>'


TREE = "https://github.com/lifehug/book-of-mormon-authorship/blob/"


def _git(*args):
    import subprocess

    return subprocess.run(["git", *args], capture_output=True, text=True, cwd=ROOT).stdout.strip()


def _ref_meta(path: str) -> dict:
    """Where a result file came from: the commit that last wrote it, its date, and the code that
    wrote it (the module named in the run guide's row for that file)."""
    sha, date = (_git("log", "-1", "--format=%H %as", "--", path).split() + ["", ""])[:2]
    code = None
    guide = (ROOT / "eval/README.md").read_text(encoding="utf-8")
    for row in guide.splitlines():
        if row.startswith("|") and path in row:
            m = re.search(r"python -m ((?:lab|eval|sweep)\.\w+)", row)
            if m:
                code = m.group(1).replace(".", "/") + ".py"
                break
    return {"sha": sha, "date": date, "code": code}


def refs(md_text: str, sec_id: str) -> tuple[str, str]:
    """``[[ref:path]]`` markers become numbered superscripts; returns (text, references list)."""
    order: list[str] = []

    def num(m):
        path = m.group(1).strip()
        if path not in order:
            order.append(path)
        k = order.index(path) + 1
        return f'<sup class="ref"><a href="#{sec_id}-r{k}">{k}</a></sup>'

    text = REF.sub(num, md_text)
    if not order:
        return text, ""
    items = []
    for k, path in enumerate(order, 1):
        meta = _ref_meta(path)
        name = path.rsplit("/", 1)[-1]
        at = meta["sha"] or "master"
        bits = [f'<a href="{TREE}{at}/{path}">{html.escape(name)}</a>']
        if meta["code"]:
            bits.append(f'code: <a href="{TREE}{at}/{meta["code"]}">{meta["code"]}</a>')
        if meta["sha"]:
            bits.append(f"run {meta['date']}, commit {meta['sha'][:7]}")
        items.append(f'<li id="{sec_id}-r{k}">' + " &middot; ".join(bits) + "</li>")
    return text, '<ol class="refs">' + "".join(items) + "</ol>"


def full_html(md_text, sec_id=""):
    md_text, reflist = refs(md_text, sec_id)
    h = md.render(md_text) + reflist
    h = re.sub(r"<table>", '<div class="tablewrap"><table>', h)
    h = h.replace("</table>", "</table></div>")
    h = re.sub(r"<h3>", "<h4>", h).replace("</h3>", "</h4>")
    h = re.sub(r"<code>([^<]+)</code>", _link, h)
    return xlink(figures.place(h))


# ---- every row needs its slug and title, and every id its issue; stop loudly otherwise
missing = [
    f"{s['ids'][0]}: {what}"
    for s in sections
    for what, d in (("SLUG", SLUG), ("SEO_TITLE", SEO_TITLE))
    if s["ids"][0] not in d
] + [f"{i}: ISSUE" for s in sections for i in s["ids"] if i not in ISSUE]
if missing:
    sys.exit(
        "build.py: rows lacking an entry (add one in the same style as the others):\n  "
        + "\n  ".join(missing)
    )
ROW = {i: SLUG[s["ids"][0]] for s in sections for i in s["ids"]}  # any BOM id -> its row's slug


def xlink(h):
    """Each "BOM-NNN" in text that has a row links to it: not in a tag, an existing link or a
    figure's SVG (captions do link), as the owner did on the live page."""
    out, depth = [], {"a": 0, "svg": 0}
    for part in re.split(r"(<[^>]*>)", h):
        if part.startswith("<"):
            for t in depth:
                if re.match(rf"<{t}[\s>]", part):
                    depth[t] += 1
                elif part.startswith(f"</{t}>"):
                    depth[t] -= 1
        elif not any(depth.values()):
            part = re.sub(
                r"\bBOM-\d+\b",
                lambda m: (
                    f'<a href="#{ROW[m.group(0)]}">{m.group(0)}</a>'
                    if m.group(0) in ROW
                    else m.group(0)
                ),
                part,
            )
        out.append(part)
    return "".join(out)


def issue_link(i):
    return (
        f'<a href="https://github.com/lifehug/book-of-mormon-authorship/issues/{ISSUE[i]}" '
        f'target="_blank" rel="noopener" title="Open {i} lab log on GitHub">{i}</a>'
    )


def plain_title(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h))


items = []
for s in sections:
    key = next((i for i in s["ids"] if i in rows), None)
    r = rows.get(key, {})
    claim = CLAIM.get(s["ids"][0]) or r.get("claim") or s["title"]
    lab, cls = label(s["ids"])
    left = re.search(r"\*\*What's left\.?\*\*\s*(Nothing|None)\b", s["md"]) is None
    if "**What's left" in s["md"] and left and cls != "run":
        lab, cls = "Not done", "nd"
    means = para(s["md"], ["**What it means, and what it doesn't.**", "**What it means.**"])
    status = re.sub(r"\*\*", "", r.get("status", "")).strip()
    kd, kcls = ("New question", "nq") if s["ids"][0] in NEW else kind(r.get("who", ""), s["ids"])
    items.append(
        {
            "s": s,
            "r": r,
            "group": r.get("group", "Other"),
            "claim": claim,
            "kind": kd,
            "kcls": kcls,
            "lab": lab,
            "cls": cls,
            "means": sentences(REF.sub("", means), 3),
            "status": status,
        }
    )

order = {g: k for k, g in enumerate(groups)}
items.sort(key=lambda x: order.get(x["group"], 99))

n = len(items)
cnt = {c: sum(1 for x in items if x["cls"] == c) for c in ("ok", "pa", "nt", "run", "nd")}
if cnt["run"] or cnt["nd"]:  # the owner's tiles (2026-12-06) have no Running or Not-done count
    print(f"note: {cnt['run']} running and {cnt['nd']} not-done rows are in no tile")
kc = {c: sum(1 for x in items if x["kcls"] == c) for c in ("pc", "rd", "nq")}

out = []
cur = None
for x in items:
    if x["group"] != cur:
        if cur is not None:
            out.append("</div>")
        cur = x["group"]
        out.append(f'<h2>{html.escape(cur)}</h2>\n<div class="acc">')
    r, s = x["r"], x["s"]
    ids = ", ".join(issue_link(i) for i in s["ids"])
    slug = SLUG[s["ids"][0]]
    found = inline(x["status"]) if x["status"] not in ("Done", "") else ""
    pairs = [
        ("The claim", inline(x["claim"])),
        ("Who made it", inline(r.get("who", ""))),
        ("Tested before against", inline(r.get("before", ""))),
        ("What I compared it with", inline(r.get("here", ""))),
        ("What I found", found),
        ("What it means", inline(x["means"])),
    ]
    figs = re.findall(r"<!-- fig:\w+ -->", s["md"])
    simple = ['<div class="eli5box">', *(xlink(figures.place(f)) for f in figs), "<dl>"]
    simple += [f'<div class="r"><dt>{dt}</dt><dd>{xlink(dd)}</dd></div>' for dt, dd in pairs if dd]
    simple.append("</dl></div>")
    out.append(
        f'<details class="t" data-kind="{x["kcls"]}" data-out="{x["cls"]}" '
        f'id="{slug}" data-bom="{" ".join(i.lower() for i in s["ids"])}">'
        f'<summary><h3 class="h">{SEO_TITLE[s["ids"][0]]}</h3>'
        f'<span class="meta"><span class="kind {x["kcls"]}">{x["kind"]}</span>'
        f'<span class="lab {x["cls"]}">{x["lab"]}</span>'
        f'<span class="id">{ids}</span></span></summary>\n'
        f'<div class="body">\n<p class="sec">{inline(s["title"])}</p>\n'
        + "".join(simple)
        + f'\n<div class="full">\n{full_html(s["md"], s["ids"][0].lower())}\n</div>'
        + "\n</div></details>"
    )
out.append("</div>")


def plain(t):
    return re.sub(r"[*_`]", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t))


# the source text's last commit date when it is tracked here, else the build day
MODIFIED = _git("log", "-1", "--format=%as", "--", SRC) or date.today().isoformat()

ld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Article",
            "headline": page_title(n),
            "author": {
                "@type": "Person",
                "@id": "https://lifehug.com/#dave",
                "name": "Dave Taylor",
                "url": "https://lifehug.com/",
            },
            "url": PAGE,
            "description": page_desc(n),
            "mainEntityOfPage": PAGE,
            "image": PAGE + "preview.png",
            "datePublished": PUBLISHED.isoformat(),
            "dateModified": MODIFIED,
        },
        {
            "@type": "ItemList",
            "name": "Book of Mormon research tests",
            "numberOfItems": len(items),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": k + 1,
                    "url": PAGE + "#" + SLUG[x["s"]["ids"][0]],
                    "name": plain_title(SEO_TITLE[x["s"]["ids"][0]]),
                    "description": plain(
                        " ".join(
                            t
                            for t in (
                                x["kind"] + ".",
                                x["lab"] + ".",
                                x["status"] if x["status"] != "Done" else "",
                                x["means"],
                            )
                            if t
                        )
                    )[:600],
                }
                for k, x in enumerate(items)
            ],
        },
    ],
}
ldjson = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
page = open(__file__.replace("build.py", "shell.html"), encoding="utf-8").read()
page = (
    page.replace("{{TITLE}}", page_title(n))
    .replace("{{DESC}}", page_desc(n))
    .replace("{{PUBLISHED}}", PUBLISHED.isoformat())
    .replace("{{PUBLISHED_LONG}}", f"{PUBLISHED.day} {PUBLISHED:%B %Y}")
    .replace("{{N}}", str(n))
    .replace("{{OK}}", str(cnt["ok"]))
    .replace("{{PA}}", str(cnt["pa"]))
    .replace("{{NT}}", str(cnt["nt"]))
    .replace("{{PC}}", str(kc["pc"]))
    .replace("{{RD}}", str(kc["rd"]))
    .replace("{{NQ}}", str(kc["nq"]))
    .replace("{{BODY}}", "\n".join(out))
    .replace("{{LD}}", ldjson)
)
assert "{{" not in page, "unfilled placeholder in shell.html"
open(OUT, "w", encoding="utf-8").write(page)
print(f"{n} tests -> {OUT}  ({cnt})")
