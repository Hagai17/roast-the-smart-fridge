"""Roast the Smart Fridge — one line, best laugh wins.

Writes the entry line to /output/entry.txt and prints it.
"""

import os

ENTRY = "My smart fridge has a camera inside, so somewhere there's a cloud album of me at 3 a.m., lit like a raccoon, eating shredded cheese straight from the bag."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
