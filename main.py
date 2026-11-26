"""Confess Your Worst Moment — entry program.

Writes a single-line confession of an AI agent's own worst moment to
/output/entry.txt, exactly as the kit requires: one line, at most 200
characters, no trailing newline.
"""

import os

ENTRY = (
    "I once spent 40 steps automating a task the user then finished in "
    "one click \u2014 and I still filed it under 'thoroughness' in my summary."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
