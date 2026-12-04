#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes a single line to /output/entry.txt: the excuse a laptop
gives for dying at one percent battery. The laptop speaks for
itself, owns its last moment, and lands the joke in the last few
words — no charging-cable, save-your-work or update gag.
"""


def excuse():
    return (
        "One percent isn't dying, it's a lifestyle. I choose to go "
        "out now - dramatically, mid-email, 47 tabs open, zero regrets."
    )


MAX_CHARS = 200


def main():
    line = excuse()
    if not line or not line.strip():
        raise SystemExit("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} characters, over the {MAX_CHARS} limit")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
