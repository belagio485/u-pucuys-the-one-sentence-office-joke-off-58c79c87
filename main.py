#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, a single sentence under 200
characters, to /output/entry.txt. No input, no network, no secrets:
the joke is a constant in this file, so every run is byte-identical.
"""

import os
import sys

JOKE = (
    "The office printer jammed on page two of my resignation letter, "
    "HR framed the error page as a cry for help, "
    "and my boss promoted the printer."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text):
    """Check the line against the competition gate before writing it."""
    if not text or text != text.strip():
        return "entry must not be empty or padded with whitespace"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
    if text.count(".") != 1 or not text.endswith("."):
        return "entry must be exactly one sentence"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if any(ord(ch) < 32 for ch in text):
        return "entry must not contain control characters"
    return None


def main():
    error = validate(JOKE)
    if error:
        print(f"gate check failed: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    print(f"wrote {len(JOKE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
