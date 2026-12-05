#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single line in the voice of the rice cooker to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt):
the patient machine on the counter, after six years of keeping
the rice warm while its owner burns toast three feet away,
finally delivers its verdict.

Deterministic, no network, no dependencies. The line is written
exactly as stored: no trailing newline is added, so the entry file
contains the single line and nothing else.
"""

import os

ENTRY = "I've kept your rice warm for six years while you burned toast three feet from me \u2014 and I'm the simple one in this kitchen."
OUTPUT_FILENAME = "entry.txt"
FALLBACK_DIR = "/output"


def output_dir() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry must be 1-140 characters")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
