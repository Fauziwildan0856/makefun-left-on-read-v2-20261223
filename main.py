#!/usr/bin/env python3
"""Entry for make.fun bounty: Left on Read, One Sentence: Your Funniest Excuse."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry, I drafted six replies in Notes, deleted the five honest ones, "
    "and spent two days quietly resenting you for leaving the survivor — "
    "'haha yeah' — on read; it still lives in Notes."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("verification failed: entry.txt does not match ENTRY", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 240:
        print(f"verification failed: {len(written)} characters, need 1-240", file=sys.stderr)
        return 1

    print(f"wrote {entry_path} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
