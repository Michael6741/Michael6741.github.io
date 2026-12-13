---
type: forecast
updated: 2026-12-13T16:33:45+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,828.33 at 2026-12-13 16:00 UTC
**next hour** (2026-12-13 17:00 UTC): $46,750: 100% · $47,000: 99% · $47,250: 98% · $47,500: 93% · $47,750: 67% · $48,000: 20% · $48,250: 5% · $48,500: 2% · $48,750: 1%

**next 00:00 UTC close** (2026-12-14 00:00 UTC): $45,000: 99% · $45,750: 97% · $46,500: 92% · $47,250: 78% · $48,000: 43% · $48,750: 16% · $49,500: 6% · $50,250: 2% · $51,000: 1%

**one week** (2026-12-20 16:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 95% · $45,000: 81% · $48,750: 44% · $52,500: 17% · $56,250: 6% · $60,000: 2% · $63,750: 1%

## Ether: $1,480.73 at 2026-12-13 16:00 UTC
**next hour** (2026-12-13 17:00 UTC): $1,440: 100% · $1,450: 99% · $1,460: 98% · $1,470: 92% · $1,480: 55% · $1,490: 11% · $1,500: 3% · $1,510: 1% · $1,520: 0%

**next 00:00 UTC close** (2026-12-14 00:00 UTC): $1,350: 100% · $1,380: 99% · $1,410: 97% · $1,440: 90% · $1,470: 68% · $1,500: 27% · $1,530: 9% · $1,560: 3% · $1,590: 1%

**one week** (2026-12-20 16:00 UTC): $960: 100% · $1,080: 99% · $1,200: 97% · $1,320: 92% · $1,440: 69% · $1,560: 28% · $1,680: 11% · $1,800: 4% · $1,920: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'series', 'placed_utc', 'contracts', 'si).
- 2702 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1067, forecaster 0.1442.
- If the forecaster had bought whenever it disagreed by more than the fee: 2323 trades, -2.0 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
