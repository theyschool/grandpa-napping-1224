#!/usr/bin/env python3
"""Grandpa Napping Through His Own Birthday Surprise — one image entry.

Copies the bundled entry.png to /output/entry.png (stdlib only).
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dest = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    # Sanity-check the bundled image before copying: PNG signature + size cap.
    with open(src, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    size = os.path.getsize(src)
    if size > 1_048_576:
        raise SystemExit(f"entry.png too large: {size} bytes")
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    shutil.copyfile(src, dest)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
