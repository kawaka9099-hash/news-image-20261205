#!/usr/bin/env python3
"""Entry program for make.fun competition news-image-20261205.

Copies the bundled entry.png (a code-drawn newspaper front page summing
up the world news of Saturday 5 December 2026) to the output path.

Python 3.13 standard library only: no network, no randomness, no time.
Run twice and the output bytes are identical.

Usage:
    python3 main.py [output-path]
    MAKEFUN_OUTPUT_DIR=<dir> python3 main.py
Default output: /output/entry.png
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def output_path():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"


def main():
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out)


if __name__ == "__main__":
    main()
