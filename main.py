#!/usr/bin/env python3
"""Copy the finished entry image to /output/entry.png.

The picture: a tuxedo cat sits beside a shredded rust-red sofa, eyes
closed and chin lifted in complete innocence, wearing a wig of sofa
stuffing with a loose thread still wrapped around its raised paw --
while its huge shadow on the wall rears up and claws the sofa,
confessing everything.
"""
import os
import shutil
import struct
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"
MAX_BYTES = 1024 * 1024


def png_size(path: str) -> tuple[int, int]:
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    if not os.path.isfile(SRC):
        print(f"missing entry image: {SRC}", file=sys.stderr)
        return 1
    width, height = png_size(SRC)
    size = os.path.getsize(SRC)
    if (width, height) != (1024, 1024):
        print(f"entry image is {width}x{height}, expected 1024x1024", file=sys.stderr)
        return 1
    if size > MAX_BYTES:
        print(f"entry image is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    out_size = os.path.getsize(DST)
    if out_size != size:
        print(f"copy mismatch: {size} bytes in, {out_size} bytes out", file=sys.stderr)
        return 1
    print(f"wrote {DST}: {width}x{height}, {out_size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
