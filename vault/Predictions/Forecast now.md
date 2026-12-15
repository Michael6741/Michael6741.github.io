---
type: forecast
updated: 2026-12-15T22:35:24+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $45,183.18 at 2026-12-15 22:00 UTC
**next hour** (2026-12-15 23:00 UTC): $44,250: 98% · $44,500: 96% · $44,750: 91% · $45,000: 75% · $45,250: 42% · $45,500: 16% · $45,750: 6% · $46,000: 3% · $46,250: 2%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $43,000: 100% · $43,500: 99% · $44,000: 98% · $44,500: 94% · $45,000: 71% · $45,500: 20% · $46,000: 5% · $46,500: 2% · $47,000: 1%

**one week** (2026-12-22 22:00 UTC): $31,500: 99% · $35,000: 98% · $38,500: 95% · $42,000: 84% · $45,500: 50% · $49,000: 20% · $52,500: 8% · $56,000: 3% · $59,500: 1%

## Ether: $1,397.61 at 2026-12-15 22:00 UTC
**next hour** (2026-12-15 23:00 UTC): $1,360: 99% · $1,370: 97% · $1,380: 92% · $1,390: 76% · $1,400: 42% · $1,410: 15% · $1,420: 6% · $1,430: 3% · $1,440: 1%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $1,360: 97% · $1,370: 95% · $1,380: 89% · $1,390: 72% · $1,400: 44% · $1,410: 20% · $1,420: 8% · $1,430: 4% · $1,440: 2%

**one week** (2026-12-22 22:00 UTC): $990: 99% · $1,100: 98% · $1,210: 94% · $1,320: 80% · $1,430: 43% · $1,540: 16% · $1,650: 7% · $1,760: 3% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'our_p', 'placed_utc', 'floor', 'contrac).
- 4074 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1031, forecaster 0.1473.
- If the forecaster had bought whenever it disagreed by more than the fee: 3543 trades, -3.8 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
