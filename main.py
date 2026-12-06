#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes the revised one-liner (v07r2-b, 197 chars) to
/output/entry.txt. Deterministic: no random, no wall clock, no network,
no input besides this file. The entry text is a single sentence, one
line, 197 UTF-8 characters.
"""

from pathlib import Path

ENTRY = (
    "Line 143 names a variable definitelyNotAPassword, assigns it the "
    "production database password, and it has been sitting in this diff "
    "for 11 days, so I am writing this comment from the incident call."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
