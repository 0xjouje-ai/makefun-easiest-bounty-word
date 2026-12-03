#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word.

Writes exactly one word and nothing else to /output/entry.txt.
The word: defenestration — the act of throwing someone (or something)
out of a window. Funny, strange, powerful, and it stands alone.
"""

import os

WORD = "defenestration"


def main() -> None:
    word = WORD.strip()
    # Exactly one word: no spaces, no newline, inside the 1-280 gate.
    assert word and " " not in word and "\n" not in word, "entry must be one word"
    assert 1 <= len(word) <= 280, f"entry is {len(word)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(word)


if __name__ == "__main__":
    main()
