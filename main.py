#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone's final line as its battery dies.

Writes one line of last words to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

LINE = (
    "I know your passcode, your ex's number, and your 3 a.m. searches. "
    "I'm taking them all with me."
)


def main() -> None:
    # The gate: 1-200 characters, a single line, not only whitespace.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
