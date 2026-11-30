#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt (program/v1 harness).
"""
import os
import sys
from pathlib import Path

ENTRY = (
    "fix: prod broke Monday morning because the health check "
    "I added to prevent exactly this is what took it down"
)


def validate(text: str) -> None:
    """Gate check: UTF-8 text, 1-200 chars, not only whitespace, one line.

    Plus rubric-shaped checks: reads as a conventional git commit message
    (fix: prefix), names Monday morning and production breaking, is a single
    sentence with no trailing period and no wasted clauses.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if len(text) != len(text.encode("utf-8").decode("utf-8")):
        raise ValueError("entry is not valid UTF-8 text")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.startswith("fix: "):
        raise ValueError("entry must read as a git commit message (fix: prefix)")
    if "Monday morning" not in text:
        raise ValueError("entry must name Monday morning")
    if "prod" not in text:
        raise ValueError("entry must name production breaking")
    if text.count(".") > 0:
        raise ValueError("entry must be one sentence with no trailing period")
    if len(text.split()) > 25:
        raise ValueError("entry is too wordy to land in one glance")


def main() -> int:
    validate(ENTRY)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
