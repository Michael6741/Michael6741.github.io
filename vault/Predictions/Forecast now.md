---
type: forecast
updated: 2026-12-12T01:33:44+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,157.55 at 2026-12-12 01:00 UTC
**next hour** (2026-12-12 02:00 UTC): $46,250: 98% · $46,500: 96% · $46,750: 90% · $47,000: 72% · $47,250: 38% · $47,500: 14% · $47,750: 6% · $48,000: 3% · $48,250: 2%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $42,500: 98% · $43,750: 96% · $45,000: 90% · $46,250: 75% · $47,500: 43% · $48,750: 18% · $50,000: 8% · $51,250: 3% · $52,500: 2%

**one week** (2026-12-19 01:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 94% · $45,000: 77% · $48,750: 37% · $52,500: 14% · $56,250: 5% · $60,000: 2% · $63,750: 1%

## Ether: $1,451.50 at 2026-12-12 01:00 UTC
**next hour** (2026-12-12 02:00 UTC): $1,410: 99% · $1,420: 99% · $1,430: 96% · $1,440: 88% · $1,450: 58% · $1,460: 19% · $1,470: 6% · $1,480: 2% · $1,490: 1%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $1,280: 99% · $1,320: 97% · $1,360: 94% · $1,400: 85% · $1,440: 63% · $1,480: 30% · $1,520: 13% · $1,560: 5% · $1,600: 2%

**one week** (2026-12-19 01:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 89% · $1,430: 63% · $1,540: 26% · $1,650: 10% · $1,760: 4% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'kalshi_mid', 'cost', 'cap', 'settled_ut).
- 1946 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1256, forecaster 0.1575.
- If the forecaster had bought whenever it disagreed by more than the fee: 1599 trades, -1.2 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
