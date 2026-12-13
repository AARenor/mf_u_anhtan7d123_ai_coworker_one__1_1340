#!/usr/bin/env python3
"""Write one short text for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "I told the AI to act like a senior engineer. It's been in meetings ever since."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
