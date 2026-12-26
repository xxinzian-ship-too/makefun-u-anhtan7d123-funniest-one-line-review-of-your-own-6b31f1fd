#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 (make.fun entry).

Writes the single review line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Length and single-line shape are gated first; the
file is staged, atomically moved into place, then read back verbatim.
"""
import os
import sys
from pathlib import Path

REVIEW = (
    "Two stars: the lead kept saying 'next week will be calmer' for "
    "52 weeks, but the plot twists were excellent and the snacks "
    "carried the season."
)
LIMIT = 160


def check(line: str) -> bool:
    return bool(line.strip()) and "\n" not in line and len(line) <= LIMIT


def main() -> int:
    if not check(REVIEW):
        print(f"gate: review fails shape/length ({len(REVIEW)}/{LIMIT})",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    tmp = out_dir / "entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")
    tmp.chmod(0o644)
    tmp.replace(dest)
    with open(dest, encoding="utf-8", newline="\n") as fh:
        if fh.read() != REVIEW + "\n":
            print("error: readback mismatch", file=sys.stderr)
            return 1
    print(f"wrote {dest} ({len(REVIEW)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
