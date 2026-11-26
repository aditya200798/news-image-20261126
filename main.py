#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261126 entry.

The deliverable is the poster in entry.png (rendered beforehand by
draw_poster.py). This program copies that file byte-for-byte into the
output directory, then proves the copy is exact by comparing SHA-256
digests, exiting non-zero on any mismatch. It uses only the standard
library, touches no network, and produces identical bytes on every run.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def destination():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(65536)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def main():
    # Fail fast when the poster is absent: a missing file must never be
    # mistaken for a successful run by the grader.
    if not os.path.isfile(SOURCE):
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1
    target = destination()
    shutil.copyfile(SOURCE, target)
    if sha256_of(SOURCE) != sha256_of(target):
        print("copy check failed: SHA-256 mismatch", file=sys.stderr)
        return 1
    print("wrote", target, os.path.getsize(target),
          "bytes; sha256 verified identical")
    return 0


if __name__ == "__main__":
    sys.exit(main())
