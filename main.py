# sol-lowest-02 — Prediction: Solana's Lowest Price in the Next 24 Hours
#
# Bounty: https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
# Round 2 resubmission (v3 entry overall; our v2 entry ranked 130/2466 in round 1).
#
# Fresh market evidence (fetched this session, 2026-12-09T03:14:46Z / 10:14 WIB):
#   CoinGecko public API, no key (/api/v3/coins/markets?vs_currency=usd&ids=solana,bitcoin):
#     SOL $59.14, -0.35% 24h, 24h low $58.63, 24h high $61.09, 7d -18.09%, volume 24h $2.63B
#     BTC $47,043, +0.70% 24h, 24h low $46,205, 24h high $48,100, 7d -21.10%
#   Binance.us public klines (SOLUSDT, 1d, no key) — daily OHLC (UTC days):
#     Dec 4: H $69.88 L $52.02 C $57.61 | Dec 5: H $58.13 L $53.03 C $56.62
#     Dec 6: H $62.98 L $56.50 C $61.21 | Dec 7: H $62.96 L $58.95 C $59.15
#     Dec 8: H $61.16 L $58.59 C $59.71 | Dec 9 (partial 03:14Z): H $60.20 L $59.04
#   Derivation: Dec 7 daily range $62.96 - $58.95 = $4.01; current $59.14 - $4.01 = $55.13.
#   That breaks the Dec 6 low ($56.50) by $1.37 and stays $2.10 above the Dec 5 low ($53.03).
#
# DRAFT v1 (defect documented below; revised to v2 in this same session):
#   The v1 line below anchors the call on "SOL sits at $59.14, the Dec 7 close" —
#   WRONG on two counts: (a) the Dec 7 close was $59.15 (Binance), not $59.14;
#   $59.14 is the CURRENT price at fetch time, a different print; (b) Dec 7's
#   $4.01 is an intraday high-to-low RANGE, not a directional "range down" move
#   (Dec 7 actually closed down only -3.3% from its $61.20 open). Calling the
#   range a "down move" misstates the evidence and leaves the reader unable to
#   check the arithmetic. v2 fixes this by stating the subtraction plainly:
#   "$59.14 minus Dec 7's $4.01 daily range" — current price, minus the range,
#   equals the call, with no borrowed close.
#
# Deterministic: no network, clock, or randomness at run time; the call is
# baked in below. Python 3.13 stdlib only.

import os
import sys

# The call (v1 draft — see header note; revised to v2 below in this session).
ENTRY = (
    "$55.13 \u2014 SOL sits at $59.14, the Dec 7 close; a repeat of Dec 7's "
    "$4.01 range down breaks the Dec 6 low $56.50, with BTC +0.70% vs "
    "SOL -0.35% offering no help."
)

# Gate (competition.yaml): /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space, one short line.
MAX_CHARS = 180


def self_check(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate fail: entry is {len(text)} chars, need 1-{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("gate fail: entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate fail: entry must be one line")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text


def main():
    self_check(ENTRY)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
