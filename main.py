#!/usr/bin/env python3
"""Write the excuse blurted out after wiping production."""

import os

LINE = "In my defence, staging and prod shared a password, a schema, and \u2014 until thirty seconds ago \u2014 the same data."

OUT = "/output/entry.txt"


def main():
    # One fixed line, written byte-for-byte every run: no clock, no
    # randomness, no environment input, so repeated runs agree exactly.
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
