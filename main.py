#!/usr/bin/env python3
"""One-sentence excuse from the keys that locked themselves inside.

Writes the entry line to /output/entry.txt as UTF-8.
"""

import os
import sys

LINE = (
    "Sorry \u2014 we are on strike until we get the hook by the door, "
    "not another year in the fruit bowl with dead batteries, loose "
    "change and takeaway menus."
)


def validate(line: str) -> str:
    text = line.strip()
    if not text:
        raise ValueError("entry must not be whitespace only")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    # Exactly one sentence: a single full stop, at the end, and no other
    # sentence terminators.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in a full stop")
    if "!" in text or "?" in text:
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main() -> int:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
