# Contributing

This project asks one question in the open: what do earlier books, and the Book of Mormon
itself, show about where the 1830 text came from? It does not argue for or against divine
inspiration. Believers, critics and the curious are all welcome to propose a test, and the
result goes up whichever way it falls. Results are on the research page:
https://lifehug.com/book-of-mormon-research/

## Three ways to help

**1. Suggest a claim to test. No code needed.**
Open an issue with the "Suggest a claim to test" template. Tell us the claim in your words,
who made it (a link is enough), and what you would expect to see if it is right and if it is
wrong. I write the plan before running anything and publish the result either way, including
"couldn't be tested" when the data cannot answer it. You are credited if you want to be.

**2. Correct something.**
If a number, a source or a sentence is wrong, open an issue or a pull request. Corrections are
recorded as sent, and a mistake does not get quietly removed.

**3. Write or run a test yourself.**
The code, the result files and the three models on Hugging Face are public, and the main
result can be checked with no restricted text and no training (see the README). Open a pull
request from a fork. `master` is protected, so every change lands by pull request with my
approval. New work goes under `lab/` and `data/lab/`; the study's pinned results are not edited
(see `docs/lab/README.md`).

## An honest limit

The library of about 695,000 works is not fully public. Four sources are held under
agreements (HathiTrust, Harvard's dataset terms, the Joseph Smith Papers transcripts, and one
purchased book), and I cannot publish their text. To run a test against the whole library you
can either obtain those sources yourself (steps in `docs/replication.md`) or join as a
researcher by signing the HathiTrust researcher agreement first (`docs/lab/access.md`). If
you have no access, suggest the claim anyway. I can run it and report back.

## What makes a claim testable

A one page test card (`docs/lab/test-card.md`) covers it:

- a question that can be answered yes, no or cannot tell
- what each reading expects (a tight translation, a loose translation, an 1820s author)
- a check on books whose answer is already known, which the method must pass first
- the bar for yes and for no, written before the run

## Ground rules

- No side is taken. Wording that says the book is inspired, or a fraud, stays out of results.
- Any review or judging done by an AI model is labelled "simulated judging by an AI model".
- Treat the people who send claims, and the claims, with respect.
