#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes one sentence to entry.txt.

SPDX-License-Identifier: MIT
"""

import os
import sys

LINE = (
    "At midnight I opened the fridge for a snack and got a full performance "
    "review from a jar of pickles that has witnessed every decision I have ever made."
)

# Gate guard: UTF-8 text of 1-280 characters, exactly one sentence.
assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
