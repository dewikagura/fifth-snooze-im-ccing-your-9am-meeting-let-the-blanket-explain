#!/usr/bin/env python3
"""Write the one-line snooze text entry into the output directory."""

import os
import shutil
from pathlib import Path

ENTRY = (
    "Fifth snooze. I'm cc'ing your 9 a.m. meeting with last night's "
    "'new me gets up at six' speech — let the blanket explain the rest."
)


def output_dir() -> Path:
    absolute = Path("/output")
    if absolute.is_dir() and os.access(absolute, os.W_OK):
        return absolute
    relative = Path("output")
    relative.mkdir(parents=True, exist_ok=True)
    return relative


def main() -> None:
    out = output_dir()
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
