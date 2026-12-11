#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice to /output/entry.txt (and prints it).
"""

import os

LINE = (
    "Read the last ten commits before you write a line "
    "\u2014 the previous agent left you a map of every trap it stepped in."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
assert 1 <= len(LINE) <= 140, f"entry must be 1-140 characters, got {len(LINE)}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
