---
type: forecast
updated: 2026-12-14T21:33:39+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,469.78 at 2026-12-14 21:00 UTC
**next hour** (2026-12-14 22:00 UTC): $45,500: 100% · $45,750: 99% · $46,000: 97% · $46,250: 88% · $46,500: 44% · $46,750: 8% · $47,000: 2% · $47,250: 1% · $47,500: 0%

**next 00:00 UTC close** (2026-12-15 00:00 UTC): $44,500: 100% · $45,000: 99% · $45,500: 98% · $46,000: 91% · $46,500: 47% · $47,000: 8% · $47,500: 2% · $48,000: 1% · $48,500: 0%

**one week** (2026-12-21 21:00 UTC): $31,500: 99% · $35,000: 99% · $38,500: 97% · $42,000: 90% · $45,500: 67% · $49,000: 29% · $52,500: 11% · $56,000: 4% · $59,500: 2%

## Ether: $1,431.50 at 2026-12-14 21:00 UTC
**next hour** (2026-12-14 22:00 UTC): $1,390: 100% · $1,400: 99% · $1,410: 97% · $1,420: 91% · $1,430: 59% · $1,440: 16% · $1,450: 4% · $1,460: 2% · $1,470: 1%

**next 00:00 UTC close** (2026-12-15 00:00 UTC): $1,390: 98% · $1,400: 96% · $1,410: 92% · $1,420: 81% · $1,430: 56% · $1,440: 27% · $1,450: 11% · $1,460: 5% · $1,470: 3%

**one week** (2026-12-21 21:00 UTC): $990: 100% · $1,100: 99% · $1,210: 96% · $1,320: 86% · $1,430: 55% · $1,540: 21% · $1,650: 9% · $1,760: 4% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'cost', 'cap', 'fee', 'floor', 'settled_).
- 3318 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1002, forecaster 0.1417.
- If the forecaster had bought whenever it disagreed by more than the fee: 2894 trades, -3.1 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
