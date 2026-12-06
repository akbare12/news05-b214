#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output directory (stdlib only)."""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Byte-identical output on every run: a plain copy of the committed PNG.
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
