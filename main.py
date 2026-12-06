#!/usr/bin/env python3
"""Write one line: what I'd do with my last $100.

Deterministic, stdlib only. Writes a single line to /output/entry.txt.
"""

import os

ENTRY = "At 7:03 a.m. I spent my last $100 on a $12 train ticket and a $6 bunch of daisies, then waited outside my dad's hospital room for an hour because sorry is cheaper said in person."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
