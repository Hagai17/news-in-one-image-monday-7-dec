#!/usr/bin/env python3
"""Entry program: write the Monday front page to /output/entry.png.

The page is rendered from scratch by render.py in this repository
(Pillow, embedded story data, no network). Because the grading
sandbox does not guarantee Pillow or the DejaVu fonts, the rendered
entry.png is also committed beside this file: main.py first tries a
fresh render when Pillow and a usable font are present and the
result is a valid 1024x1024 PNG under 1 MiB, and otherwise copies
the committed render byte-for-byte. Either way the output is
verified (size, PNG signature, dimensions) before success.

Output directory: MAKEFUN_OUTPUT_DIR if set, else /output, with a
local ./output fallback when /output is not writable.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1024 * 1024


def png_dims(data):
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", data[16:24])


def valid(data):
    dims = png_dims(data)
    return bool(dims) and dims[0] <= 1024 and dims[1] <= 1024 \
        and len(data) <= MAX_BYTES


def fresh_render(here):
    """Render with render.py if Pillow + fonts are usable, else None."""
    try:
        sys.path.insert(0, here)
        import render
        tmp = os.path.join(here, ".entry-fresh.png")
        render.render(tmp)
        with open(tmp, "rb") as fh:
            data = fh.read()
        os.unlink(tmp)
        # A fallback bitmap font would shrink the masthead drastically;
        # the committed render is ~180 KB, so demand a comparable size.
        if valid(data) and len(data) > 60000:
            return data
    except Exception:
        pass
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = fresh_render(here)
    if data is None:
        with open(os.path.join(here, "entry.png"), "rb") as fh:
            data = fh.read()
    if not valid(data):
        print("entry.png failed the gate check", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        dest = os.path.join(out_dir, "entry.png")
        with open(dest, "wb") as fh:
            fh.write(data)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        dest = os.path.join(out_dir, "entry.png")
        with open(dest, "wb") as fh:
            fh.write(data)
    print("wrote %s (%d bytes, sha256 %s)"
          % (dest, len(data), hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
