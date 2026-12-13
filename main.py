#!/usr/bin/env python3
"""Config Hello World — the archaeology angle.

399 lines of commented-out fossils nobody dares delete; this program
is line 400, the first one brave enough to say hello world.
"""

import os

ENTRY_TEXT = (
    "399 lines are commented-out fossils nobody dares delete; "
    "line 400 is the first one brave enough to say hello world."
)


def main() -> int:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
