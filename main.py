#!/usr/bin/env python3
"""SOL SCOUT: the daily Solana research formula.

Prints the entry text byte-identically to stdout and writes the exact
same bytes to /output/entry.txt (the file the make.fun gate checks).
"""

import os
import sys

ENTRY = (
    "SOL SCOUT \u2014 runs 06:05 UTC daily. 1) Pull Birdeye price/volume, "
    "Helius on-chain flows and new mints, Dexscreener new pairs, "
    "LunarCrush social sentiment. 2) GPT-4o-mini scores each mover; flag "
    "when 24h volume +150% AND holders +5% AND 3+ whale buys over $10k. "
    "3) Telegram alert: 06:15 UTC digest plus instant flag; dedupe by "
    "mint+signal hash, 6h cooldown, max 5 alerts/day. 4) Guard: retry 3x, "
    "cache last-good data, skip and log loudly on a missing feed, never "
    "alert on stale data; Sunday review retunes thresholds."
)


def main() -> None:
    data = ENTRY.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as f:
            f.write(data)
    except OSError as exc:  # local run without a writable /output: still print
        print(f"warning: could not write /output/entry.txt: {exc}",
              file=sys.stderr)
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
