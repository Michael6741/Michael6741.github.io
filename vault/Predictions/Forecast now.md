---
type: forecast
updated: 2026-12-11T13:33:57+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,727.39 at 2026-12-11 13:00 UTC
**next hour** (2026-12-11 14:00 UTC): $45,750: 98% · $46,000: 96% · $46,250: 91% · $46,500: 77% · $46,750: 48% · $47,000: 21% · $47,250: 8% · $47,500: 4% · $47,750: 2%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $43,000: 99% · $44,000: 97% · $45,000: 92% · $46,000: 77% · $47,000: 42% · $48,000: 15% · $49,000: 6% · $50,000: 2% · $51,000: 1%

**one week** (2026-12-18 13:00 UTC): $30,000: 100% · $33,750: 99% · $37,500: 98% · $41,250: 93% · $45,000: 73% · $48,750: 33% · $52,500: 12% · $56,250: 4% · $60,000: 2%

## Ether: $1,451.91 at 2026-12-11 13:00 UTC
**next hour** (2026-12-11 14:00 UTC): $1,410: 99% · $1,420: 98% · $1,430: 95% · $1,440: 86% · $1,450: 58% · $1,460: 24% · $1,470: 8% · $1,480: 3% · $1,490: 2%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,320: 99% · $1,350: 98% · $1,380: 96% · $1,410: 88% · $1,440: 68% · $1,470: 31% · $1,500: 12% · $1,530: 5% · $1,560: 2%

**one week** (2026-12-18 13:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 89% · $1,430: 63% · $1,540: 26% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'floor', 'our_p', 'series', 'fee', 'side).
- 1274 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1336, forecaster 0.1674.
- If the forecaster had bought whenever it disagreed by more than the fee: 1071 trades, -0.7 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
