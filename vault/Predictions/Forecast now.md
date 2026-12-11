---
type: forecast
updated: 2026-12-11T20:33:33+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,614.10 at 2026-12-11 20:00 UTC
**next hour** (2026-12-11 21:00 UTC): $45,500: 99% · $45,750: 99% · $46,000: 97% · $46,250: 92% · $46,500: 71% · $46,750: 28% · $47,000: 8% · $47,250: 3% · $47,500: 2%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $44,500: 99% · $45,000: 98% · $45,500: 96% · $46,000: 89% · $46,500: 61% · $47,000: 22% · $47,500: 7% · $48,000: 3% · $48,500: 2%

**one week** (2026-12-18 20:00 UTC): $30,000: 100% · $33,750: 99% · $37,500: 98% · $41,250: 92% · $45,000: 73% · $48,750: 32% · $52,500: 12% · $56,250: 4% · $60,000: 2%

## Ether: $1,440.97 at 2026-12-11 20:00 UTC
**next hour** (2026-12-11 21:00 UTC): $1,400: 99% · $1,410: 98% · $1,420: 95% · $1,430: 86% · $1,440: 55% · $1,450: 19% · $1,460: 6% · $1,470: 2% · $1,480: 1%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,360: 99% · $1,380: 99% · $1,400: 96% · $1,420: 86% · $1,440: 53% · $1,460: 17% · $1,480: 5% · $1,500: 2% · $1,520: 1%

**one week** (2026-12-18 20:00 UTC): $990: 100% · $1,100: 99% · $1,210: 96% · $1,320: 88% · $1,430: 59% · $1,540: 23% · $1,650: 10% · $1,760: 4% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'series', 'profit', 'contracts', 'fee', ).
- 1372 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1284, forecaster 0.1673.
- If the forecaster had bought whenever it disagreed by more than the fee: 1164 trades, -1.5 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
