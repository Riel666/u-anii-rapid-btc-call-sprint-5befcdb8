#!/usr/bin/env python3
"""One-line Bitcoin price call for the Rapid BTC Call Sprint: Bitcoin
retests $42,000 before Monday — the $3.62B liquidation flush cleared
the longs, but a record $716M of ETF outflows says institutions are
still selling. Writes the call to /output/entry.txt. Standard library
only, no network, deterministic: the same bytes are written on every run.
"""

import os

CALL = "Bitcoin retests $42,000 before Monday: the $3.62B liquidation flush cleared the longs, but a record $716M of ETF outflows says institutions are still selling."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
