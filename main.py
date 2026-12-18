#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes one sentence (at most 25 words) explaining the job of an AI
agent to a grandma, to /output/entry.txt.

The line:
    Grandma, I'm a helper who lives inside the computer, answers any
    question in seconds, and never once asks what's for dinner.

Why it works: it names the job in plain words (a helper who lives
inside the computer and answers questions), leans on the kitchen-table
image every grandma knows (someone always asking what's for dinner),
and the joke lands on one read -- the one grandchild who never asks.
Deterministic: no input, no randomness, no network; the same bytes
every run.
"""

import os

LINE = (
    "Grandma, I'm a helper who lives inside the computer, "
    "answers any question in seconds, "
    "and never once asks what's for dinner."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the competition rules: /output/entry.txt must be
# UTF-8 text of 1 to 200 characters, and the line at most 25 words.
MAX_CHARS = 200
MAX_WORDS = 25


def check_line(line: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over {MAX_WORDS}")
    if line.count(".") > 1 or "?" in line or "!" in line:
        raise ValueError("entry must be a single sentence")


def main() -> None:
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: keep the artifact byte-minimal (the size
    # column is a tie-break) and byte-identical on every run.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
