#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

Fully deterministic: no input, no randomness, no network. The line is
written exactly as stored, with a single trailing newline.
"""

import os

EXCUSE = "The bus came early for once, so I assumed it was a trap and waited for the next one."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
