---
type: forecast
updated: 2026-12-09T12:33:28+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $48,560.24 at 2026-12-09 12:00 UTC
**next hour** (2026-12-09 13:00 UTC): $47,500: 98% · $47,750: 96% · $48,000: 92% · $48,250: 82% · $48,500: 58% · $48,750: 29% · $49,000: 12% · $49,250: 5% · $49,500: 3%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $45,000: 98% · $46,000: 95% · $47,000: 88% · $48,000: 71% · $49,000: 38% · $50,000: 16% · $51,000: 7% · $52,000: 3% · $53,000: 2%

**one week** (2026-12-16 12:00 UTC): $33,750: 99% · $37,500: 99% · $41,250: 96% · $45,000: 86% · $48,750: 51% · $52,500: 19% · $56,250: 7% · $60,000: 2% · $63,750: 1%

## Ether: $1,442.13 at 2026-12-09 12:00 UTC
**next hour** (2026-12-09 13:00 UTC): $1,400: 99% · $1,410: 98% · $1,420: 95% · $1,430: 87% · $1,440: 60% · $1,450: 23% · $1,460: 7% · $1,470: 3% · $1,480: 1%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,320: 99% · $1,350: 97% · $1,380: 94% · $1,410: 83% · $1,440: 55% · $1,470: 24% · $1,500: 10% · $1,530: 4% · $1,560: 2%

**one week** (2026-12-16 12:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 88% · $1,430: 59% · $1,540: 23% · $1,650: 9% · $1,760: 4% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'fee', 'settled_utc', 'profit', 'contrac).
- 224 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.0695, forecaster 0.1614.
- If the forecaster had bought whenever it disagreed by more than the fee: 213 trades, -6.2 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
