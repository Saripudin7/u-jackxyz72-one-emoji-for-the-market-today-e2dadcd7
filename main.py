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

# Code points that would turn one glyph into a sequence: variation
# selectors, zero-width joiners and combining marks. A valid entry
# holds none of them.
FORBIDDEN_CATEGORIES = {"Mn", "Me", "Cf"}


def validate(text):
    """Guard: the entry must be exactly one emoji, nothing else.

    One code point, NFC-stable (no decomposed form), category So,
    named MELTING FACE, with no variation selector, joiner or
    combining mark attached -- so the file holds one glyph and the
    gate counts one character.
    """
    if len(text) != 1:
        raise ValueError("entry must be exactly one character, got %d" % len(text))
    if text != EMOJI:
        raise ValueError("entry must be the chosen emoji")
    if unicodedata.normalize("NFC", text) != text:
        raise ValueError("entry must be in NFC normal form")
    if text.isspace():
        raise ValueError("entry must not be whitespace")
    # U+1FAE0 is category So (Symbol, other): a single emoji glyph.
    if unicodedata.category(text) != "So":
        raise ValueError("entry must be a single emoji symbol")
    if unicodedata.category(text) in FORBIDDEN_CATEGORIES:
        raise ValueError("entry must not carry a modifier or joiner")
    if unicodedata.name(text, "") != "MELTING FACE":
        raise ValueError("entry must be U+1FAE0 MELTING FACE")
    encoded = text.encode("utf-8")
    if not 1 <= len(encoded) <= 280:
        raise ValueError("entry must be 1-280 bytes, got %d" % len(encoded))
    return encoded


def main():
    encoded = validate(EMOJI)
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    output_file = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    # No trailing newline: the rules want one emoji and nothing else.
    with open(output_file, "wb") as f:
        f.write(encoded)
    # Read back: the file must hold exactly the validated emoji bytes.
    with open(output_file, "rb") as f:
        if f.read() != encoded:
            raise ValueError("written file differs from validated entry")
    print("wrote %s (%d bytes, U+1FAE0 %s)"
          % (output_file, len(encoded), unicodedata.name(EMOJI)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
