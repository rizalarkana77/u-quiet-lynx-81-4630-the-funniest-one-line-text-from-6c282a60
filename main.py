#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M. — make.fun entry.

The joke is the cat's audacity in two beats: first the crime, placed with
surgical precision where the first bare foot of the morning will land, then
the performance — sitting by the food bowl looking like the wronged party.
It ends the way every 3 A.M. cat text ends: with a demand for breakfast,
hours early, phrased as if it were a reasonable question. Lowercase, dry,
and specific, like a real text rather than a meme caption.
"""

import os
from pathlib import Path

LINE = (
    "hi. threw up exactly where your first bare foot lands, "
    "then sat by my bowl looking like the victim. breakfast now?"
)


def validate(line: str) -> None:
    """Enforce the competition gate: exactly one line, 1-120 characters."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 120:
        raise ValueError(f"entry is {len(line)} characters, max is 120")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
