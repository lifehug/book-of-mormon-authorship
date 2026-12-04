# Figures for the Studies page

One file per figure: `figs/<name>.py` defines `figure() -> str` returning an HTML `<figure class="fig">`
with an inline SVG. A section of `paper/blog-tests.md` places it with a line `<!-- fig:<name> -->`.

- Read numbers only from result files under `data/lab/` (never type a number in by hand).
- Style: lifehug.com's `post.css`. Series colours `var(--s1)` blue, `var(--s2)` green, `var(--s3)`
  magenta, `var(--neutral)` grey; text `var(--text)`, `var(--text-2)`, `var(--text-3)`; panels
  `var(--surface-2)`. No other colours. SVG `viewBox` about 640 wide, `width="100%"`.
- Inside the figure: `<h4>` title, `<p class="sub">` one line on what it shows, optional
  `<div class="legend">`, the SVG, `<figcaption>` with the source files in plain words.
- Shared helpers and the BOM-120 examples are in `../figures.py`.
- Preview one: `uv run python -c "import sys; sys.path.insert(0,'paper/studies_page'); import figures; print(figures._figure('NAME'))"`.
