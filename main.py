#!/usr/bin/env python3
"""One-sentence excuse from the keys that locked themselves inside.

Left beside the spare, the landlord's spare and a key nobody can
identify, the keys panicked, formed a union, and locked the door.
Writes the entry line to /output/entry.txt as UTF-8.
"""

import os
import sys

LINE = "In our defence, you left us beside the spare, the landlord's spare and a key nobody can identify — so we panicked, formed a union, and locked the door."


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
