# The Book of Mormon Studies page

The public page, **live since 2026-12-06 at https://lifehug.com/book-of-mormon-research/**
(renamed from book-of-mormon-studies when the owner posted it): one accordion row per test, with a
simple view and a full view. It is built from this repo and lives in the lifehug.com repo.

## Where everything is

| What | Where |
| --- | --- |
| The source text, one `### ` section per test | `paper/blog-tests.md` (the only file to edit for wording) |
| The page template | `paper/studies_page/shell.html` |
| The builder | `paper/studies_page/build.py` |
| Figures, one file each | `paper/studies_page/figs/<name>.py` (rules in `figs/README.md`); BOM-120 figures in `figures.py` |
| Agent drafts of a section | `paper/studies_page/drafts/BOM-NNN.md`, spliced in with `splice.py` |
| The built page | lifehug.com repo, branch `main`, file `book-of-mormon-research/index.html` (live). Rebuild into that path; changes to the live page go on a new branch and PR, merged only by the owner. Never hand-edit the built page: a rebuild overwrites it. Change `build.py` or `shell.html` instead (the owner's 2026-12-06 edits were ported into them on 2026-12-09, checked by rebuilding the text of 13b28c03: byte-identical to the live page once BOM-108's later Running label and the modified date are set as they were then). |
| The first pull request | https://github.com/lifehug/lifehug.com/pull/4, merged by the owner 2026-12-06. Never merged by the AI; publishing is the owner's call. |

## Build it

```
git clone https://github.com/lifehug/book-of-mormon-authorship   # or pull
git clone https://github.com/lifehug/lifehug.com && (cd lifehug.com && git checkout main)
cd book-of-mormon-authorship && uv sync
uv run python paper/studies_page/build.py paper/blog-tests.md ../lifehug.com/book-of-mormon-research/index.html
```

It prints the count of tests per label. The figures read result files under `data/lab/`, which
are in this repo, so the build needs no private data. To put a draft in place of its section:
`uv run python paper/studies_page/splice.py BOM-NNN`. That replaces the section by its heading and
turns any "Commands:" lines into reference markers.

## How the builder decides things

- **Row label.** "Couldn't be tested" for ids in `NOT_TESTABLE`. "Partly" for ids in `PARTLY`.
  "Not done" for any section containing `**What's left` that isn't followed by "Nothing" or "None".
  "Running" for ids in `RUNNING`. Otherwise done. All of these are in `build.py`. The owner's tiles
  count tests run, answered, couldn't be tested and partly answered; Running and Not-done rows are
  in no tile and have no filter (the build prints a note when there are any).
- **Row title and address (SEO).** Each row's heading is a question in the owner's words
  (`SEO_TITLE`) and its `id` a descriptive slug (`SLUG`), so a link reads
  `book-of-mormon-research/#chiasmus`. Both are keyed by the row's first BOM id, taken from the
  owner's hand edits of the live page (lifehug.com 2615e26, 2026-12-06). The row also carries
  `data-bom="bom-NNN ..."` (every id in the section), so an old `#bom-123` link still opens it.
  **A new row needs a slug and a title in the same style, and every id an `ISSUE` number; the
  build stops and names what is missing.** The claim (`CLAIM` and the side-by-side tables at the
  top of `blog-tests.md`) is still shown in the row's simple box.
- **Issue links.** The BOM numbers in a row header link to that test's GitHub issue (its lab log),
  from `ISSUE`; clicking one does not toggle the row.
- **Cross-links.** Any "BOM-NNN" in a row's text (simple box, write-up, figure captions) that has
  a row of its own links to it as `#slug`. Text inside a figure's drawing (SVG) stays plain.
- **Page head.** Title, description, Open Graph and schema.org data name the page "Book of Mormon
  Research" at https://lifehug.com/book-of-mormon-research/, with the test count filled in from the
  rows; published 2026-12-06 (`PUBLISHED`), modified on the source text's last commit date.
- **Reference notes.** `[[ref:data/lab/.../result.json]]` after a sentence becomes a superscript
  number. Each section gets a list linking the result file and the code that wrote it (from its
  `eval/README.md` row), on GitHub, at the commit that last wrote the result, with that date.
- **Figures.** A line `<!-- fig:<name> -->` in a section places `figs/<name>.py`.
- **SEO.** All text is in the HTML (closed rows included), with schema.org data.

## The owner's rules for the writing (from 2026-11 and 2026-12)

1. **A public final product, not a work log.** The reader is the world. Write in plain, short
   sentences, first person. No "my first attempt", no excuses, no "I haven't bought X yet".
   Corrections of earlier numbers belong in git and the issues, not in the text. If a step can be
   done with data already held, do it rather than explain why it wasn't.
2. **Write for both audiences.** Latter-day Saints read the book as an ancient record, literally
   translated (tightly or loosely). Others read it as written in the 1820s. Each section says what
   each reading expects, what the result separates, and what it leaves open. Take no side, and
   keep any language about divine inspiration out.
3. **Tell each test as a story:** the claim and who made it; their method, reproduced first; our
   design; the known-answer check; what failed, why, and what changed; the result; what it means
   and what it doesn't. Wrong turns stay in, told as design decisions.
4. **Show things side by side.** Use matched short quotes or a table with one row per text. Use
   a visual wherever one helps, and only numbers from result files.
5. **Tables.** Every cell in a column takes the same form, every cell is filled from the result
   or marked "not published", and the units are stated above the table.
6. **Reference notes, not command blocks.** Point to the result and code with `[[ref:]]`; never
   print run instructions in the public text.
7. **"What's left" means not done.** It marks a loose end that blocks calling the test finished.
   A later, finished test is pointed to with "**Next.**". A limit of the method goes in "what it
   doesn't show".
8. **Purchases and rented GPU** go under "**Later phase.**", but only if they could change the
   verdict (owner, 2026-12-05). Otherwise drop them without mention. Where a further test is worth
   recording without blocking the test, use "**What could be tested further.**" (BOM-116 is the
   example). It doesn't mark the row Not done.
9. **Simulated review and judging.** Every model reading is labelled "simulated judging by an AI
   model". Where a second model stands in for a person's check, the text says so plainly.
10. **Private texts.** Harvard Institutional Books text, Joseph Smith Papers transcripts and
    bought or copyrighted books are never quoted beyond a short fair-use phrase. Result files hold
    numbers and ids only.

## State on 2026-12-05

37 tests on the page: 31 done, 1 partly done (BOM-102), 5 couldn't be tested, 0 not done. Still
running: BOM-101 (full-size encoder on a rented H100; its section changes when scored) and BOM-108
(waiting on the Trismegistos Egyptian names, about 2026-12-19). The current state is always in
`docs/next.md`, "Where things stand", and on the open GitHub issues.
