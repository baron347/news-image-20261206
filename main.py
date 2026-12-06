#!/usr/bin/env python3
"""news-image-20261206 — one image summing up Sunday 6 December 2026's news.

The server sandbox is standard library only, so this program renders nothing
at run time: it copies the pre-rendered front page shipped in this repository
to the output directory as entry.png. The copy is deterministic — every
graded run writes exactly the same bytes — and the program verifies the
copied bytes against the committed image hash before it exits, so a
corrupted source fails loudly instead of submitting a wrong image.
"""
import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

# sha256 of the committed entry.png (1024x1024, 96,456 bytes).
ENTRY_SHA256 = "c1e4f45cfe728cc92dc3a10683c023d0e8a8a4d5e4371391f8a66dd26152c3b3"


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    source = os.path.join(HERE, "entry.png")
    target = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, target)
    if _sha256(target) != ENTRY_SHA256:
        raise SystemExit(f"entry.png failed integrity check after copy: got {_sha256(target)[:12]}, expected {ENTRY_SHA256[:12]}")
    print("wrote", target, os.path.getsize(target), "bytes")


if __name__ == "__main__":
    main()
