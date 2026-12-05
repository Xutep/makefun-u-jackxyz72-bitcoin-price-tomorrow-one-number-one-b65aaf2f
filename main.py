#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single Bitcoin price call for the Binance BTC/USDT daily close
at 00:00 UTC on 7 December 2026 (the day after the entry deadline) to
/output/entry.txt: one exact price plus one sentence of reasoning.

The call is fixed at build time from market data observed on 5 Dec 2026:
BTC had just flushed about 18% in 24 hours to a $40,700 low and was
trading near $42,400. The program is deterministic and stdlib-only; it
performs no network access, so it runs identically in the sandbox.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $44,000 on 7 December. "
    "The $40,700 flush low held, so dip buyers reclaim "
    "that breakdown level into the daily close."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry text must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
