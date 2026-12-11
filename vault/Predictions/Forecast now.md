---
type: forecast
updated: 2026-12-11T04:34:47+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,605.25 at 2026-12-11 04:00 UTC
**next hour** (2026-12-11 05:00 UTC): $45,500: 100% · $45,750: 100% · $46,000: 99% · $46,250: 95% · $46,500: 75% · $46,750: 20% · $47,000: 4% · $47,250: 2% · $47,500: 1%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $41,250: 99% · $42,500: 98% · $43,750: 95% · $45,000: 86% · $46,250: 64% · $47,500: 29% · $48,750: 11% · $50,000: 5% · $51,250: 2%

**one week** (2026-12-18 04:00 UTC): $31,500: 100% · $35,000: 99% · $38,500: 97% · $42,000: 90% · $45,500: 69% · $49,000: 29% · $52,500: 12% · $56,000: 4% · $59,500: 2%

## Ether: $1,448.43 at 2026-12-11 04:00 UTC
**next hour** (2026-12-11 05:00 UTC): $1,410: 100% · $1,420: 100% · $1,430: 98% · $1,440: 91% · $1,450: 39% · $1,460: 5% · $1,470: 1% · $1,480: 0% · $1,490: 0%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,280: 99% · $1,320: 98% · $1,360: 95% · $1,400: 86% · $1,440: 61% · $1,480: 26% · $1,520: 11% · $1,560: 4% · $1,600: 2%

**one week** (2026-12-18 04:00 UTC): $990: 100% · $1,100: 99% · $1,210: 96% · $1,320: 88% · $1,430: 61% · $1,540: 25% · $1,650: 10% · $1,760: 4% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'cap', 'cost', 'settled_utc', 'payout', ).
- 1148 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1341, forecaster 0.1689.
- If the forecaster had bought whenever it disagreed by more than the fee: 947 trades, -0.3 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
