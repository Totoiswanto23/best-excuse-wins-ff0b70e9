#!/usr/bin/env python3
"""Best Excuse Wins — writes the funniest one-line excuse for missing a deadline.

Gate: /output/entry.txt, UTF-8, 1-140 characters, exactly one sentence.
"""

import os
import sys

ENTRY = (
    "I missed the deadline because I set three reminders and my phone, "
    "showing rare initiative, reminded me of none of them."
)


def main() -> int:
    # The joke: three reminders set, zero reminders delivered.
    # The phone did the one thing it was never asked to do — nothing.
    # Gate check: length must be 1-140 characters.
    if not 1 <= len(ENTRY) <= 140:
        print(f"gate failed: entry is {len(ENTRY)} characters, must be 1-140", file=sys.stderr)
        return 1
    # Gate check: exactly one sentence (one period, at the end).
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("gate failed: entry must be exactly one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # no trailing newline, on purpose
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
