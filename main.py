#!/usr/bin/env python3
"""news-image-20261204 entrypoint.

Copies the shipped front page (entry.png) to the output directory and
verifies the copy by SHA-256, so both grading runs produce identical
bytes. Standard library only, no network.
"""
import hashlib
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(src, "rb") as f:
        want = hashlib.sha256(f.read()).hexdigest()
    with open(dst, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    if want != got:
        print("sha256 mismatch", want, got, file=sys.stderr)
        return 1
    print("entry.png", got)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
