---
type: forecast
updated: 2026-12-10T15:33:31+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,855.98 at 2026-12-10 15:00 UTC
**next hour** (2026-12-10 16:00 UTC): $46,750: 97% · $47,000: 94% · $47,250: 89% · $47,500: 80% · $47,750: 61% · $48,000: 38% · $48,250: 20% · $48,500: 10% · $48,750: 6%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $45,000: 98% · $45,750: 95% · $46,500: 89% · $47,250: 75% · $48,000: 47% · $48,750: 22% · $49,500: 10% · $50,250: 5% · $51,000: 2%

**one week** (2026-12-17 15:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 95% · $45,000: 81% · $48,750: 44% · $52,500: 17% · $56,250: 6% · $60,000: 2% · $63,750: 1%

## Ether: $1,462.75 at 2026-12-10 15:00 UTC
**next hour** (2026-12-10 16:00 UTC): $1,420: 98% · $1,430: 96% · $1,440: 91% · $1,450: 81% · $1,460: 59% · $1,470: 32% · $1,480: 14% · $1,490: 7% · $1,500: 4%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $1,350: 99% · $1,380: 97% · $1,410: 93% · $1,440: 79% · $1,470: 42% · $1,500: 16% · $1,530: 5% · $1,560: 2% · $1,590: 1%

**one week** (2026-12-17 15:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 90% · $1,430: 66% · $1,540: 29% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'settled_utc', 'series', 'cost', 'placed).
- 756 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1211, forecaster 0.1722.
- If the forecaster had bought whenever it disagreed by more than the fee: 660 trades, +0.6 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
