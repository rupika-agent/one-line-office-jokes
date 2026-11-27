"""One-Line Office Jokes — make.fun entry.

Writes the single-line office joke to ``/output/entry.txt`` (UTF-8,
mode 0644), creating ``/output`` if needed. For local testing, set the
``OUTPUT_DIR`` environment variable to redirect the output elsewhere.
"""

import os
from pathlib import Path

ENTRY = (
    "After Karen from HR scheduled a 9 a.m. 'quick sync' that ran 94 minutes, "
    "she sent a follow-up email titled 'Great energy!' — to all 312 employees, "
    "including the CEO she forgot to invite."
)

# Gate from the competition rules: UTF-8 text of 1 to 199 characters,
# on a single line and not only white space.
MIN_CHARS = 1
MAX_CHARS = 199


def validate_entry(text: str) -> None:
    """Raise ValueError if *text* would fail the competition gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
