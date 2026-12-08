#!/usr/bin/env python3
"""The Office One-Liner Open entry.

Writes exactly one original office joke to entry.txt. The setup is a
line every manager loves to hear; the punch is what happens when a boss
takes it completely literally.
"""

import os

# One line, one joke: the whole entry.
LINE = "I told my boss I work best under pressure, so now he just stands behind me breathing."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
