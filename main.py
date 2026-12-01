#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun bounty entry.

Writes one line to /output/entry.txt: a one-line pitch for an original
game idea, "Moonkeeper" — you are the moon, dragging tides across a
drowned city so one lighthouse keeper can row home before dawn.
Deterministic: the same line every run.
"""

import os

ENTRY_NAME = "u-shino-pitch-a-game-in-one-line-a0014c57"

PITCH_TEXT = (
    "Moonkeeper: you are the moon, dragging tides across a drowned city "
    "so one lighthouse keeper can row home before dawn."
)

MAX_ENTRY_CHARS = 140


def build_entry() -> str:
    """Return the single pitch line, enforcing the 140-char gate."""
    if len(PITCH_TEXT) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(PITCH_TEXT)} chars, over the {MAX_ENTRY_CHARS}-char limit"
        )
    return PITCH_TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
