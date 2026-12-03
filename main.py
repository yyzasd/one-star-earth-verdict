#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict (v2).

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

The entry must satisfy the competition gate:
  * UTF-8 text, 1 to 250 characters, not only whitespace
  * at most two sentences

Standard library only. Deterministic: the same bytes on every run.
"""

import os
import re
import sys

ENTRY = (
    "The rooms require you to switch yourself off for eight hours every "
    "night just to function, and the complimentary breakfast is bitter "
    "bean water served in silence. "
    "One star; I checked out early and have filed a complaint with "
    "the galaxy."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 250
MAX_SENTENCES = 2


def sentence_count(text):
    """Count sentences: non-empty segments split on terminal punctuation."""
    parts = [p for p in re.split(r"[.!?]+", text) if p.strip()]
    return len(parts)


def validate(text):
    """Check the entry against the competition gate. Returns a list of errors."""
    errors = []
    if not text or not text.strip():
        errors.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        errors.append(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    n = sentence_count(text)
    if n > MAX_SENTENCES:
        errors.append("entry has %d sentences, over the %d limit" % (n, MAX_SENTENCES))
    return errors


def main():
    errors = validate(ENTRY)
    if errors:
        for error in errors:
            print("ERROR: %s" % error, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    print("wrote %s (%d chars, %d sentences)" % (OUTPUT_PATH, len(ENTRY), sentence_count(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
