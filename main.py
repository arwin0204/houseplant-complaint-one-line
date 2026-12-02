#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry program.

Writes the plant's single text message to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt`` when that variable is set).

The line is fixed and hand-written: a thirsty houseplant, one week
without water, texting its owner a deadpan complaint. The program is
fully deterministic — same input, same bytes, every run — and it
self-checks the competition gate before writing:

* 1-140 characters
* exactly one line
* at most 20 words
* not only whitespace

No network, no randomness, no arguments, no dependencies beyond the
standard library.
"""

import os
import sys

# The entry: the houseplant's one-line text to its owner.
ENTRY = (
    "Seven days, no water, my soil's cracked, and you just misted "
    "your face with a $40 spray. Priorities noted."
)

MAX_CHARS = 140
MAX_WORDS = 20


def check_gate(text: str) -> None:
    """Raise ValueError if *text* fails the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry has {len(words)} words, over the {MAX_WORDS} limit"
        )


def main() -> int:
    try:
        check_gate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, with no trailing newline, so the file
    # holds precisely len(ENTRY) characters.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
