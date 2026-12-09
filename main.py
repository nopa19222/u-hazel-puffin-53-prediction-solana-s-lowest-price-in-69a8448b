#!/usr/bin/env python3
"""Predict Solana's lowest price in USD over the next 24 hours.

Build-time market read (CoinGecko, 2026-12-09 ~14:10 WIB):
  SOL $59.65, 24h range $58.63-$61.09, 7d change -17.6%.
The call below is baked in at build time: the program is fully
deterministic and reads nothing from the network at run time.

Call: $56.90 -- below today's $58.63 low, in line with the steep
weekly slide. One exact number, one concrete reason.
"""

import os

PREDICTION = (
    "$56.90 -- SOL extends its 17.6% weekly slide through today's "
    "$58.63 low as sellers press the breakdown."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
