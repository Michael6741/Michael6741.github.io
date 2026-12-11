---
type: forecast
updated: 2026-12-11T07:33:29+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,806.46 at 2026-12-11 07:00 UTC
**next hour** (2026-12-11 08:00 UTC): $45,750: 100% · $46,000: 99% · $46,250: 98% · $46,500: 93% · $46,750: 64% · $47,000: 16% · $47,250: 4% · $47,500: 2% · $47,750: 1%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $41,250: 99% · $42,500: 99% · $43,750: 96% · $45,000: 90% · $46,250: 70% · $47,500: 32% · $48,750: 12% · $50,000: 4% · $51,250: 2%

**one week** (2026-12-18 07:00 UTC): $30,000: 100% · $33,750: 99% · $37,500: 98% · $41,250: 93% · $45,000: 74% · $48,750: 34% · $52,500: 12% · $56,250: 4% · $60,000: 2%

## Ether: $1,447.42 at 2026-12-11 07:00 UTC
**next hour** (2026-12-11 08:00 UTC): $1,410: 100% · $1,420: 100% · $1,430: 98% · $1,440: 90% · $1,450: 31% · $1,460: 4% · $1,470: 1% · $1,480: 0% · $1,490: 0%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,280: 99% · $1,320: 98% · $1,360: 95% · $1,400: 87% · $1,440: 60% · $1,480: 24% · $1,520: 9% · $1,560: 3% · $1,600: 1%

**one week** (2026-12-18 07:00 UTC): $990: 100% · $1,100: 99% · $1,210: 96% · $1,320: 88% · $1,430: 61% · $1,540: 25% · $1,650: 10% · $1,760: 4% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'side', 'series', 'fee', 'cost', 'cap', ).
- 1190 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1335, forecaster 0.1669.
- If the forecaster had bought whenever it disagreed by more than the fee: 988 trades, -0.4 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
