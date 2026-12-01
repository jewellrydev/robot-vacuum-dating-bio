#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio.

Writes a one-line dating-app bio a robot vacuum cleaner would post
about itself to /output/entry.txt and prints it to stdout.
"""

import os

ENTRY = "I eat crumbs, chase dust bunnies, and swallowed a sock once. Swipe right — I always come home to dock, and unlike your ex, I actually clean up after myself."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
