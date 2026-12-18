#!/usr/bin/env python3
"""Write one short excuse text for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "I sat in the wrong conference room and briefed a very attentive intern on your agenda."


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw is None:
        raw = os.environ.get("OUTPUT_DIR", "/output")
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
