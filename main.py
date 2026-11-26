#!/usr/bin/env python3
"""One-Line Office Jokes entry writer.

Writes a single original one-line office joke to entry.txt.
No network access. Output directory defaults to /output and can be
overridden with the OUTPUT_DIR environment variable (for local testing).
"""

import os
from pathlib import Path

ENTRY = (
    "After Karen from HR scheduled a 9 a.m. 'quick sync' that ran 94 minutes, "
    "she sent a follow-up email titled 'Great energy!' \u2014 to all 312 employees, "
    "including the CEO she forgot to invite."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"Wrote {entry_path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
