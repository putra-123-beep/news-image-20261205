#!/usr/bin/env python3
"""Entrypoint for the news-image-20261205 make.fun entry.

Reads the pre-rendered front-page image ``entry.png`` sitting next to this
file and copies its bytes verbatim into the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable. The output is deterministic:
the same input bytes always produce the same output file, with no
timestamps, randomness, or platform-dependent behaviour involved.
"""

import os
import stat
import sys
from pathlib import Path

SOURCE_FILENAME = "entry.png"
OUTPUT_FILENAME = "entry.png"
OUTPUT_MODE = 0o644


def locate_source() -> Path:
    """Return the path of the image bundled with this entrypoint."""
    return Path(__file__).resolve().parent / SOURCE_FILENAME


def resolve_output_dir() -> Path:
    """Return the output directory from the environment, or fail loudly."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    return Path(raw)


def write_verified(target: Path, payload: bytes) -> None:
    """Write ``payload`` to ``target`` and confirm it landed intact."""
    target.write_bytes(payload)
    os.chmod(target, OUTPUT_MODE)
    if target.read_bytes() != payload:
        raise SystemExit("output verification failed: bytes differ")
    if stat.S_IMODE(target.stat().st_mode) != OUTPUT_MODE:
        raise SystemExit("output verification failed: wrong file mode")


def main() -> int:
    source = locate_source()
    payload = source.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    write_verified(output_dir / OUTPUT_FILENAME, payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
