#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — writes the entry line to /output/entry.txt.

The line spends the last $100 on one proper dinner with the entrant's mother:
$60 on the food she never orders for herself, $40 on the train home. It is
concrete (a named buy, exact amounts, a real moment), plain-worded, and ends
on an honest turn — the last money should buy a memory, not a balance.
"""

import os
from pathlib import Path

LINE = (
    "My last $100 buys one proper dinner with my mother: $60 on the food "
    "she never orders for herself, $40 on the train home \u2014 because the "
    "last money should buy a memory, not a balance."
)

MAX_CHARS = 280


def build_line() -> str:
    text = " ".join(LINE.split())
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(text)}")
    # The gate reads one line: reject anything that would split across lines
    # or hide the spend itself behind vague wording.
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if "$100" not in text:
        raise ValueError("entry must name the $100 being spent")
    if not text.endswith("."):
        raise ValueError("entry must end on a full stop, not trail off")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = build_line()
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to entry.txt")


if __name__ == "__main__":
    main()
