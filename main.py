#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning, 22 December afternoon.

One line from the tree: crooked star, forty ornaments, the cat's dignity, one bowl of water.
The whole entry is the one text below; it stands alone with no
title, no quotation marks and no explanation after it.
"""
import os

# Revision pass: cut the explanatory tail so the twist is the
# last thing read; checked against the character cap twice.
TEXT = "I've held your crooked star, forty ornaments and the cat's dignity since December 1st on one bowl of water - Merry Christmas, I'm taking January off."

# Entry cap is 201 characters including the newline.
assert len(TEXT) + 1 <= 201
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
