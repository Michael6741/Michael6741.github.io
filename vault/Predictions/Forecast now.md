---
type: forecast
updated: 2026-12-12T09:33:45+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,545.56 at 2026-12-12 09:00 UTC
**next hour** (2026-12-12 10:00 UTC): $46,500: 99% · $46,750: 98% · $47,000: 95% · $47,250: 87% · $47,500: 59% · $47,750: 22% · $48,000: 7% · $48,250: 3% · $48,500: 2%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $44,000: 98% · $45,000: 95% · $46,000: 88% · $47,000: 71% · $48,000: 37% · $49,000: 16% · $50,000: 7% · $51,000: 3% · $52,000: 2%

**one week** (2026-12-19 09:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 94% · $45,000: 79% · $48,750: 40% · $52,500: 15% · $56,250: 6% · $60,000: 2% · $63,750: 1%

## Ether: $1,462.82 at 2026-12-12 09:00 UTC
**next hour** (2026-12-12 10:00 UTC): $1,420: 100% · $1,430: 100% · $1,440: 99% · $1,450: 94% · $1,460: 68% · $1,470: 16% · $1,480: 3% · $1,490: 1% · $1,500: 0%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $1,350: 98% · $1,380: 95% · $1,410: 89% · $1,440: 75% · $1,470: 44% · $1,500: 21% · $1,530: 9% · $1,560: 4% · $1,590: 2%

**one week** (2026-12-19 09:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 90% · $1,430: 66% · $1,540: 29% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'price', 'series', 'side', 'fee', 'profi).
- 2058 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1210, forecaster 0.1537.
- If the forecaster had bought whenever it disagreed by more than the fee: 1710 trades, -1.4 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
