---
type: forecast
updated: 2026-12-11T22:35:33+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,697.71 at 2026-12-11 22:00 UTC
**next hour** (2026-12-11 23:00 UTC): $45,750: 98% · $46,000: 97% · $46,250: 92% · $46,500: 77% · $46,750: 43% · $47,000: 16% · $47,250: 6% · $47,500: 3% · $47,750: 2%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $44,500: 100% · $45,000: 99% · $45,500: 98% · $46,000: 95% · $46,500: 73% · $47,000: 21% · $47,500: 4% · $48,000: 2% · $48,500: 1%

**one week** (2026-12-18 22:00 UTC): $30,000: 100% · $33,750: 99% · $37,500: 98% · $41,250: 93% · $45,000: 73% · $48,750: 32% · $52,500: 12% · $56,250: 4% · $60,000: 2%

## Ether: $1,443.24 at 2026-12-11 22:00 UTC
**next hour** (2026-12-11 23:00 UTC): $1,400: 99% · $1,410: 98% · $1,420: 96% · $1,430: 88% · $1,440: 64% · $1,450: 26% · $1,460: 8% · $1,470: 3% · $1,480: 2%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,400: 99% · $1,410: 97% · $1,420: 94% · $1,430: 85% · $1,440: 62% · $1,450: 30% · $1,460: 12% · $1,470: 5% · $1,480: 3%

**one week** (2026-12-18 22:00 UTC): $990: 100% · $1,100: 99% · $1,210: 96% · $1,320: 88% · $1,430: 59% · $1,540: 24% · $1,650: 10% · $1,760: 4% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'cost', 'series', 'kind', 'cap', 'settle).
- 1904 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1275, forecaster 0.1583.
- If the forecaster had bought whenever it disagreed by more than the fee: 1558 trades, -1.1 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
