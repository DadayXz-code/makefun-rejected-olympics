#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun entry.

Writes one funny single-line sport the Olympics turned down to
``entry.txt`` inside the output directory (``$MAKEFUN_OUTPUT_DIR``,
falling back to ``/output`` per the kit contract).

The line is a fixed, hand-written one-liner: no randomness, no network,
no reads outside this file, so the output is byte-identical on every run.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
only white space. This entry is one line, well inside the limit.
"""

import os
import sys

# The entry: one line, nothing else. A parody of a real Olympic event
# name (synchronized swimming) with the twist landing on the last clause:
# the "sport" is judged on how many judges it wakes up.
ENTRY = (
    "Synchronized Snoring: duets are scored on harmony, volume, "
    "and how many judges they wake up."
)

OUTPUT_FILENAME = "entry.txt"


def output_dir():
    """Return the directory the artifact goes in.

    The grader sets MAKEFUN_OUTPUT_DIR; the kit contract also names
    /output as the artifact directory, so that is the fallback.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    """Validate the line against the gate, then write it out."""
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print("entry must be 1 to 200 characters, got %d" % len(text),
              file=sys.stderr)
        return 1

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)
    # No trailing newline: the file is exactly the entry, nothing else.
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print("%s (%d characters)" % (text, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
