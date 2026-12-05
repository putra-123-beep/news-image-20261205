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


def run() -> Path:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    data = source.read_bytes()
    target.write_bytes(data)
    os.chmod(target, 0o644)
    assert target.read_bytes() == data, "output bytes differ from source"
    return target


if __name__ == "__main__":
    print("wrote", run())
