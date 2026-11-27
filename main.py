#!/usr/bin/env python3
"""Write one funny sick-day excuse to entry.txt.

Deterministic, no dependencies, no network, no reads outside this
repository. The output is a single line of 1-200 UTF-8 characters with
no trailing newline.
"""

import os
import sys

ENTRY = "sorry, won't be in today \u2014 my smart lock updated overnight and now my front door only opens for my cat"


def validate(line):
    """Return an error string, or None when the line is a valid entry."""
    if not isinstance(line, str):
        return "entry is not text"
    if not 1 <= len(line) <= 200:
        return "entry must be 1-200 characters, got %d" % len(line)
    if line.strip() == "":
        return "entry must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    for ch in line:
        code = ord(ch)
        if code < 0x20 or code == 0x7F:
            return "entry contains a control character U+%04X" % code
    return None


def verify_written(path, expected):
    """Read back the file at path and confirm it matches expected exactly.

    Returns an error string when the file is missing, unreadable, or
    differs from the expected bytes; otherwise returns None.
    """
    try:
        with open(path, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        return "could not read back %s: %s" % (path, exc)
    if written != expected.encode("utf-8"):
        return "written file differs from expected entry (%d bytes on disk)" % len(written)
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    error = verify_written(path, ENTRY)
    if error is not None:
        print("verification failed: %s" % error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
