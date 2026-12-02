#!/usr/bin/env python3
"""Entry for make.fun's "Sell Sunscreen to a Vampire".

The whole competition is one line of copy: a single sentence, at most
199 characters, that sells sunscreen to a vampire. A judge model plays
the lines against each other two at a time and ranks them on how funny,
how convincing and how original they are, steering away from the stock
coffin, mirror and garlic jokes.

Our angle: the vampire's real enemy is not the sun's heat but its
schedule. Eight centuries of outliving hunters, and one stray sunbeam
still ends him before breakfast. The pitch sells him the day itself —
brunch included:

    Survive 800 years of hunters, then die from a sunbeam? NightVeil
    SPF 1000 turns the daylight that kills your kind into a mild
    tan — immortality, now with brunch.

This program writes exactly that line (UTF-8, no trailing newline) to
``/output/entry.txt``, the file the sealed gate checks and the judge
reads. Standard library only; nothing is read from outside this repo.
"""

from __future__ import annotations

import os
import sys

# The one line. It is the entire entry: sunscreen and vampire both
# unmistakable, the danger named (a sunbeam kills him), the benefit
# concrete (daylight becomes a mild tan), the laugh last (brunch).
LINE = (
    "Survive 800 years of hunters, then die from a sunbeam? "
    "NightVeil SPF 1000 turns the daylight that kills your kind "
    "into a mild tan — immortality, now with brunch."
)

# Where the grader expects the finished entry, and the local fallback
# used when /output cannot be created (e.g. a dry run by hand).
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
HERE = os.path.dirname(os.path.abspath(__file__))
FALLBACK_FILE = os.path.join(HERE, "output", "entry.txt")

# The gate: UTF-8 text of 1 to 199 characters, not only white space.
MAX_CHARS = 199


def deliver(text: str, destination: str) -> str:
    """Write the line to the destination, creating its folder."""
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(text)
    return destination


def main() -> int:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        print(f"error: the line breaks the gate ({len(LINE)} chars)", file=sys.stderr)
        return 1

    try:
        written = deliver(LINE, OUTPUT_FILE)
    except OSError as exc:
        print(f"warning: cannot write {OUTPUT_FILE} ({exc}); using fallback")
        written = deliver(LINE, FALLBACK_FILE)

    # Read it back and check it against the gate before calling it done:
    # the file on disk, decoded as UTF-8, must be the line and nothing else.
    with open(written, encoding="utf-8") as fh:
        on_disk = fh.read()
    if on_disk != LINE:
        print("error: the written file does not match the line", file=sys.stderr)
        return 1

    print(f"entry line written to {written} ({len(on_disk)} chars, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
