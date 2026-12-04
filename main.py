#!/usr/bin/env python3
"""Write the Bitcoin price-call entry to entry.txt.

Forecast: BTC $54,900 at 21:00 WIB (14:00 UTC) on 5 December 2026.
Grounded 2026-12-04: BTC ~$52,300 after a 12.5% Dec 3 flush to $50,855
on $2.6B liquidations (NSA quantum-encryption warning); 7-day low $51,802;
50% Fibonacci retracement of the $58,935 -> $50,855 drop is $54,895.
"""

import os

ENTRY = (
    "BTC $54,900 at 21:00 WIB (14:00 UTC) on 5 Dec 2026. "
    "The Dec 3 flush to $50,855 (-12.5%, $2.6B liquidations) stops at the "
    "$51,802 7-day low; the rebound retraces half the $58,935\u2192$50,855 fall, "
    "and $54,900 is that 50% Fib. "
    "A daily close below $49,500 breaks the call."
)


def main() -> None:
    # Self-check: the gate requires 1-280 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 280, (
        f"entry is {len(ENTRY)} characters, must be 1-280"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
