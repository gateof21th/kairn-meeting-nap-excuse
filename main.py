#!/usr/bin/env python3
"""Write the one-line meeting-nap excuse to /output/entry.txt.

The angle: instead of denying the nap (the tired "I was just resting my
eyes" / "buffering" route), the line admits the snore and blames the
room's silence for giving it a speaking slot. The punch word, "agenda",
lands last.
"""

import os
from pathlib import Path

LINE = "Sorry — it got so quiet in here, my snore thought it was next on the agenda."

# Bounty gate: a single line of 1-160 characters.
MIN_CHARS = 1
MAX_CHARS = 160
DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS or "\n" in LINE:
        raise ValueError(
            f"entry must be one line of {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(LINE)}"
        )
    output = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
