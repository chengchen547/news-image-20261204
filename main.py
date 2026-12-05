#!/usr/bin/env python3
"""Entry point for the news-image-20261204 bounty.

Copies the pre-rendered front page (entry.png, built by build_image.py
from the verified 4 December 2026 headlines) into the output directory.

Standard library only. No network, no clock, no randomness: the same
input bytes always produce the same output bytes.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("error: entry.png is missing next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)
    print("wrote", target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
