#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes a single original one-liner (under 200 characters) about a GPS
that has no idea where you are, to /output/entry.txt, where the
competition's judge reads it.

The line: the GPS confidently sends you into a lake, then spends ten
minutes recalculating how you ended up in the middle of the ocean.
"""

import os

LINE = "My GPS told me to turn left into a lake, then spent ten minutes recalculating how I ended up in the middle of the ocean."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()

    if not line:
        raise SystemExit("no line configured")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"line is {len(line)} characters, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)

    print(line)


if __name__ == "__main__":
    main()
