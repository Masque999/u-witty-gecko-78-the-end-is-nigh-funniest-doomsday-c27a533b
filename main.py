"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single one-line doomsday prediction to entry.txt.
The line names a concrete end-of-the-world day (Pi Day, March 14)
and gives one short funny reason that only works on that day:
the universe rounds pi off and runs out of decimal places.
"""

import os
import sys

ENTRY = (
    # Fixed text: no randomness, no clock, no network, no input files,
    # so every run writes byte-identical output.
    "March 14, 2028: Pi Day \u2014 the universe finally rounds itself "
    "off to 3.14 and, out of decimal places, simply stops."
)


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"entry is {len(line)} characters, must be 1-200",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
