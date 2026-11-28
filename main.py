#!/usr/bin/env python3
"""Place the committed front page where the harness expects it.

The picture itself is produced by the drawing program that lives outside
this repository. This entrypoint only copies the committed image into the
output directory and checks the copy byte for byte, so running it twice
always yields the same file.
"""

import hashlib
import os
import shutil
import sys


def _digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if _digest(src) != _digest(dst):
        print("copy failed: output does not match entry.png", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
