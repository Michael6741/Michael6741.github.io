---
type: forecast
updated: 2026-12-13T02:35:41+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,858.81 at 2026-12-13 02:00 UTC
**next hour** (2026-12-13 03:00 UTC): $46,750: 100% · $47,000: 99% · $47,250: 98% · $47,500: 94% · $47,750: 74% · $48,000: 23% · $48,250: 5% · $48,500: 2% · $48,750: 1%

**next 00:00 UTC close** (2026-12-14 00:00 UTC): $42,500: 99% · $43,750: 98% · $45,000: 96% · $46,250: 87% · $47,500: 65% · $48,750: 28% · $50,000: 10% · $51,250: 4% · $52,500: 2%

**one week** (2026-12-20 02:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 95% · $45,000: 81% · $48,750: 44% · $52,500: 17% · $56,250: 6% · $60,000: 2% · $63,750: 1%

## Ether: $1,466.30 at 2026-12-13 02:00 UTC
**next hour** (2026-12-13 03:00 UTC): $1,430: 100% · $1,440: 100% · $1,450: 98% · $1,460: 86% · $1,470: 26% · $1,480: 4% · $1,490: 1% · $1,500: 0% · $1,510: 0%

**next 00:00 UTC close** (2026-12-14 00:00 UTC): $1,320: 98% · $1,360: 96% · $1,400: 90% · $1,440: 74% · $1,480: 40% · $1,520: 17% · $1,560: 7% · $1,600: 3% · $1,640: 1%

**one week** (2026-12-20 02:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 91% · $1,430: 67% · $1,540: 30% · $1,650: 12% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'cost', 'settled_utc', 'kalshi_mid', 'se).
- 2492 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1106, forecaster 0.1453.
- If the forecaster had bought whenever it disagreed by more than the fee: 2118 trades, -1.9 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
