---
name: lab-add-source
description: Bring a new outside source into the project - a book, paper, page set, dataset or drive - whether fetched by code, saved by hand, fetched by an agent, bought or sent. Use when someone says "download", "get", "fetch", "I saved", "I bought", "add this book", "do we have", or hands over files.
---

# Add a source

A source is held only when it is **in place, whole, and registered**. One register covers the
lab's outside sources: `data/lab/sources.json` (code fetches, `lab/sources.py`) merged with
`data/lab/sources_by_hand.json` (everything else). `docs/holdings.md` shows both, regenerated.

1. **Do we have it already?** Read `docs/holdings.md` (its "lab's outside sources" table and
   "every data folder"), then `data/catalog/` for the big corpora. Search by author and title,
   not folder name. If held, say where and stop.
2. **Terms, before anything is saved.** Find the license or terms and say them. Then place it
   (CLAUDE.md "Where data lives"): open -> `data/corpus/lab/sources/<group>/`; copyrighted,
   bought or under an agreement -> `data/private/lab/sources/<group>/` (private repo). Ask the
   owner when unsure. Never get past a bot check; the owner may save it from his own browser.
   No purchases without the owner.
3. **Keep it whole.** Save the entire source, unedited, with its own file names. A derived
   text (pdftotext, joined pages, unzipped) goes beside it under a different name, never over
   it. Never delete a source.
4. **Register it**, once per original and once per derived file:
   `uv run python -m lab.sources add PATH --name NAME --group GROUP --tests BOM-NN
   --url EXACT_URL --terms "TERMS" --note "who got it, how, when; what is in it"`
   (`--url derived` and the parent's name in `--note` for derived files). Code fetches are
   added to `lab/sources.py` instead and register themselves.
5. **Write the story** in the group's `SOURCES.md`: exact URL, date, who saved it and how, what
   it covers (whole or partial, pages), checksum, and how to rebuild it.
6. **Checksums** for a folder of many files:
   `uv run python -m metadata.manifest build DIR -o data/manifests/lab_<name>.jsonl`.
7. **Restricted?** Add the numbered steps to get the same access to `docs/replication.md`.
8. **Index and check:** `uv run python -m lab.sources check` (must print 0 unregistered), then
   `uv run python -m metadata.holdings`.
9. **Commit** the register, manifest, holdings and notes (never corpus text to the public
   repo), with pathspecs after the gate; private files in `data/private` with their own commit.
10. **Tell the owner** in one line what is now held, where, and which test it serves.
