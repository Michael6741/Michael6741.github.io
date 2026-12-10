---
type: forecast
updated: 2026-12-10T01:33:42+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $49,722.58 at 2026-12-10 01:00 UTC
**next hour** (2026-12-10 02:00 UTC): $48,750: 97% · $49,000: 94% · $49,250: 88% · $49,500: 74% · $49,750: 48% · $50,000: 23% · $50,250: 10% · $50,500: 5% · $50,750: 3%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $43,500: 99% · $45,000: 97% · $46,500: 94% · $48,000: 83% · $49,500: 59% · $51,000: 26% · $52,500: 11% · $54,000: 5% · $55,500: 2%

**one week** (2026-12-17 01:00 UTC): $33,750: 100% · $37,500: 99% · $41,250: 97% · $45,000: 90% · $48,750: 67% · $52,500: 26% · $56,250: 10% · $60,000: 3% · $63,750: 1%

## Ether: $1,496.16 at 2026-12-10 01:00 UTC
**next hour** (2026-12-10 02:00 UTC): $1,460: 98% · $1,470: 95% · $1,480: 89% · $1,490: 70% · $1,500: 38% · $1,510: 15% · $1,520: 6% · $1,530: 3% · $1,540: 2%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $1,320: 99% · $1,360: 97% · $1,400: 94% · $1,440: 86% · $1,480: 66% · $1,520: 34% · $1,560: 15% · $1,600: 7% · $1,640: 3%

**one week** (2026-12-17 01:00 UTC): $960: 100% · $1,080: 99% · $1,200: 98% · $1,320: 93% · $1,440: 75% · $1,560: 32% · $1,680: 12% · $1,800: 5% · $1,920: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'contracts', 'series', 'fee', 'kind', 'k).
- 616 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1251, forecaster 0.1783.
- If the forecaster had bought whenever it disagreed by more than the fee: 527 trades, +0.6 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
