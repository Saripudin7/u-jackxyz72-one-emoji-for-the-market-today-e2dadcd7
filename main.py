#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to entry.txt: U+1FAE0 MELTING FACE.

Why this emoji, 6 December 2026: Bitcoin just suffered a record
capitulation day -- roughly $4B liquidated in 24 hours, BTC down about
25% in a week to ~$43k after touching ~$40.8k, Fear & Greed at 8
(Extreme Fear). Portfolios, longs and confidence are all melting at
once. The melting face says it in one glyph: everything is melting,
including the person watching it.

SPDX-License-Identifier: MIT
"""

import os
import sys
import unicodedata

# U+1FAE0 MELTING FACE -- the single emoji for the market today.
EMOJI = "\U0001FAE0"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Guard: the entry must be exactly one emoji, nothing else."""
    if len(text) != 1:
        raise ValueError("entry must be exactly one character, got %d" % len(text))
    if text != EMOJI:
        raise ValueError("entry must be the chosen emoji")
    if text.isspace():
        raise ValueError("entry must not be whitespace")
    # U+1FAE0 is category So (Symbol, other): a single emoji glyph.
    if unicodedata.category(text) != "So":
        raise ValueError("entry must be a single emoji symbol")
    encoded = text.encode("utf-8")
    if not 1 <= len(encoded) <= 280:
        raise ValueError("entry must be 1-280 bytes, got %d" % len(encoded))
    return encoded


def main():
    encoded = validate(EMOJI)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline: the rules want one emoji and nothing else.
    with open(OUTPUT_FILE, "wb") as f:
        f.write(encoded)
    print("wrote %s (%d bytes)" % (OUTPUT_FILE, len(encoded)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
