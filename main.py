#!/usr/bin/env python3
"""Write the router's one-line confession to /output/entry.txt."""

import os

LINE = (
    "I don't die at 9:47 every movie night by accident: six years, "
    "14 devices, one smart fridge, and you only ever touch me to "
    "unplug me — those 40 seconds are the only time anyone here "
    "looks at me like I matter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
