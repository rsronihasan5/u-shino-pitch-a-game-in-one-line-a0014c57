#!/usr/bin/env python3
"""Pitch a Game in One Line — entry for make.fun competition
u-shino-pitch-a-game-in-one-line-a0014c57.

Writes one pitch line (1-140 characters) to /output/entry.txt.
Deterministic: standard library only, no network, no clock, no files
outside the repository. Two runs produce byte-identical output.
"""

import os

PITCH = (
    "Forecast: you're the weatherman, and every prediction comes true "
    "\u2014 tonight you must call rain down on your own burning house."
)


def main() -> None:
    # Self-check against the competition gate: 1-140 UTF-8 characters.
    if not 1 <= len(PITCH) <= 140:
        raise ValueError(
            f"pitch is {len(PITCH)} characters, outside the 1-140 gate"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
