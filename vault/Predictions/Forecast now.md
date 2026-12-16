---
type: forecast
updated: 2026-12-16T01:22:51+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $44,403.98 at 2026-12-16 01:00 UTC
**next hour** (2026-12-16 02:00 UTC): $43,500: 98% · $43,750: 96% · $44,000: 90% · $44,250: 72% · $44,500: 37% · $44,750: 13% · $45,000: 5% · $45,250: 3% · $45,500: 2%

**next 00:00 UTC close** (2026-12-17 00:00 UTC): $40,000: 99% · $41,250: 97% · $42,500: 91% · $43,750: 72% · $45,000: 34% · $46,250: 12% · $47,500: 5% · $48,750: 2% · $50,000: 1%

**one week** (2026-12-23 01:00 UTC): $31,500: 99% · $35,000: 98% · $38,500: 94% · $42,000: 79% · $45,500: 41% · $49,000: 16% · $52,500: 6% · $56,000: 2% · $59,500: 1%

## Ether: $1,387.14 at 2026-12-16 01:00 UTC
**next hour** (2026-12-16 02:00 UTC): $1,350: 100% · $1,360: 99% · $1,370: 95% · $1,380: 82% · $1,390: 36% · $1,400: 8% · $1,410: 3% · $1,420: 1% · $1,430: 0%

**next 00:00 UTC close** (2026-12-17 00:00 UTC): $1,240: 99% · $1,280: 96% · $1,320: 91% · $1,360: 76% · $1,400: 40% · $1,440: 16% · $1,480: 6% · $1,520: 3% · $1,560: 1%

**one week** (2026-12-23 01:00 UTC): $990: 99% · $1,100: 98% · $1,210: 93% · $1,320: 77% · $1,430: 38% · $1,540: 15% · $1,650: 6% · $1,760: 3% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'series', 'profit', 'contracts', 'settle).
- 4116 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1027, forecaster 0.1480.
- If the forecaster had bought whenever it disagreed by more than the fee: 3585 trades, -3.7 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
