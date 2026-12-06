#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry: one line, spoken by the machine itself.

The joke lives in the overhead nobody brags about: fault tolerance.
A useful quantum computer spends most of its qubits not computing,
but checking up on the few logical qubits that are.
"""

import os
import sys

LINE = (
    "Most of me is error correction \u2014 a vast support staff keeping "
    "a few logical qubits from forgetting the answer mid-sentence."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text: str) -> None:
    if len(text) < 1 or not text.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
