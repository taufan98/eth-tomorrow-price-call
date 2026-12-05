"""ETH Tomorrow price call for the make.fun bounty
"ETH Tomorrow: Sharpest Price Call Wins $3".

Writes one short ETH forecast for 2026-12-06 to /output/entry.txt.
Deterministic: no network, no randomness, no clock reads at runtime.
The call was anchored on a live ETH price fetched at build time
(CoinGecko $1,303.56 / Coinbase $1,309.83, 2026-12-05 16:59 UTC).
"""

import os

ENTRY = (
    "Call: ETH $1,380 by end of Dec 6 (from $1,303.56 at 16:59 UTC Dec 5). "
    "Thesis: the 19% flush to $1,263 cleared about $604M of leveraged longs "
    "and left 14-day RSI at 23.4, oversold for only the third time on record "
    "- forced selling is exhausted, not orderly. With $1,300 defended into "
    "the close, dip buyers and short-covering have a clean runway back toward "
    "$1,380, the level ETH held before the late-Friday break. "
    "Invalidation: a daily close below $1,280 - that would mean $1,300 "
    "failed and the flush is resuming, not reversing."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
