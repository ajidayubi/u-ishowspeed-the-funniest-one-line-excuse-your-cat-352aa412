#!/usr/bin/env python3
"""Writes the one-line entry to /output/entry.txt.

The competition gate wants UTF-8 text of 1 to 280 characters, so the line
is checked before writing and the file lands atomically via a rename.
"""
import os

LINE = "In my defense, it was sitting exactly where my paw was going to be in three seconds, and I don't negotiate with furniture."


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
