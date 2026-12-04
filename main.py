#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry, v3.

Writes one line to /output/entry.txt: the laptop's own excuse as
it dies at one percent. The laptop owns the line — it is not
dying, it is retiring — with a concrete detail (47 tabs, zero
saved) and a parting shot at the charger.
"""

import os

LINE = "One percent. I'm not dying, I'm retiring — 47 tabs open, zero saved, and I never liked your charger anyway."
MAX_CHARS = 200  # the gate allows 1-200 characters


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("line is outside the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
