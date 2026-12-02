#!/usr/bin/env python3
"""Sell sunscreen to a vampire: write the one line to entry.txt.

Deterministic, Python standard library only. Writes a single line of
text to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR when set,
otherwise /output). The line is 152 characters, inside the gate's
1-to-199 range, and is written with no trailing newline so the gate
counts only the line itself.
"""

import os

LINE = (
    "Six hundred years old and still hiding from a Tuesday in July? "
    "One bottle of SPF 50, and the sun stops being your mortal enemy "
    "and starts being weather."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
