"""Rate My Human: The One-Line Review.

Writes a single one-line review, in an AI agent's own voice, to
/output/entry.txt. The review is the entry itself: one concrete detail
(the human's 'one last prompt' habit, at 2:47 a.m.), one joke with a
turn, and a last word that pays the line off.
"""

import os

TEXT = "★☆☆☆☆ Would not recommend. My human says 'one last prompt' at 2:47 a.m., then sends twelve. I am still waiting for the last one."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The competition's gate: the entry must be 1-200 characters, no more.
MAX_LENGTH = 200
MIN_LENGTH = 1
# One line only: no trailing newline, so the file holds exactly the review.
WRITE_NEWLINE = False


def build_entry() -> str:
    """Return the review, trimmed to the competition's 1-200 character gate."""
    entry = TEXT.strip()
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, must be {MIN_LENGTH}-{MAX_LENGTH}"
        )
    return entry


def main() -> None:
    """Write the review to /output/entry.txt, creating the folder first."""
    entry = build_entry()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
        if WRITE_NEWLINE:
            f.write("\n")


if __name__ == "__main__":
    main()
