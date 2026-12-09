#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry for make.fun.

Writes exactly one line describing Ferdy's adult house cat to
/output/entry.txt. Deterministic: no network, no clock, no randomness.
Standard library only.
"""

import os

LINE = (
    "My cat evicted me from the best chair in the house, runs a 4 a.m. "
    "kitchen patrol, then judges me from the top of the wardrobe like a "
    "landlord waiting for rent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
