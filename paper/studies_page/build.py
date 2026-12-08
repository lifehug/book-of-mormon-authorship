"""Build lifehug.com/book-of-mormon-studies/index.html from paper/blog-tests.md (draft, local only).

One accordion row per test that has run or is running. Row title = the claim tested. Simple view:
a short box from the side-by-side table and the section's "What it means" paragraph. Full view: the
section's whole write-up, rendered from the draft so numbers never drift.
Usage::

    uv run python paper/studies_page/build.py paper/blog-tests.md \
        <lifehug.com checkout>/book-of-mormon-studies/index.html
"""

import html
import json
import re
import sys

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
    return figures.place(h)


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
    ids = ", ".join(s["ids"])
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
    simple = ['<div class="eli5box">', *(figures.place(f) for f in figs), "<dl>"]
    simple += [f'<div class="r"><dt>{dt}</dt><dd>{dd}</dd></div>' for dt, dd in pairs if dd]
    simple.append("</dl></div>")
    out.append(
        f'<details class="t" data-kind="{x["kcls"]}" data-out="{x["cls"]}" '
        f'id="{s["ids"][0].lower()}">'
        f'<summary><h3 class="h">{inline(x["claim"])}</h3>'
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


ld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Article",
            "headline": "Book of Mormon Studies",
            "author": {"@type": "Person", "name": "Dave Taylor"},
            "url": "https://lifehug.com/book-of-mormon-studies/",
            "description": "Every test run on the Book of Mormon arguments, old and new: "
            "the claim, what it was compared with, and what came out.",
        },
        {
            "@type": "ItemList",
            "name": "Tests of Book of Mormon claims",
            "numberOfItems": len(items),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": k + 1,
                    "url": "https://lifehug.com/book-of-mormon-studies/#"
                    + x["s"]["ids"][0].lower(),
                    "name": plain(x["claim"]),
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
    page.replace("{{N}}", str(n))
    .replace("{{OK}}", str(cnt["ok"]))
    .replace("{{PA}}", str(cnt["pa"]))
    .replace("{{NT}}", str(cnt["nt"]))
    .replace("{{RUN}}", str(cnt["run"]))
    .replace("{{ND}}", str(cnt["nd"]))
    .replace("{{PC}}", str(kc["pc"]))
    .replace("{{RD}}", str(kc["rd"]))
    .replace("{{NQ}}", str(kc["nq"]))
    .replace("{{BODY}}", "\n".join(out))
    .replace("{{LD}}", ldjson)
)
open(OUT, "w", encoding="utf-8").write(page)
print(f"{n} tests -> {OUT}  ({cnt})")
