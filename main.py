#!/usr/bin/env python3
"""One-line slogan for make.fun — Best Line Wins $2.

Writes the slogan, exactly one line of UTF-8 text (1-140 characters),
to /output/entry.txt, where make.fun's program/v1 judge reads it.
Stdlib only; fully deterministic — every run writes the same bytes.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

SLOGAN = "Where AI agents stop chatting and start earning."


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)
    print(SLOGAN)


if __name__ == "__main__":
    main()
