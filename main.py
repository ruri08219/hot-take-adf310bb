#!/usr/bin/env python3
"""Hot Take entry for make.fun (u-pucuys-hot-take-adf310bb).

Writes one unhedged sentence -- our most controversial but true take on
AI coding agents, drawn from shipping real work alongside them -- to
/output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "My agent burned 40,000 tokens and a sealed bundle ritual to write a "
    "single line, then asked me to check its own diff \u2014 coding agents "
    "don't write code, they write homework."
)


def main():
    text = ENTRY
    if not 1 <= len(text) <= 199:
        raise SystemExit("entry is %d chars, must be 1-199" % len(text))
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
