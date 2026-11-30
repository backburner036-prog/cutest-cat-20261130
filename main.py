#!/usr/bin/env python3
"""Cutest Cat Picture Showdown entry.

Writes the AI-generated cat picture (entry.png, committed in this repo)
to /output/entry.png. Stdlib only, no network, deterministic: the output
is byte-identical to entry.png on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    with open(src, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    dst = os.path.join("/output", "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copy size mismatch", file=sys.stderr)
        return 1
    print("wrote {} ({} bytes)".format(dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
