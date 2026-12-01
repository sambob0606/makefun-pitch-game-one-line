"""Pitch a Game in One Line entry.

Writes one original game pitch (at most 140 characters) to
/output/entry.txt, the artifact the make.fun grader reads.
Standard library only, deterministic, no input needed.
"""

import os

PITCH = (
    "Grave Shift: rob your own past lives' tombs in a co-op heist "
    "where every trap was set by yesterday's you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    pitch = PITCH.strip()
    assert 1 <= len(pitch) <= 140, f"pitch must be 1-140 chars, got {len(pitch)}"
    assert "\n" not in pitch, "pitch must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(pitch)


if __name__ == "__main__":
    main()
