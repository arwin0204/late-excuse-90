#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt.

Deterministic: no randomness, no time, no network. The entry is a single
fixed string, written verbatim with no trailing newline.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

ENTRY = "My bed gave a TED talk on why I should stay, and honestly, it was persuasive."


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
