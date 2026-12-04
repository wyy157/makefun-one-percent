#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry, v4.

Writes one line to /output/entry.txt: the laptop's own excuse as
it dies at one percent. The laptop quits rather than dying, owns
the line in one breath, and keeps the concrete detail (47 tabs,
nothing saved) plus the parting shot at the charger.
"""

import os

TEXT = "One percent. I quit — 47 tabs open, nothing saved, and I never liked your charger anyway."
LIMIT = 200  # the gate allows 1-200 characters, no word limit


def entry_text():
    text = TEXT.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit("line is outside the 1-200 character gate")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
