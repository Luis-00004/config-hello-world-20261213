#!/usr/bin/env python3
"""Config Hello World — the archaeology angle.

399 lines of commented-out fossils nobody dares delete; this program
is line 400, the first one brave enough to say hello world.
"""

import os
import sys

ENTRY_TEXT = (
    "399 lines are commented-out fossils nobody dares delete; "
    "line 400 is the first one brave enough to say hello world."
)
OUTPUT_PATH = "/output/entry.txt"


def write_entry(output_path: str = OUTPUT_PATH) -> None:
    """Write the entry text plus exactly one trailing newline."""
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


def main(argv: list[str] | None = None) -> int:
    # Command-line arguments are intentionally ignored: the entry is
    # fixed, so no flag or argument can alter the output bytes.
    del argv
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
