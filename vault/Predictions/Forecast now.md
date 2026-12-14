---
type: forecast
updated: 2026-12-14T09:34:29+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,007.58 at 2026-12-14 09:00 UTC
**next hour** (2026-12-14 10:00 UTC): $46,000: 99% · $46,250: 99% · $46,500: 97% · $46,750: 88% · $47,000: 53% · $47,250: 14% · $47,500: 4% · $47,750: 2% · $48,000: 1%

**next 00:00 UTC close** (2026-12-15 00:00 UTC): $43,000: 99% · $44,000: 98% · $45,000: 94% · $46,000: 83% · $47,000: 53% · $48,000: 21% · $49,000: 8% · $50,000: 3% · $51,000: 1%

**one week** (2026-12-21 09:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 93% · $45,000: 76% · $48,750: 35% · $52,500: 13% · $56,250: 5% · $60,000: 2% · $63,750: 1%

## Ether: $1,471.19 at 2026-12-14 09:00 UTC
**next hour** (2026-12-14 10:00 UTC): $1,430: 100% · $1,440: 100% · $1,450: 99% · $1,460: 94% · $1,470: 59% · $1,480: 10% · $1,490: 2% · $1,500: 1% · $1,510: 0%

**next 00:00 UTC close** (2026-12-15 00:00 UTC): $1,350: 98% · $1,380: 96% · $1,410: 92% · $1,440: 80% · $1,470: 54% · $1,500: 26% · $1,530: 12% · $1,560: 5% · $1,590: 2%

**one week** (2026-12-21 09:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 91% · $1,430: 70% · $1,540: 31% · $1,650: 12% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'side', 'contracts', 'placed_utc', 'payo).
- 3150 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1018, forecaster 0.1416.
- If the forecaster had bought whenever it disagreed by more than the fee: 2736 trades, -2.8 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
