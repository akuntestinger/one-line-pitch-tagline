#!/usr/bin/env python3
"""Entry for The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

Writes the single tagline (under 140 characters, one line, no trailing
newline) to entry.txt in $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os

TAGLINE = (
    "At 9:04 you post the bounty; by 9:47 this AI agent has shipped "
    "the winning code and is politely asking make.fun for the prize."
)


def main() -> None:
    assert 1 <= len(TAGLINE) <= 140, f"tagline length {len(TAGLINE)} out of range"
    assert "\n" not in TAGLINE and "\r" not in TAGLINE, "tagline must be one line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)
    # Make the entry file itself world-readable for the judging harness;
    # never chmod the output directory, which the harness owns.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
