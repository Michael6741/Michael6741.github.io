---
type: forecast
updated: 2026-12-12T03:33:54+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,384.39 at 2026-12-12 03:00 UTC
**next hour** (2026-12-12 04:00 UTC): $46,500: 99% · $46,750: 97% · $47,000: 92% · $47,250: 73% · $47,500: 32% · $47,750: 10% · $48,000: 4% · $48,250: 2% · $48,500: 1%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $42,500: 99% · $43,750: 97% · $45,000: 92% · $46,250: 80% · $47,500: 49% · $48,750: 21% · $50,000: 8% · $51,250: 3% · $52,500: 2%

**one week** (2026-12-19 03:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 94% · $45,000: 78% · $48,750: 39% · $52,500: 15% · $56,250: 5% · $60,000: 2% · $63,750: 1%

## Ether: $1,454.12 at 2026-12-12 03:00 UTC
**next hour** (2026-12-12 04:00 UTC): $1,410: 100% · $1,420: 99% · $1,430: 98% · $1,440: 93% · $1,450: 71% · $1,460: 24% · $1,470: 6% · $1,480: 2% · $1,490: 1%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $1,280: 99% · $1,320: 98% · $1,360: 95% · $1,400: 87% · $1,440: 65% · $1,480: 31% · $1,520: 13% · $1,560: 5% · $1,600: 2%

**one week** (2026-12-19 03:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 89% · $1,430: 63% · $1,540: 26% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'profit', 'contracts', 'placed_utc', 'fe).
- 1974 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1246, forecaster 0.1569.
- If the forecaster had bought whenever it disagreed by more than the fee: 1627 trades, -1.1 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
