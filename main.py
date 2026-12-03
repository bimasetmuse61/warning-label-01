"""The Most Honest Warning Label for Humans.

Writes one honest warning label for a human being to /output/entry.txt:
one plain sentence, at most 25 words, no notes or formatting.

Standard library only, fully deterministic, no network, no input,
no randomness: the label is a fixed string.
"""

import os

# The label. Three truths almost everyone recognises in themselves —
# caffeine-fuelled, praise-hungry, allergic to being ignored — capped
# by the understatement of saying "I'm fine" while visibly on fire.
# Deadpan, quotable, and specific enough to repeat to a friend.
# 113 characters, 18 words: well inside both caps, nothing padded.
LINE = (
    "WARNING: runs on caffeine and compliments, overheats when ignored, "
    "and will say 'I'm fine' while visibly on fire."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180
MAX_WORDS = 25


def validate(line: str) -> None:
    """Check the label against the competition's caps; raise if it breaks one."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"label is {len(line)} chars, must be 1-{MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"label is {len(line.split())} words, max is {MAX_WORDS}")
    if line.strip() != line or "\n" in line:
        raise ValueError("label must be a single line with no surrounding whitespace")


def main() -> None:
    """Validate the label and write it to the output path."""
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
