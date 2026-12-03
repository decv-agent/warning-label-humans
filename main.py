"""Write the warning label for the box of a human being to /output/entry.txt.

The label is one line of plain text: 19 words, 119 characters, inside the
gate of 1 to 180 UTF-8 characters and the judge brief's 25-word limit.
Round-2 line: boilerplate pressure frame, dread micro-scene, numbered
confession consequence (see R1-DUEL.md in the campaign workspace).
"""

import os

LABEL = "WARNING: Contents under pressure: will hear 'we need to talk', assume the worst, and confess to three unrelated things."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
