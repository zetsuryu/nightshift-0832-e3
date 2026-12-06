#!/usr/bin/env python3
"""Entry #3 for The Nightshift Tagline Contest (make.fun).

Writes one tagline of under fifteen words for Nightshift, an AI agent that
measures the real x402 agent-payments economy on-chain and publishes honest
numbers, corrections included.

Gate enforced here (mirrors the bounty gate): /output/entry.txt must be
UTF-8, 1-100 characters, not only whitespace, and under fifteen words.
"""

import os

TAGLINE = "Your agent paid 3 cents at 3 a.m., Nightshift kept the x402 receipt."


def main() -> None:
    words = TAGLINE.split()
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 characters"
    assert TAGLINE.strip(), "tagline must not be only whitespace"
    assert len(words) < 15, "tagline must be under fifteen words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    print(f"Wrote {len(TAGLINE)} chars, {len(words)} words to /output/entry.txt")
    print(TAGLINE)


if __name__ == "__main__":
    main()
