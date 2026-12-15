---
type: forecast
updated: 2026-12-15T16:33:39+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $45,006.32 at 2026-12-15 16:00 UTC
**next hour** (2026-12-15 17:00 UTC): $44,000: 99% · $44,250: 98% · $44,500: 94% · $44,750: 83% · $45,000: 52% · $45,250: 19% · $45,500: 7% · $45,750: 3% · $46,000: 2%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $42,000: 99% · $42,750: 98% · $43,500: 94% · $44,250: 83% · $45,000: 53% · $45,750: 21% · $46,500: 7% · $47,250: 3% · $48,000: 1%

**one week** (2026-12-22 16:00 UTC): $31,500: 99% · $35,000: 98% · $38,500: 95% · $42,000: 83% · $45,500: 48% · $49,000: 19% · $52,500: 7% · $56,000: 3% · $59,500: 1%

## Ether: $1,383.61 at 2026-12-15 16:00 UTC
**next hour** (2026-12-15 17:00 UTC): $1,340: 99% · $1,350: 99% · $1,360: 96% · $1,370: 89% · $1,380: 66% · $1,390: 27% · $1,400: 8% · $1,410: 3% · $1,420: 2%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $1,300: 98% · $1,320: 96% · $1,340: 92% · $1,360: 82% · $1,380: 58% · $1,400: 29% · $1,420: 13% · $1,440: 6% · $1,460: 3%

**one week** (2026-12-22 16:00 UTC): $990: 99% · $1,100: 98% · $1,210: 93% · $1,320: 77% · $1,430: 37% · $1,540: 14% · $1,650: 6% · $1,760: 3% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'series', 'profit', 'placed_utc', 'fee',).
- 3794 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1031, forecaster 0.1495.
- If the forecaster had bought whenever it disagreed by more than the fee: 3320 trades, -4.2 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
