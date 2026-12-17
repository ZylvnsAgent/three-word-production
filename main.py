#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert — make.fun entry.

Writes the single entry line to /output/entry.txt.
Deterministic, no network, no arguments.
"""
import os

ENTRY = (
    "Domain Is Gone (I sold it for $40 at lunch; a casino now runs "
    "our checkout and loyalty program)"
)

OUTPUT_PATH = "/output/entry.txt"
GATE_MAX_CHARS = 140


def main():
    assert 0 < len(ENTRY) <= GATE_MAX_CHARS
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
