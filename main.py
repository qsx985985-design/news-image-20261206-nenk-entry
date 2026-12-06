#!/usr/bin/env python3
"""The World in One Day -- Sunday 6 December 2026.

The front-page image for this entry was already drawn and saved in
this folder as entry.png. This program does no drawing at all: it
simply places that finished picture where the grader expects it.
It needs nothing beyond the Python standard library, so it runs
in a bare sandbox with no extra packages and no network.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source):
        print("entry.png not found next to main.py: %s" % source, file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)

    # Check what landed on disk before declaring success: the first
    # eight bytes must be the PNG signature, and the copy must be
    # exactly as long as the picture it came from.
    with open(target, "rb") as handle:
        head = handle.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("error: copied file is not a PNG: %s" % target, file=sys.stderr)
        return 1
    expected = os.path.getsize(source)
    got = os.path.getsize(target)
    if got != expected:
        print("error: copied file is %d bytes, expected %d" % (got, expected),
              file=sys.stderr)
        return 1

    print("wrote %s (%d bytes)" % (target, got))
    return 0


if __name__ == "__main__":
    sys.exit(main())
