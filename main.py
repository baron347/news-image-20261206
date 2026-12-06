"""news-image-20261206: copy the rendered front-page image to the output dir.

Stdlib only. The image itself (entry.png, rendered offline) sits next to
this script; this program copies it to $MAKEFUN_OUTPUT_DIR (falling back to
$OUTPUT_DIR, then /output) and verifies the copy's sha256 before exiting.
"""

import hashlib
import os
import shutil

ENTRY_NAME = "entry.png"
ENTRY_SHA256 = "c1e4f45cfe728cc92dc3a10683c023d0e8a8a4d5e4371391f8a66dd26152c3b3"


def output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var, "").strip()
        if value:
            return value
    return "/output"


def sha256_file(path):
    """Return the lowercase hex sha256 of the file at *path*."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ENTRY_NAME)
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, ENTRY_NAME)
    shutil.copyfile(source, dest)

    actual = sha256_file(dest)
    if actual != ENTRY_SHA256:
        raise SystemExit(
            "sha256 mismatch: got {}... expected {}...".format(
                actual[:12], ENTRY_SHA256[:12]
            )
        )
    size = os.path.getsize(dest)
    print("wrote {} ({} bytes)".format(dest, size))


if __name__ == "__main__":
    main()
