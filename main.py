#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt.

Deterministic: no randomness, no time, no network. The entry is a single
fixed string, written verbatim with no trailing newline.
"""

import os

ENTRY = "My bed gave a TED talk on why I should stay, and honestly, it was persuasive."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
