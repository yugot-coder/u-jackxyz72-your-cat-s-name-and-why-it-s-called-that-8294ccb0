#!/usr/bin/env python3
"""make.fun entry: Your Cat's Name and Why It's Called That.

Writes exactly one line to /output/entry.txt: a cat's name plus the real
reason for it, in a single sweep.
"""

import sys
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# One line, ~120-200 chars. A specific absurd habit, not a generic name.
ENTRY_TEXT = (
    "Socks, because every night he fishes exactly one sock out of the "
    "laundry and drowns it in his water bowl, like a priest baptizing "
    "the lost."
)


def _validate(path: Path) -> str:
    """Re-read the output file and verify the gate strictly.

    Rules: UTF-8, 1-280 characters, exactly one line (no newline inside),
    not whitespace-only. Hard-fail (non-zero exit) on any violation.
    """
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"VALIDATION FAILED: output is not valid UTF-8: {exc}")
    if not (1 <= len(text) <= 280):
        raise SystemExit(
            f"VALIDATION FAILED: length {len(text)} chars, must be 1-280"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("VALIDATION FAILED: output must be a single line")
    if not text.strip():
        raise SystemExit("VALIDATION FAILED: output is only whitespace")
    return text


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")
    text = _validate(OUTPUT_PATH)
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
