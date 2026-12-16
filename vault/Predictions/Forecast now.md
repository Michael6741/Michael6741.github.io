---
type: forecast
updated: 2026-12-16T00:33:49+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $44,237.80 at 2026-12-16 00:00 UTC
**next hour** (2026-12-16 01:00 UTC): $43,250: 99% · $43,500: 98% · $43,750: 96% · $44,000: 86% · $44,250: 49% · $44,500: 14% · $44,750: 4% · $45,000: 2% · $45,250: 1%

**next 00:00 UTC close** (2026-12-17 00:00 UTC): $38,750: 99% · $40,000: 98% · $41,250: 96% · $42,500: 89% · $43,750: 68% · $45,000: 30% · $46,250: 11% · $47,500: 4% · $48,750: 2%

**one week** (2026-12-23 00:00 UTC): $31,500: 99% · $35,000: 98% · $38,500: 94% · $42,000: 78% · $45,500: 39% · $49,000: 15% · $52,500: 5% · $56,000: 2% · $59,500: 1%

## Ether: $1,379.42 at 2026-12-16 00:00 UTC
**next hour** (2026-12-16 01:00 UTC): $1,340: 100% · $1,350: 100% · $1,360: 98% · $1,370: 92% · $1,380: 47% · $1,390: 7% · $1,400: 2% · $1,410: 0% · $1,420: 0%

**next 00:00 UTC close** (2026-12-17 00:00 UTC): $1,200: 99% · $1,240: 98% · $1,280: 96% · $1,320: 89% · $1,360: 70% · $1,400: 34% · $1,440: 14% · $1,480: 6% · $1,520: 2%

**one week** (2026-12-23 00:00 UTC): $990: 99% · $1,100: 98% · $1,210: 93% · $1,320: 76% · $1,430: 35% · $1,540: 14% · $1,650: 5% · $1,760: 3% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'our_p', 'settled_utc', 'fee', 'profit',).
- 4102 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1027, forecaster 0.1481.
- If the forecaster had bought whenever it disagreed by more than the fee: 3571 trades, -3.8 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
