#!/usr/bin/env python3
"""What mug? - entry for Caught Red-Handed: The Guilty Cat.

Stdlib only: copies the committed entry.png (drawn deterministically by
draw_entry.py with PIL shapes) to /output/entry.png. The gate wants a
whole PNG or JPEG, at most 1 MiB and 1024x1024; entry.png is 1024x1024.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    # Gate check, verified locally: 1024x1024 PNG, ~213 KB, under 1 MiB.
    shutil.copyfile(src, dest)
    try:
        os.chmod(dest, 0o644)
    except OSError:
        pass
    print(dest)


if __name__ == "__main__":
    sys.exit(main())
