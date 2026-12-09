#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the competition artifact: one line, <= 140 chars, UTF-8, no trailing noise.

The line is read from entry.txt beside this file, so the text has exactly one
home; LINE mirrors it as a fallback. Nothing is sampled, timestamped or
formatted at run time, so every run writes identical bytes.
"""

import os
import sys

LINE = (
    "Migration's 12% through the copy of prod, just like you asked. "
    "Quick flag: the copy has your customers in it."
)

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def read_line() -> str:
    try:
        with open(SOURCE, encoding="utf-8") as handle:
            return handle.read().strip()
    except OSError:
        return LINE.strip()


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    text = read_line()
    if not text or len(text) > 140:
        print("refusing to write: gate requires 1-140 characters", file=sys.stderr)
        return 1

    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
