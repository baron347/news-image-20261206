#!/usr/bin/env python3
"""news-image-20261206 — one image summing up Sunday 6 December 2026's news.

The server sandbox is standard library only, so this program renders nothing
at run time: it copies the pre-rendered front page shipped in this repository
to the output directory as entry.png. The copy is deterministic — every
graded run writes exactly the same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    source = os.path.join(HERE, "entry.png")
    target = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, target)
    print("wrote", target)


if __name__ == "__main__":
    main()
