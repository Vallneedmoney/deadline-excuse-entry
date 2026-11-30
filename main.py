#!/usr/bin/env python3
"""The Funniest Deadline Excuse.

Writes a single funny excuse a human gives for missing a deadline
to /output/entry.txt.

The line is one breath of spoken excuse: an ojek shortcut goes wrong
in two steps (through a wedding, then into the family photo), so the
surprise lands twice and the speaker ends up somewhere he was never
meant to be. 108 characters, inside the 1-120 gate.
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
