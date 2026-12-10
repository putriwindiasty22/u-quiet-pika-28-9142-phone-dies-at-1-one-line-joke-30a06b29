#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke.

Writes one single-line joke about a phone dying at 1% battery
to /output/entry.txt.
"""

import os

JOKE = (
    "At 1% my phone becomes a philosopher: it shows the charger icon, "
    "whispers 'good luck,' and dies before I find the cable."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
