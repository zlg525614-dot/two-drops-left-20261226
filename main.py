"""Two Drops Left: the passive-aggressive coffee machine note.

Writes the final one-line note to /output/entry.txt.
"""

import os

ENTRY = (
    "Leaving two sizzling drops in the pot to avoid brewing a fresh one "
    "is a bold move for someone who keeps labeled yogurt in the shared fridge."
)

# 140 characters, inside the 180-character gate.
OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
