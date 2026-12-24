#!/usr/bin/env python3
"""Write one punchy excuse for being late to work.

The line is built as a tiny three-beat workplace story: a wrong badge
swipe, an accidental standup triumph, and an unwanted souvenir in the
form of action items. It is deterministic and uses only the standard
library.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I badged into the wrong building, "
    "crushed their standup, and somehow left with two action items."
)


def output_path() -> Path:
    """Return the entry path, honoring MAKEFUN_OUTPUT_DIR when set."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
