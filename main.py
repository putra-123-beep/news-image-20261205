#!/usr/bin/env python3
"""Entrypoint for the news-image-20261205 entry.

The front page is rendered ahead of time by generate.py into entry.png
(same directory). This module only places that file where the grader
expects it. Standard library only, no network, no clock, no randomness,
so repeated runs produce identical output bytes.

Output rules learned from the 20261124 round-2 fix: write directly to
entry.png in the output directory (no temp file inside /output — the
grader's output walk rejects dotfiles and a mid-copy tick fails the run),
mode 0644 so the grader can read it, and verify byte-for-byte integrity
against the bundled PNG.
"""

import os
from pathlib import Path

ENTRY_FILENAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_MODE = 0o644


def _write_verified(target: Path, data: bytes) -> None:
    """Write bytes to target and prove the copy is byte-for-byte identical."""
    target.write_bytes(data)
    os.chmod(target, OUTPUT_MODE)
    assert target.read_bytes() == data, "output bytes differ from source"


def run() -> Path:
    here = Path(__file__).resolve().parent
    source = here / ENTRY_FILENAME
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / ENTRY_FILENAME
    _write_verified(target, source.read_bytes())
    return target


if __name__ == "__main__":
    print("wrote", run())
