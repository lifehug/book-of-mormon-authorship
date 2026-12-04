"""BOM-105: the wider set (15,000 words a voice), each writer's gap between voices on three
measures."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path


def _gaps_module():
    """The BOM-105 gaps figure (its panel drawing is reused), loaded by path."""
    spec = importlib.util.spec_from_file_location(
        "figs_bom105_gaps", Path(__file__).parent / "bom105_gaps.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


WIDE = Path("data/lab/two_voices/result_wide.json")
NAMES = {
    "joseph_smith": "Joseph Smith",
    "joanna_southcott": "Joanna Southcott",
    "anna_trapnel": "Anna Trapnel",
    "richard_snowden": "Richard Snowden",
    "elias_smith": "Elias Smith",
    "ellen_white": "Ellen White",
    "andrew_jackson_davis": "A. J. Davis",
    "william_blake": "William Blake",
}


def figure() -> str:
    g = _gaps_module()
    r = json.loads(WIDE.read_text())
    keys = [k for k in NAMES if k in r["writers"]]
    panels = [
        (r["function_words"]["gaps"]["per_writer"], "Common words"),
        (r["encoders"]["bom30"]["gaps"]["per_writer"], "First encoder"),
        (r["encoders"]["v2"]["gaps"]["per_writer"], "Second encoder"),
    ]
    g.WRITERS = [(k, NAMES[k]) for k in keys]
    lab_w, gap, top, rh = 120, 16, 34, 24
    pw = (640 - lab_w - 2 * gap - 6) / 3
    h = top + rh * len(keys) + 40
    out = [
        f'<svg viewBox="0 0 640 {h}" width="100%" role="img" aria-label="Each of eight '
        "writers' gap between their scripture voice and their ordinary voice, on three "
        'measures; 1.0 means as far apart as two different people">'
    ]
    for k, key in enumerate(keys):
        y = top + k * rh + rh / 2
        weight = ' font-weight="700"' if key == "joseph_smith" else ""
        out.append(
            f'<text x="{lab_w - 8}" y="{y + 4:.1f}" text-anchor="end"{weight}>{NAMES[key]}</text>'
        )
    for i, (gaps, title) in enumerate(panels):
        out += g._panel(gaps, lab_w + i * (pw + gap), pw, top, rh, title)
    out.append(
        f'<text x="{640 - 4}" y="{h - 4}" text-anchor="end" font-size="11" '
        'fill="var(--text-3)">gap between the two voices (dashed line: two different people)'
        "</text></svg>"
    )
    return (
        '<figure class="fig"><h4>The wider set: eight writers with 15,000 words in each voice'
        "</h4>"
        '<p class="sub">Each dot is one writer: how far their scripture voice sits from their '
        "ordinary voice, measured against the distance between two different writers.</p>"
        '<div class="legend"><span><i style="background:var(--s3)"></i>Joseph Smith</span>'
        '<span><i style="background:var(--s1)"></i>the other seven writers</span></div>'
        + "".join(out)
        + "<figcaption>At 1.0 a writer's two voices are as far apart as two strangers. Lines "
        "are 95% ranges from resampling the passages. Ellen White's and A. J. Davis's ordinary "
        "voices are extended from their autobiographies. From the wider-set result file "
        "(data/lab/two_voices/result_wide.json).</figcaption></figure>"
    )
