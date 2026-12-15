---
type: forecast
updated: 2026-12-15T15:33:36+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $45,021.52 at 2026-12-15 15:00 UTC
**next hour** (2026-12-15 16:00 UTC): $44,000: 96% · $44,250: 93% · $44,500: 87% · $44,750: 75% · $45,000: 53% · $45,250: 30% · $45,500: 16% · $45,750: 8% · $46,000: 5%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $42,000: 99% · $42,750: 97% · $43,500: 94% · $44,250: 82% · $45,000: 54% · $45,750: 22% · $46,500: 8% · $47,250: 3% · $48,000: 2%

**one week** (2026-12-22 15:00 UTC): $31,500: 99% · $35,000: 98% · $38,500: 95% · $42,000: 83% · $45,500: 48% · $49,000: 19% · $52,500: 7% · $56,000: 3% · $59,500: 1%

## Ether: $1,388.66 at 2026-12-15 15:00 UTC
**next hour** (2026-12-15 16:00 UTC): $1,350: 97% · $1,360: 94% · $1,370: 88% · $1,380: 73% · $1,390: 47% · $1,400: 24% · $1,410: 11% · $1,420: 6% · $1,430: 3%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $1,300: 98% · $1,320: 96% · $1,340: 93% · $1,360: 84% · $1,380: 65% · $1,400: 36% · $1,420: 18% · $1,440: 8% · $1,460: 4%

**one week** (2026-12-22 15:00 UTC): $990: 99% · $1,100: 98% · $1,210: 93% · $1,320: 78% · $1,430: 39% · $1,540: 15% · $1,650: 6% · $1,760: 3% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'cap', 'fee', 'our_p', 'series', 'placed).
- 3780 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1029, forecaster 0.1496.
- If the forecaster had bought whenever it disagreed by more than the fee: 3306 trades, -4.3 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
