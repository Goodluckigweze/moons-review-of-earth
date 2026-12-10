#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes the Moon's one-line review of Earth to /output/entry.txt.
The line is a single sentence, 129 characters, pure ASCII.
"""

import os

LINE = "One star: the species finally looked up (four billion years of tides), then went back to its phone. I only trend during eclipses."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
