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


def validate(entry):
    """Form first: exactly three alert words, then a parenthetical reason."""
    assert entry == entry.strip(), "entry must not have surrounding space"
    assert "\n" not in entry, "entry must be a single line"
    assert 0 < len(entry) <= GATE_MAX_CHARS, "entry must fit the 140-char gate"
    alert, sep, reason = entry.partition(" (")
    assert sep and reason.endswith(")"), "entry needs a parenthetical reason"
    assert len(alert.split()) == 3, "alert must be exactly three words"
    assert len(reason) > 1, "parenthetical reason must not be empty"


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back so a silent write failure cannot pass unnoticed.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        assert fh.read().rstrip("\n") == ENTRY


if __name__ == "__main__":
    main()
