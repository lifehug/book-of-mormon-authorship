"""Replace sections of paper/blog-tests.md with their rewritten drafts.

Each draft ``paper/studies_page/drafts/BOM-NNN.md`` starts with the section's own ``### ``
heading line, exactly as in the draft file; the section runs to the next ``### `` heading.

Usage: uv run python paper/studies_page/splice.py BOM-119 [BOM-104 ...]
"""

import re
import sys
from pathlib import Path

DRAFT = Path("paper/blog-tests.md")
DIR = Path(__file__).parent / "drafts"


def splice(text: str, new: str) -> str:
    head = new.split("\n", 1)[0]
    if not head.startswith("### ") or text.count(head + "\n") != 1:
        raise SystemExit(f"heading not found exactly once: {head!r}")
    a = text.index(head + "\n")
    b = text.find("\n### ", a + len(head))
    end = len(text) if b < 0 else b + 1
    return text[:a] + new.rstrip() + "\n\n" + text[end:]


GUIDE = Path("eval/README.md")


def _outputs(cmd: str) -> list[str]:
    """Result files a run-guide command writes (data/lab/... paths in its row's output cell)."""
    paths = []
    for row in GUIDE.read_text(encoding="utf-8").splitlines():
        cells = row.split("|")
        if len(cells) > 4 and cmd in cells[1]:
            paths += re.findall(r"(data/lab/[\w./-]+\.json)", cells[-3] if len(cells) > 5 else row)
    return paths


def commands_to_refs(new: str) -> str:
    """Turn a closing ``Commands:`` paragraph into reference markers on the result paragraph."""
    paras = re.split(r"\n\s*\n", new.strip())
    keep, paths = [], []
    for p in paras:
        if p.lstrip().startswith("Commands:"):
            paths += re.findall(r"(data/lab/[\w./-]+\.json)", p)
            for cmd in re.findall(r"python -m ([\w.]+(?: [\w-]+)?)", p):
                paths += _outputs("python -m " + cmd)
            if not paths:
                mod = re.search(r"python -m ([\w.]+)", p)
                if mod:
                    paths += _outputs("python -m " + mod.group(1))
        else:
            keep.append(p)
    for fig in re.findall(r"<!-- fig:(\w+) -->", new):
        src = Path(__file__).parent / "figs" / f"{fig}.py"
        if src.exists():
            code = src.read_text(encoding="utf-8")
            paths += re.findall(r"(data/lab/[\w./-]+\.json)", code)
            for base, name in re.findall(
                r'Path\("(data/lab/[\w./-]+)"\)\s*/\s*"([\w.-]+\.json)"', code
            ):
                paths.append(f"{base}/{name}")
    paths = [x for x in dict.fromkeys(paths) if Path(x).exists() and "[[ref:" + x not in new]
    if paths:
        marks = "".join(f"[[ref:{x}]]" for x in paths)
        at = next((i for i, p in enumerate(keep) if p.startswith("**The result")), None)
        if at is None:
            at = next(
                (i for i, p in enumerate(keep) if p.startswith("**What it means")), len(keep) - 1
            )
        keep[at] = keep[at].rstrip() + marks
    return "\n\n".join(keep)


def main() -> None:
    text = DRAFT.read_text(encoding="utf-8")
    for name in sys.argv[1:]:
        new = commands_to_refs((DIR / f"{name}.md").read_text(encoding="utf-8"))
        text = splice(text, new)
        print(f"spliced {name}")
    DRAFT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
