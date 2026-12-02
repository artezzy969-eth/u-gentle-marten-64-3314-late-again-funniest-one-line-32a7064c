#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single one-line excuse for being late to work to entry.txt.
Stdlib only, no network, fully deterministic.
"""

import os
from pathlib import Path

# The excuse: building security, not the alarm, the traffic, or the dog.
EXCUSE = (
    "Sorry I'm late \u2014 building security made me prove I "
    "work here, and honestly, neither of us was convinced."
)


def main() -> None:
    line = EXCUSE.strip()
    if not line or len(line) > 159:
        raise ValueError("excuse must be 1-159 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
