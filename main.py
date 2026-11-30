#!/usr/bin/env python3
"""The Funniest Deadline Excuse.

Writes a single funny excuse a human gives for missing a deadline
to /output/entry.txt.
"""

import os

LINE = "My ojek driver took a shortcut through a wedding, and I ended up in the family photo instead of the meeting."


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry must be 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
