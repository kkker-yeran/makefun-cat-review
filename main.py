#!/usr/bin/env python3
"""Output the cat's one-line review entry to /output/entry.txt."""

import os

ENTRY = "My cat reviewed my life choices, sighed, and went back to knocking things off the table — at least one of us commits to a plan."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
