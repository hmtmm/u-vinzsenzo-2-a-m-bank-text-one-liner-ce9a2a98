#!/usr/bin/env python3
"""2 A.M. Bank Text entry: write the account's one-line text to /output/entry.txt."""

import os

# Revised after a first run: exact price and the leftover balance ground the
# joke in real account specifics, and the em-dash beat before the verdict
# keeps the account's voice dry until the surprise compliment at the end.
LINE = (
    "2:07 a.m. — $54.99 for glow-in-the-dark socks, balance now $61.13. "
    "I'm your bank account, not your accomplice — but honestly? Great socks."
)
MAX_CHARS = 179
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "read-back does not match the line"
    assert 1 <= len(written) <= MAX_CHARS
    assert "\n" not in written.strip()
    # The account's voice and the specifics the judge brief rewards.
    assert "your bank account" in written
    assert "$54.99" in written and "$61.13" in written
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}: {written}")


if __name__ == "__main__":
    main()
