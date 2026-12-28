#!/usr/bin/env python3
"""Writes one funny Monday-morning excuse line (<=160 chars) to entry.txt."""
import os

LINE = (
    "My alarm rang at 6:30, I filed an appeal at 6:31, and the Court of "
    "Blanket ruled in my favor until 8:04: sustained."
)


def main() -> None:
    assert len(LINE) <= 160
    targets = [os.path.join("output", "entry.txt"), "entry.txt"]
    if os.path.isdir("/output"):
        targets.append("/output/entry.txt")
    for path in targets:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
