---
type: forecast
updated: 2026-12-10T18:33:37+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,461.94 at 2026-12-10 18:00 UTC
**next hour** (2026-12-10 19:00 UTC): $46,500: 98% · $46,750: 97% · $47,000: 92% · $47,250: 78% · $47,500: 45% · $47,750: 17% · $48,000: 6% · $48,250: 3% · $48,500: 2%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $44,250: 100% · $45,000: 99% · $45,750: 97% · $46,500: 91% · $47,250: 65% · $48,000: 21% · $48,750: 6% · $49,500: 2% · $50,250: 1%

**one week** (2026-12-17 18:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 94% · $45,000: 79% · $48,750: 39% · $52,500: 14% · $56,250: 5% · $60,000: 2% · $63,750: 1%

## Ether: $1,467.80 at 2026-12-10 18:00 UTC
**next hour** (2026-12-10 19:00 UTC): $1,430: 99% · $1,440: 98% · $1,450: 95% · $1,460: 82% · $1,470: 40% · $1,480: 11% · $1,490: 3% · $1,500: 2% · $1,510: 1%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $1,380: 99% · $1,400: 98% · $1,420: 95% · $1,440: 88% · $1,460: 65% · $1,480: 29% · $1,500: 10% · $1,520: 4% · $1,540: 2%

**one week** (2026-12-17 18:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 91% · $1,430: 68% · $1,540: 30% · $1,650: 12% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'settled_utc', 'fee', 'side', 'placed_ut).
- 798 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1187, forecaster 0.1736.
- If the forecaster had bought whenever it disagreed by more than the fee: 701 trades, +0.4 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
