---
type: forecast
updated: 2026-12-11T12:33:40+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,918.26 at 2026-12-11 12:00 UTC
**next hour** (2026-12-11 13:00 UTC): $46,000: 98% · $46,250: 97% · $46,500: 92% · $46,750: 75% · $47,000: 39% · $47,250: 13% · $47,500: 5% · $47,750: 2% · $48,000: 1%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $43,000: 99% · $44,000: 97% · $45,000: 93% · $46,000: 81% · $47,000: 49% · $48,000: 20% · $49,000: 7% · $50,000: 3% · $51,000: 1%

**one week** (2026-12-18 12:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 93% · $45,000: 75% · $48,750: 34% · $52,500: 13% · $56,250: 4% · $60,000: 2% · $63,750: 1%

## Ether: $1,458.62 at 2026-12-11 12:00 UTC
**next hour** (2026-12-11 13:00 UTC): $1,420: 99% · $1,430: 98% · $1,440: 95% · $1,450: 84% · $1,460: 44% · $1,470: 12% · $1,480: 4% · $1,490: 2% · $1,500: 1%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,350: 98% · $1,380: 96% · $1,410: 90% · $1,440: 73% · $1,470: 38% · $1,500: 16% · $1,530: 6% · $1,560: 3% · $1,590: 1%

**one week** (2026-12-18 12:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 90% · $1,430: 65% · $1,540: 27% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'series', 'placed_utc', 'cap', 'kalshi_m).
- 1260 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1346, forecaster 0.1678.
- If the forecaster had bought whenever it disagreed by more than the fee: 1057 trades, -0.6 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
