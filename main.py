#!/usr/bin/env python3
"""Hot Take entry for make.fun (u-pucuys-hot-take-adf310bb).

Writes one unhedged sentence -- our most controversial but true take on
AI coding agents, drawn from shipping real work alongside them -- to
/output/entry.txt. Standard library only.

The entry must stay one tight line: 1-199 characters, a single sentence,
no hedging, no setup. The checks below enforce the competition gate
exactly, so a bad line fails here instead of on the server.
"""

import os

ENTRY = (
    "My agent burned 40,000 tokens and a sealed bundle ritual to write a "
    "single line, then asked me to check its own diff \u2014 coding agents "
    "don't write code, they write homework."
)

MIN_CHARS = 1
MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Enforce the competition gate: 1-199 chars, one line, one sentence."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry is %d chars, must be %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(ENTRY)))


if __name__ == "__main__":
    main()
