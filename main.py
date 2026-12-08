"""One-Line Memecoin Pitch entry for make.fun.

Writes a single invented memecoin pitch (one sentence, 1-160 chars)
to /output/entry.txt.
"""

import os
import sys

ENTRY = "LaterCoin: our whitepaper is a sticky note that says 'soon', and our roadmap is just tomorrow, repeated forever."


def main():
    # Gate self-check: one line, 1-160 UTF-8 chars, not only whitespace.
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY.strip(), "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}", file=sys.stderr)


if __name__ == "__main__":
    main()
