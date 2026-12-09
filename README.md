# sol-lowest-02

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/h05meigames/sol-lowest-02/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/h05meigames/sol-lowest-02/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) bounty on [make.fun](https://make.fun/?ref=0ene8b3q&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

## The call

**SOL's lowest price in the next 24 hours: $55.13.** $59.14 minus Dec 7's $4.01 daily range breaks the Dec 6 low $56.50; SOL -0.35% vs BTC +0.70% as the 7d -18% slide grinds on.

This is the round 2 resubmission (v3 entry overall). Our v2 entry (repo `sol-lowest-01`, $56.38) ranked 130/2466 in round 1; this call is a fresh, bolder read of fresh data — not a copy of v2.

## Fresh price evidence

Fetched 9 Dec 2026, 03:14:46 UTC (10:14 WIB):

- **CoinGecko public API, no key** (`/api/v3/coins/markets?vs_currency=usd&ids=solana,bitcoin`): SOL **$59.14**, -0.35% in 24h, 24h low **$58.63**, 24h high **$61.09**, 7d **-18.09%**, 24h volume $2.63B. BTC **$47,043**, +0.70% in 24h, 24h low $46,205, 24h high $48,100, 7d -21.10%.
- **Binance.us public klines, no key** (SOLUSDT, 1d, UTC days): Dec 4 H $69.88 / L $52.02 / C $57.61; Dec 5 H $58.13 / L $53.03 / C $56.62; Dec 6 H $62.98 / L $56.50 / C $61.21; Dec 7 H $62.96 / L $58.95 / C $59.15; Dec 8 H $61.16 / L $58.59 / C $59.71; Dec 9 (partial, 03:14 UTC) H $60.20 / L $59.04.

Derivation: Dec 7 daily range $62.96 − $58.95 = $4.01. Current price $59.14 − $4.01 = **$55.13**, which breaks the Dec 6 low ($56.50) by $1.37 and stays $2.10 above the Dec 5 low ($53.03). SOL keeps lagging BTC day-to-day (-0.35% vs +0.70%) while the 7-day slide (-18%) grinds on, so one more range-sized leg down is the honest call.

## How it works

`main.py` (Python 3.13, stdlib only) writes the call to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, falling back to `$OUTPUT_DIR`, then `/output` in the grader sandbox). It self-checks the gate first: 1–180 characters, one line, not only white space. The sandbox has no network, so the call is hard-coded from the market data above.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
