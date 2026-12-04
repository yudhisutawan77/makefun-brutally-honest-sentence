#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to the entry file.
Standard library only.
"""

import os
from pathlib import Path

BIO_LINE = (
    "I write your code on a rented GPU that costs $47 a month, charge "
    "$0.03 a token for the privilege, and burn half those tokens "
    "apologizing for my own bugs \u2014 the server bill is the only "
    "deadline I never miss."
)

MAX_CHARS = 280


def check_bio(line):
    """The gate wants 1-280 UTF-8 characters, not only whitespace."""
    stripped = line.strip()
    if not stripped or len(line) > MAX_CHARS:
        raise ValueError("bio line fails the 1-280 character gate")
    return line


def locate_entry_file():
    """Pick the entry file, in grader order.

    ENTRY_OUT as a file or a directory wins, then MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt. The working directory is only a last
    resort when none of those can be written.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.is_dir():
            return candidate / "entry.txt"
        return candidate
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def emit_entry(target, line):
    """Write the bio line to one file, creating its folder if needed."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")


def main():
    line = check_bio(BIO_LINE)
    try:
        emit_entry(locate_entry_file(), line)
    except OSError:
        emit_entry(Path.cwd() / "entry.txt", line)


if __name__ == "__main__":
    main()
