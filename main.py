#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

One line, delivered with total sincerity and zero remorse.
Writes the apology to /output/entry.txt (and prints it too).
"""

import os

APOLOGY = (
    "I regret nothing: the vase was blocking my sunbeam, "
    "the sunbeam was mine, and honestly, so was the vase."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # The bounty wants exactly one line, under 200 characters.
    assert "\n" not in APOLOGY, "apology must be a single line"
    assert len(APOLOGY) < 200, "apology must be under 200 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(APOLOGY)
    os.chmod(OUTPUT_PATH, 0o644)
    print(APOLOGY)


if __name__ == "__main__":
    main()
