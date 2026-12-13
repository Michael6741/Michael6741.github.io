---
type: forecast
updated: 2026-12-13T01:33:47+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,718.48 at 2026-12-13 01:00 UTC
**next hour** (2026-12-13 02:00 UTC): $46,750: 99% · $47,000: 99% · $47,250: 96% · $47,500: 85% · $47,750: 45% · $48,000: 11% · $48,250: 3% · $48,500: 2% · $48,750: 1%

**next 00:00 UTC close** (2026-12-14 00:00 UTC): $42,500: 99% · $43,750: 98% · $45,000: 95% · $46,250: 85% · $47,500: 60% · $48,750: 25% · $50,000: 9% · $51,250: 4% · $52,500: 2%

**one week** (2026-12-20 01:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 94% · $45,000: 80% · $48,750: 42% · $52,500: 17% · $56,250: 6% · $60,000: 2% · $63,750: 1%

## Ether: $1,463.48 at 2026-12-13 01:00 UTC
**next hour** (2026-12-13 02:00 UTC): $1,420: 100% · $1,430: 100% · $1,440: 99% · $1,450: 95% · $1,460: 72% · $1,470: 17% · $1,480: 3% · $1,490: 1% · $1,500: 0%

**next 00:00 UTC close** (2026-12-14 00:00 UTC): $1,320: 98% · $1,360: 96% · $1,400: 89% · $1,440: 72% · $1,480: 38% · $1,520: 16% · $1,560: 7% · $1,600: 3% · $1,640: 1%

**one week** (2026-12-20 01:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 90% · $1,430: 67% · $1,540: 29% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'kalshi_mid', 'fee', 'floor', 'kind', 'p).
- 2478 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1111, forecaster 0.1456.
- If the forecaster had bought whenever it disagreed by more than the fee: 2105 trades, -1.9 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
