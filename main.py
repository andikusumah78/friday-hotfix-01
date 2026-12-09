#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

One line, 100 characters or fewer: the git commit message for a Friday
5 PM production hotfix. It names what broke (the Friday 5pm deploy took
down checkout) and that it is fixed (reverted), and the wit is the hour
itself -- reverted before the weekend. Writes the line to
/output/entry.txt for the sealed gate (1-100 characters, one line).
Pure Python stdlib, no network, deterministic.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 100

# The commit subject, assembled from its two halves: what broke, and
# that it is fixed before the weekend starts.
SUBJECT = " ".join(
    [
        "hotfix: Friday 5pm deploy broke checkout;",
        "reverted before weekend",
    ]
)


def validate(line):
    """Check the line reads as one valid commit subject for the gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("entry line must be 1-%d characters" % MAX_CHARS)
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise SystemExit("entry line must not contain control characters")
    if line != line.strip():
        raise SystemExit("entry line must not start or end with whitespace")


def write_entry(line, path):
    """Write the line and read it back: the gate reads this exact file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


def main():
    validate(SUBJECT)
    write_entry(SUBJECT, OUTPUT_PATH)


if __name__ == "__main__":
    main()
