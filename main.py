#!/usr/bin/env python3
"""Write one punchy one-line excuse for being late to work.

The excuse is a single spoken line: it opens with the apology a person
would blurt out at their boss's desk, then lands its twist fast. Three
alarms should have been more than enough, so the failure is reframed as
organised labour action, with the very reasonable demand of weekends
off doing the final comic work. Every beat plays off the workplace:
boss, union, strike, weekends off.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late, boss; my three alarms unionized overnight "
    "and are striking for weekends off."
)

MAX_CHARS = 140


def validate(text):
    """Return the text unchanged, or raise if it breaks the gate rules."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string, got %s" % type(text).__name__)
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, %d over the %d limit; shorten it"
            % (len(text), len(text) - MAX_CHARS, MAX_CHARS)
        )
    return text


def output_path():
    """Prefer the grader's /output directory, fall back to local output/."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.txt")
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main():
    text = validate(EXCUSE)
    path = output_path()
    # Write to a sibling temp file and rename, so a reader never sees a
    # half-written entry, then read it back to prove the bytes on disk
    # are exactly the validated line.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.replace(tmp_path, path)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise IOError("entry on disk does not match the validated text")
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
