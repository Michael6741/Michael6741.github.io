---
type: forecast
updated: 2026-12-12T05:33:52+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,556.58 at 2026-12-12 05:00 UTC
**next hour** (2026-12-12 06:00 UTC): $46,500: 99% · $46,750: 99% · $47,000: 97% · $47,250: 90% · $47,500: 62% · $47,750: 20% · $48,000: 6% · $48,250: 2% · $48,500: 1%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $42,500: 99% · $43,750: 98% · $45,000: 94% · $46,250: 83% · $47,500: 55% · $48,750: 22% · $50,000: 8% · $51,250: 3% · $52,500: 2%

**one week** (2026-12-19 05:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 94% · $45,000: 79% · $48,750: 41% · $52,500: 15% · $56,250: 6% · $60,000: 2% · $63,750: 1%

## Ether: $1,459.06 at 2026-12-12 05:00 UTC
**next hour** (2026-12-12 06:00 UTC): $1,420: 100% · $1,430: 99% · $1,440: 96% · $1,450: 87% · $1,460: 46% · $1,470: 11% · $1,480: 3% · $1,490: 1% · $1,500: 0%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $1,280: 99% · $1,320: 98% · $1,360: 96% · $1,400: 89% · $1,440: 70% · $1,480: 33% · $1,520: 13% · $1,560: 5% · $1,600: 2%

**one week** (2026-12-19 05:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 90% · $1,430: 65% · $1,540: 27% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'side', 'cap', 'floor', 'cost', 'kalshi_).
- 2002 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1233, forecaster 0.1557.
- If the forecaster had bought whenever it disagreed by more than the fee: 1654 trades, -1.2 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
