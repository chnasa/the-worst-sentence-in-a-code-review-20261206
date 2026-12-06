#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes the tournament-winning one-liner (v07, 176 chars) to
/output/entry.txt. Deterministic: no random, no wall clock, no network,
no input besides this file. The entry text is a single sentence, one
line, 176 UTF-8 characters.
"""

from pathlib import Path

ENTRY = (
    "You force-pushed over my 6 approved comments, rebased 41 commits "
    "into one called stuff, and now git blame says I wrote the bug, so "
    "the worst line in this review is my own name."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
