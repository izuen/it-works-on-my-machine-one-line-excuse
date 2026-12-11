#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single-line excuse (at most 200 characters) to /output/entry.txt.
"""

import os

LINE = (
    "because at 3 a.m. the undocumented env var CACHE_BUST=maybe expired "
    "mid-demo, the CDN served yesterday's build, and the client watched me "
    "blame the hotel Wi-Fi like it owed me money."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
