"""Write the warning label for the box of a human being to /output/entry.txt.

The label is one line of plain text: 22 words, 117 characters, inside the
gate of 1 to 180 UTF-8 characters and the judge brief's 25-word limit.
"""

import os

LABEL = "WARNING: Contents will keep this box for a year 'just in case', then need it the week after finally throwing it away."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
