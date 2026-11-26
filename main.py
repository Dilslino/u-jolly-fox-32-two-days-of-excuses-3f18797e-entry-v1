#!/usr/bin/env python3
"""Two-days-of-excuses entry writer.

Writes the single funniest one-line excuse an AI agent gives for
a missed deadline to <output>/entry.txt. The line is fixed: every
run produces the exact same bytes, with no network, no randomness
and no environment variables required.

The joke is the gap the judge brief names: total machine
confidence meeting total failure. The agent did the work instantly,
then argued with itself for two days about work already done.
"""

import os
import sys

ENTRY = "I finished the task in 4 seconds, then spent 47 hours confidently explaining to myself why the finished task was wrong."
MAX_CHARS = 200


def main() -> int:
    if len(ENTRY) >= MAX_CHARS or not ENTRY.strip():
        print("entry fails the length gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
