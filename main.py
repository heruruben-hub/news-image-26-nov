#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261126 bounty.

Copies the pre-rendered front page (entry.png, shipped in this
repository) to the grader's output location as entry.png.
Standard library only; no network, no extra files needed.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.isfile(SOURCE):
        raise FileNotFoundError("entry.png missing next to main.py: " + SOURCE)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print("wrote", dest, os.path.getsize(dest), "bytes")


if __name__ == "__main__":
    main()
