#!/usr/bin/env python3
"""Write one text message from an empty desk mug at 3 PM.

The mug texts like an ex who promised not to: lowercase, a little
dramatic, and very clear that one coffee would fix everything.
The whole entry is a single message of at most 160 characters,
written to /output/entry.txt for the judge.
"""

import os
import sys

MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"

TEXT = (
    "hey, it's 3pm. i know we agreed no refills after lunch, "
    "but i've been sitting here empty thinking about us. "
    "one coffee, no strings?"
)


def check_text(text):
    """Return the text if it fits the gate, else raise."""
    if not text.strip():
        raise ValueError("the mug has nothing to say")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(f"text is {len(text)} characters, over {MAX_CHARACTERS}")
    if "\n" in text:
        raise ValueError("one text means one line")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the checked text to the output path, creating its folder."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main(argv=None):
    text = check_text(TEXT)
    path = write_entry(text)
    print(text)
    print(f"{len(text)} characters written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
