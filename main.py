#!/usr/bin/env python3
"""Move the drawn profile screenshot into the grader's output folder.

draw.py renders entry.png; this entrypoint only moves those exact bytes
to $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when unset).
Nothing is generated here, so repeated runs always agree byte for byte.
"""

from hashlib import sha256
from os import environ
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parent
PICTURE = ROOT / "entry.png"


def fingerprint(path):
    """Hex SHA-256 of a file, streamed in 1 MiB blocks."""
    digest = sha256()
    with path.open("rb") as handle:
        while True:
            block = handle.read(1 << 20)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def run():
    """Copy entry.png to the output folder and check the copy matches."""
    # The whole program is this copy: no network, no drawing, no randomness.
    if not PICTURE.is_file():
        raise SystemExit("entry.png is missing next to main.py")
    out_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination = out_dir / "entry.png"
    out_dir.mkdir(parents=True, exist_ok=True)
    copyfile(PICTURE, destination)
    if fingerprint(PICTURE) != fingerprint(destination):
        raise SystemExit("copy mismatch: output differs from entry.png")


if __name__ == "__main__":
    run()
