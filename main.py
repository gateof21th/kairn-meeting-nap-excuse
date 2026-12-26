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


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
