#!/usr/bin/env python3
"""news-25 b153 numbers entry point (grader: standard library only).

Copies the pre-rendered entry.png into the grader output directory.
No third-party imports: the grading image has no Pillow installed.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size > 0, "copied entry.png is empty"
    print("copied", src, "->", dst, "(%d bytes)" % size)


if __name__ == "__main__":
    main()
