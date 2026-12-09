---
type: forecast
updated: 2026-12-09T19:33:42+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $50,912.21 at 2026-12-09 19:00 UTC
**next hour** (2026-12-09 20:00 UTC): $50,000: 98% · $50,250: 97% · $50,500: 91% · $50,750: 74% · $51,000: 38% · $51,250: 13% · $51,500: 5% · $51,750: 2% · $52,000: 1%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $48,000: 99% · $48,750: 99% · $49,500: 96% · $50,250: 86% · $51,000: 45% · $51,750: 11% · $52,500: 4% · $53,250: 2% · $54,000: 1%

**one week** (2026-12-16 19:00 UTC): $36,000: 99% · $40,000: 98% · $44,000: 95% · $48,000: 81% · $52,000: 42% · $56,000: 15% · $60,000: 5% · $64,000: 2% · $68,000: 1%

## Ether: $1,513.13 at 2026-12-09 19:00 UTC
**next hour** (2026-12-09 20:00 UTC): $1,470: 99% · $1,480: 98% · $1,490: 96% · $1,500: 88% · $1,510: 63% · $1,520: 26% · $1,530: 8% · $1,540: 3% · $1,550: 2%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,440: 98% · $1,460: 95% · $1,480: 89% · $1,500: 71% · $1,520: 40% · $1,540: 16% · $1,560: 7% · $1,580: 3% · $1,600: 2%

**one week** (2026-12-16 19:00 UTC): $1,080: 100% · $1,200: 98% · $1,320: 94% · $1,440: 78% · $1,560: 37% · $1,680: 14% · $1,800: 5% · $1,920: 3% · $2,040: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'cap', 'settled_utc', 'bettor', 'cost', ).
- 322 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.0810, forecaster 0.1703.
- If the forecaster had bought whenever it disagreed by more than the fee: 307 trades, -7.1 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
