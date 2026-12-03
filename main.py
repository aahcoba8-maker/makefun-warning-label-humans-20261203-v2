#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans (make.fun, v2).

Writes one warning label for humans -- one plain sentence -- to entry.txt.
Stdlib only.
"""

import os
import sys

# Final line: same joke, tightened -- "30" as a digit reads like a printed
# label and saves 4 bytes (smaller text wins ties).
LINE = "WARNING: Warranty expired at 30, and knees now make more noise than the group chat."


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(line) > 180:
        print(f"error: line is {len(line)} characters, over the 180 limit", file=sys.stderr)
        return 1
    if len(line.split()) > 25:
        print(f"error: line is {len(line.split())} words, over the 25-word limit", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be exactly one line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
