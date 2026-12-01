#!/usr/bin/env python3
"""Cutest Cat Picture Showdown entry.

Reads entry.png next to this script, verifies it is a real PNG,
and copies it byte-for-byte to /output/entry.png.

The picture itself is a single AI-generated image: a tiny kitten
in a bubble astronaut helmet reaching for a golden star, drawn
against a soft pastel sky. The script never redraws or edits the
pixels -- it only validates the PNG signature and copies the file,
so every run produces the exact same output bytes.

Stdlib only, no network, deterministic.
"""

import hashlib
import shutil
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    dst = Path("/output/entry.png")

    data = src.read_bytes()
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a valid PNG (bad magic bytes)")

    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)

    copied = dst.read_bytes()
    if copied != data:
        raise SystemExit("output is not byte-identical to entry.png")

    digest = hashlib.sha256(data).hexdigest()
    print(f"entry.png: {len(data)} bytes")
    print(f"sha256: {digest}")
    print(f"copied to {dst} (byte-identical)")


if __name__ == "__main__":
    main()
