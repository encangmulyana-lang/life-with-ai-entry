#!/usr/bin/env python3
"""Write a one-line entry about life with AI to the make.fun output dir."""

import os
import sys
from pathlib import Path

ENTRY = (
    "My AI assistant can write a novel in seconds, then stops "
    "mid-sentence until I press 'continue' like I'm winding up a toy."
)


def validate(text: str) -> str:
    """Return the cleaned entry, raising ValueError if it breaks the rules."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(cleaned)}")
    return cleaned


def main() -> int:
    try:
        entry = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write via a temp file, then rename, so entry.txt is never half-written.
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(entry + "\n", encoding="utf-8")
    tmp_path.replace(output_dir / "entry.txt")
    print(f"wrote entry.txt ({len(entry)} chars) to {output_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
