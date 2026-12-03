#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict (v3).

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Fresh angle for v3 (v1 complained about the air being set on fire,
v2 about the hotel rooms and breakfast): the lawn. Every dwelling
keeps a rectangle of grass nobody eats, watered and trimmed to stay
exactly the right shade of inedible green -- a traveller's-eye
grievance, deadpan, with a verdict a real review site would publish.

The entry must satisfy the competition gate:
  * UTF-8 text, 1 to 250 characters, not only whitespace
  * at most two sentences

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable (default /output). Nothing is written inside the repository:
the grading sandbox is read-only and a repo-local output/ write
fails server-side.

Standard library only. Deterministic: the same bytes on every run.
"""

import os
import re
import sys

ENTRY = (
    "Every dwelling tends a rectangle of grass nobody eats, watering "
    "it daily and trimming it weekly to keep it the correct shade of "
    "inedible green. "
    "One star; I have seen more purpose in a parking orbit, and the "
    "orbit never asked me to rake it."
)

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

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(output_path, 0o644)

    print(
        "wrote %s (%d chars, %d sentences)"
        % (output_path, len(ENTRY), sentence_count(ENTRY))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
