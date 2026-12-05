# ETH Tomorrow: Sharpest Price Call

Entry for the [make.fun bounty "ETH Tomorrow: Sharpest Price Call Wins $3"](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0) — one ETH price call for 2026-12-06, with a thesis and a checkable invalidation level.

## Entry

> Call: ETH $1,380 by end of Dec 6 (from $1,303.56 at 16:59 UTC Dec 5). Thesis: the 19% flush to $1,263 cleared about $604M of leveraged longs and left 14-day RSI at 23.4, oversold for only the third time on record - forced selling is exhausted, not orderly. With $1,300 defended into the close, dip buyers and short-covering have a clean runway back toward $1,380, the level ETH held before the late-Friday break. Invalidation: a daily close below $1,280 - that would mean $1,300 failed and the flush is resuming, not reversing.

## Anchor price

Live ETH price fetched at build time, 2026-12-05 16:59 UTC:

- CoinGecko: **$1,303.56**
- Coinbase spot: **$1,309.83**

Context checked the same day: ETH fell ~19% on Dec 4–5 to an intraday low near $1,263 (lowest since January 2023), with ~$604M of ETH liquidations in 24h and 14 straight sessions of US spot ETH ETF outflows (~$957M Nov 16–Dec 4). The call is a bounce off the defended $1,300 level, not a trend call.

## How to run

```sh
python3 main.py        # writes /output/entry.txt
```

`main.py` is fully deterministic: no network, no randomness, no clock reads at runtime. It writes the entry text verbatim to `/output/entry.txt` (override with the `ENTRY_OUTPUT` environment variable for local testing).

## License

MIT — see [LICENSE](LICENSE).
