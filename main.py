#!/usr/bin/env python3
"""Entry point for news-image-20261204.

Copies the pre-drawn front page (entry.png, shipped in this repository)
to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png) and
validates the PNG structure before writing it out, so a corrupt file
can never be submitted. Standard library only; no network.
"""
import os
import shutil
import struct
import sys
import zlib

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def read_png(path):
    with open(path, "rb") as fh:
        return fh.read()


def check_png(data):
    """Raise ValueError unless data is a structurally whole PNG."""
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file (bad magic)")
    if len(data) > 1048576:
        raise ValueError("PNG over the 1 MiB limit")
    pos = 8
    seen_ihdr = False
    seen_iend = False
    width = height = None
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError("truncated chunk %r" % ctype)
        stored_crc = struct.unpack(">I", data[end - 4:end])[0]
        actual_crc = zlib.crc32(ctype + data[pos + 8:pos + 8 + length])
        if stored_crc != (actual_crc & 0xFFFFFFFF):
            raise ValueError("bad CRC in chunk %r" % ctype)
        if ctype == b"IHDR":
            if length != 13:
                raise ValueError("bad IHDR length")
            width, height = struct.unpack(">II", data[pos + 8:pos + 16])
            seen_ihdr = True
        if ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                raise ValueError("trailing bytes after IEND")
            break
        pos = end
    if not seen_ihdr:
        raise ValueError("missing IHDR")
    if not seen_iend:
        raise ValueError("missing IEND")
    if width is None or width > 1024 or height > 1024:
        raise ValueError("image over 1024x1024")
    return width, height


def main():
    src = source_path()
    data = read_png(src)
    width, height = check_png(data)
    out = output_path()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    shutil.copyfile(src, out)
    # Re-read what was written and confirm it is byte-identical to the
    # validated source, so both grader runs produce the same bytes.
    with open(out, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("written file differs from validated source")
    print("wrote %s (%dx%d, %d bytes)" % (out, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
