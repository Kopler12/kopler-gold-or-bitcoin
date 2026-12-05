#!/usr/bin/env python3
"""Gold or Bitcoin, one year out - entry writer.

Writes the one-line pick to /output/entry.txt and self-checks the
competition gate (UTF-8 text, 1-140 chars, not only whitespace) first.
"""

import os

# The line faces its own pick's worst case first (a halving rout), so the
# supply argument has to earn the pick instead of just asserting it.
ENTRY = "Bitcoin: issuance near 0.8% while gold prices pull new mines online - it can halve in a rout and still outrun gold's supply-led ceiling."


def main():
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
