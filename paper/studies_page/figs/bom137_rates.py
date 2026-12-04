"""BOM-137: before and after. Top, every anachronism (BOM-134 and BOM-136); bottom, only the
things the story's own people have (BOM-137). Same 30 texts, same passages, same axis."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

USE = Path("data/lab/setting/anachronism_use/result.json")


def _swarm():
    """The dot plot of bom136_rates, so both figures draw the groups the same way."""
    path = Path(__file__).parent / "bom136_rates.py"
    spec = importlib.util.spec_from_file_location("figs_bom136_rates", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def figure() -> str:
    m = _swarm()
    before, groups = m.load()
    after = {n: t["per_10k"]["things"] for n, t in json.loads(USE.read_text())["texts"].items()}
    label = {"pope_iliad", "pistis_sophia_mead_1921", "ossian_macpherson", "book_of_mormon",
             "jubilees_charles_1917"}  # fmt: skip
    top, h1 = m.panel(before, groups, "Before: every anachronism (BOM-134, BOM-136)", 0, label)
    bot, h2 = m.panel(after, groups, "After: only things the people have (BOM-137)", h1 + 14,
                      label - {"pistis_sophia_mead_1921"})  # fmt: skip
    b0, b1 = before["book_of_mormon"], after["book_of_mormon"]
    ps = [n for n, g in groups.items() if g == "pseudepigraphon"]
    p0, p1 = max(before[n] for n in ps if n != "pistis_sophia_mead_1921"), max(after[n] for n in ps)
    return (
        '<figure class="fig"><h4>Take out visions, quotations, figures, names and notes</h4>'
        '<p class="sub">The same 30 texts and passages, counted twice. Hover a dot for its name.'
        "</p>"
        '<div class="legend"><span><i style="background:var(--s2)"></i>genuine ancient</span>'
        '<span><i style="background:var(--s1)"></i>pseudepigrapha</span>'
        '<span><i style="background:var(--neutral)"></i>known fakes</span>'
        '<span><i style="background:var(--s3)"></i>the book</span></div>'
        f'<svg viewBox="0 0 640 {h1 + h2 + 20:.0f}" width="100%" role="img" aria-label="Two dot '
        "plots on one scale: anachronisms per 10,000 words counting everything, and counting only "
        f'things the people have">{top}{bot}</svg>'
        f"<figcaption>The book goes from {b0:.1f} to {b1:.1f}. The pseudepigrapha other than "
        f"Pistis Sophia go from as high as {p0:.1f} to at most {p1:.1f}. The hollow dot is The "
        "Late War, a novel set in its own time. For genuine texts, things include translators' "
        "words, such as Pope's &#8220;steel&#8221; for Homer's bronze. One AI model coded "
        "every item (simulated judging). Sources: "
        "data/lab/setting/ancient_anachronisms/result.json, "
        "ancient_anachronisms_wave2/result.json and anachronism_use/result.json.</figcaption>"
        "</figure>"
    )
