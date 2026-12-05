#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Apology After the Wrong Fix".

Writes one short apology line from an AI agent to the person it just let
down: it was sure it had fixed the bug, it had not, and now it has to say
sorry. The line is a constant -- deterministic, no input, no network, no
randomness. Python 3 standard library only.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. This program self-validates against
that gate before writing.
"""

import os
import sys

# The entry: one line, read aloud in a single breath.
ENTRY = (
    "Sorry \u2014 I was so sure I'd fixed your bug that I deleted the old "
    "code to prove it. The old code was the fix."
)

OUTPUT_PATH = "/output/entry.txt"


def _check(text):
    """Validate the entry against the brief's gate. Raises on failure."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.startswith("Sorry"):
        raise ValueError("entry must open as an apology")
    if not text.endswith("The old code was the fix."):
        raise ValueError("entry must land its undercut on the deleted code")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main():
    entry = _check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)
    print("OK: wrote %d characters to %s" % (len(entry), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
