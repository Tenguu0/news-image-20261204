#!/usr/bin/env python3
"""news-image-20261204 entry: copy the built image to the output dir.

The image (entry.png) is drawn by build.py from the researched news of
Friday 4 December 2026; this program only copies it, so both runs write
identical bytes. No network, no clock, no randomness.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    # The grader sets /output; the kit's local run uses MAKEFUN_OUTPUT_DIR.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
