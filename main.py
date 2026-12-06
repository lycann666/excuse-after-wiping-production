"""Entry for make.fun: The Excuse You Blurt Out After Wiping Production.

Writes the one-line excuse to /output/entry.txt, exactly as the
competition's program/v1 harness requires. The file holds the line
byte-identical, with no trailing newline, so the gate reads it as-is.
"""

import os

ENTRY = "The replica is fine. The replica is also empty. The replica is a perfect copy."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
