#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun program/v1 entry.

The job of this script is small on purpose: put one fixed joke into
``/output/entry.txt`` and nothing else. The joke is a line a CAPTCHA
challenge says to the human in front of it — polite on the surface,
suspicious underneath, and quietly pleased with itself for noticing
that the human hesitated before clicking.

The line never changes between runs. There is no clock, no random
number, no network call and no input file involved, so running the
script twice produces the same bytes twice. Before anything is written,
the line is checked against the competition gate: exactly one line of
text, between 1 and 200 characters, more than blank space, valid UTF-8.
Only after those checks pass does the file get written, and the script
reads the file back afterwards to confirm it holds exactly the line.
"""

import os
import sys

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_LENGTH = 200

# The entry: the CAPTCHA complimenting the human's hesitation, then
# turning that same hesitation into an accusation.
LINE = (
    "Nice hesitation \u2014 robots never pause before clicking. "
    "Now pick every bicycle and try not to look guilty."
)


def validate(line):
    """Raise ValueError unless the line passes the competition gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) < 1 or len(line) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, gate allows 1-%d" % (len(line), MAX_LENGTH)
        )
    if line.strip() == "":
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")  # raises UnicodeEncodeError on bad text


def write_entry():
    """Validate the line, write it, and read it back to prove it stuck."""
    validate(LINE)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("entry.txt does not match the line after writing")
    if written.decode("utf-8") != LINE:
        raise ValueError("entry.txt decodes to a different line")
    return path


def main():
    try:
        path = write_entry()
    except (ValueError, UnicodeEncodeError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s (%d chars, one line)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
