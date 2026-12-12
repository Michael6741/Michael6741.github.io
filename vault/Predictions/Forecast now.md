---
type: forecast
updated: 2026-12-12T18:33:45+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,872.08 at 2026-12-12 18:00 UTC
**next hour** (2026-12-12 19:00 UTC): $46,750: 100% · $47,000: 99% · $47,250: 98% · $47,500: 95% · $47,750: 76% · $48,000: 24% · $48,250: 5% · $48,500: 2% · $48,750: 1%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $45,000: 100% · $45,750: 100% · $46,500: 98% · $47,250: 91% · $48,000: 38% · $48,750: 5% · $49,500: 1% · $50,250: 0% · $51,000: 0%

**one week** (2026-12-19 18:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 95% · $45,000: 81% · $48,750: 44% · $52,500: 17% · $56,250: 6% · $60,000: 2% · $63,750: 1%

## Ether: $1,462.94 at 2026-12-12 18:00 UTC
**next hour** (2026-12-12 19:00 UTC): $1,420: 100% · $1,430: 100% · $1,440: 99% · $1,450: 96% · $1,460: 71% · $1,470: 13% · $1,480: 2% · $1,490: 1% · $1,500: 0%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $1,380: 100% · $1,400: 99% · $1,420: 98% · $1,440: 92% · $1,460: 60% · $1,480: 14% · $1,500: 3% · $1,520: 1% · $1,540: 0%

**one week** (2026-12-19 18:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 90% · $1,430: 66% · $1,540: 29% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'payout', 'floor', 'settled_utc', 'serie).
- 2198 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1162, forecaster 0.1492.
- If the forecaster had bought whenever it disagreed by more than the fee: 1848 trades, -1.5 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
