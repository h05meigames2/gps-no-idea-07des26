#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes a single original one-liner (under 200 characters) about a GPS
that has no idea where you are, to /output/entry.txt, where the
competition's judge reads it.

The line: the GPS confidently sends you into a lake, then spends ten
minutes recalculating how you ended up in the middle of the ocean.

Flow: the one-liner lives in exactly one place, ``entry.txt`` next to
this script. At runtime the program reads that file, validates the
line (non-empty, single line, at most ``MAX_CHARS`` characters), and
writes it unchanged to ``/output/entry.txt`` with mode 0644. The
one-liner is never duplicated in the code, so editing ``entry.txt``
is the only edit needed to change the entry.
"""

import os

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def read_entry(path: str) -> str:
    """Read the one-liner from ``entry.txt`` (the single source of truth).

    The file must contain exactly one non-empty line; a trailing newline
    is stripped, anything else is rejected so a bad edit fails loudly
    instead of silently shipping a broken entry.
    """
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    line = content.rstrip("\n")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry.txt must contain exactly one line")
    return line


def validate_line(line: str) -> str:
    """Check the line against the competition's rules and return it."""
    line = line.strip()
    if not line:
        raise SystemExit("entry.txt is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"line is {len(line)} characters, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    return line


def main() -> None:
    line = validate_line(read_entry(ENTRY_PATH))

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back what was written: the judge must see exactly the line
    # from entry.txt, so a truncated or mangled write fails loudly here.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        if handle.read() != line:
            raise SystemExit("verification failed: /output/entry.txt does not match entry.txt")

    print(line)


if __name__ == "__main__":
    main()
