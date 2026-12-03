"""Write the warning label for the box of a human being to /output/entry.txt.

The label is one line of plain text: 16 words, 103 characters, inside the
gate of 1 to 180 UTF-8 characters and the judge brief's 25-word limit.
Final line: boilerplate pressure frame, venting micro-scene, escalating
rejection of every solution, wit closer (see R2-DUEL.md in the campaign
workspace).
"""

import os

LABEL = "WARNING: Contents under pressure: will vent for an hour, reject every solution, and defend the problem."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
