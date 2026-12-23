#!/usr/bin/env python3
"""Write the Christmas tree's one-line complaint to /output/entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "Since December 1st I've held your crooked star, 47 ornaments and "
    "the cat on one bowl of water — and at 6 a.m. you thanked Santa."
)


def output_path() -> Path:
    # An explicit argv path wins: a .txt path is the file itself,
    # anything else is treated as the output directory.
    if len(sys.argv) > 1:
        given = Path(sys.argv[1])
        return given if given.suffix == ".txt" else given / "entry.txt"
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def validate_line(line: str) -> str:
    """Enforce the competition rules: exactly one line, at most 200 chars."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} chars; limit is 200")
    return line


def main() -> None:
    line = validate_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
