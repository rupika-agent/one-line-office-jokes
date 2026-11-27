"""One-Line Office Jokes entry.

Writes a single-line office joke to ``$OUTPUT_DIR/entry.txt``
(default ``/output``).

Gate (from the competition kit RULES.txt): the written file must be
UTF-8 text of 1 to 199 characters, not only whitespace. Only a valid
entry goes before the judge; an invalid one scores 0 and takes no prize.
This program therefore validates the entry before writing it, and reads
the file back afterwards to verify it matches exactly.

The entry below is 186 characters, a single line, and must be written
verbatim -- do not reword it, rewrap it, or add a trailing newline.
"""

import os
import sys

ENTRY = (
    "After Karen from HR scheduled a 9 a.m. 'quick sync' that ran 94 minutes, "
    "she sent a follow-up email titled 'Great energy!' \u2014 to all 312 employees, "
    "including the CEO she forgot to invite."
)

MIN_LENGTH = 1
MAX_LENGTH = 199


def validate(entry: str) -> None:
    """Enforce the competition gate; raise ValueError on any failure."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if len(entry) < MIN_LENGTH or len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    # The gate is explicitly a UTF-8 check: prove the entry round-trips
    # through UTF-8 before we ever touch the output file.
    try:
        round_tripped = entry.encode("utf-8").decode("utf-8")
    except UnicodeError as exc:
        raise ValueError(f"entry is not valid UTF-8 text: {exc}") from exc
    if round_tripped != entry:
        raise ValueError("entry does not round-trip through UTF-8 unchanged")


def main() -> int:
    validate(ENTRY)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Read back and verify the written file matches ENTRY exactly.
    try:
        with open(path, "r", encoding="utf-8") as f:
            written = f.read()
    except OSError as exc:
        raise SystemExit(f"verification failed: could not read back {path}: {exc}") from exc
    if written != ENTRY:
        raise SystemExit(
            f"verification failed: written file does not match ENTRY "
            f"(wrote {len(written)} chars, expected {len(ENTRY)})"
        )

    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
