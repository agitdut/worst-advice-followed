#!/usr/bin/env python3
"""Write one confessional line to /output/entry.txt.

The line names the worst advice ever actually followed and the
damage it caused, in a single line of at most 140 characters.
Standard library only; the output is byte-identical on every run.
"""

import os

ENTRY = (
    "'Don't read the terms, just agree' \u2014 I now owe a gym in Ohio "
    "a monthly fee and possibly my firstborn."
)


def output_path():
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def check(entry):
    """Refuse to write anything that is not one short line."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 140:
        raise ValueError("entry must be at most 140 characters")
    return entry


def main():
    entry = check(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
