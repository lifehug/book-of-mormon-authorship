"""Replace sections of paper/blog-tests.md with their rewritten drafts.

Each draft ``paper/studies_page/drafts/BOM-NNN.md`` starts with the section's own ``### ``
heading line, exactly as in the draft file; the section runs to the next ``### `` heading.

Usage: uv run python paper/studies_page/splice.py BOM-119 [BOM-104 ...]
"""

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


def main() -> None:
    text = DRAFT.read_text(encoding="utf-8")
    for name in sys.argv[1:]:
        text = splice(text, (DIR / f"{name}.md").read_text(encoding="utf-8"))
        print(f"spliced {name}")
    DRAFT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
