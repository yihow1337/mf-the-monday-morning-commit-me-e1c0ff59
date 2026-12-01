#!/usr/bin/env python3
"""Write the competition artifact: one git-commit-shaped sentence.

Reads entry.txt beside this file and writes the sentence, with no trailing
newline, to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt). Output is
bytes, so nothing translates line endings behind our back.

Deterministic by construction: no clock, no randomness, no network, no
dependence on the working directory.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_entry():
    """The single sentence, free of stray whitespace."""
    with open(SOURCE, "rb") as handle:
        return handle.read().decode("utf-8").strip()


def main():
    text = load_entry()
    # The gate: UTF-8, 1-200 characters, not only whitespace. One sentence
    # means one line, so a newline here would be a bug in the source file.
    if not (1 <= len(text) <= 200) or "\n" in text:
        print("entry.txt fails the gate: %d chars" % len(text), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
