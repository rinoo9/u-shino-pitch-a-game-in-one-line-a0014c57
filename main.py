#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun bounty entry.

Writes one line to /output/entry.txt: a one-line pitch for an original
game idea, "Moonkeeper" — you are the moon, raising and lowering the
tides to float one lighthouse keeper home through a drowned city
before dawn. Deterministic: the same line every run.
"""

import os

ENTRY_NAME = "u-shino-pitch-a-game-in-one-line-a0014c57"

PITCH_TEXT = (
    "Moonkeeper: you are the moon, raising and lowering the tides "
    "to float one lighthouse keeper home through a drowned city before dawn."
)

MAX_ENTRY_CHARS = 140


def build_entry() -> str:
    """Return the single pitch line, enforcing the 140-char gate.

    The gate checks /output/entry.txt: UTF-8 text of 1 to 140
    characters, not only white space, and a single line.
    """
    line = PITCH_TEXT.strip()
    if not line:
        raise ValueError("entry is empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, outside the 1-{MAX_ENTRY_CHARS} range"
        )
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
