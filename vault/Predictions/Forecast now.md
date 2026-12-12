---
type: forecast
updated: 2026-12-12T15:33:41+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $48,003.90 at 2026-12-12 15:00 UTC
**next hour** (2026-12-12 16:00 UTC): $47,000: 97% · $47,250: 95% · $47,500: 90% · $47,750: 77% · $48,000: 52% · $48,250: 25% · $48,500: 11% · $48,750: 5% · $49,000: 3%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $45,000: 99% · $45,750: 97% · $46,500: 93% · $47,250: 81% · $48,000: 53% · $48,750: 23% · $49,500: 9% · $50,250: 4% · $51,000: 2%

**one week** (2026-12-19 15:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 95% · $45,000: 82% · $48,750: 46% · $52,500: 18% · $56,250: 6% · $60,000: 3% · $63,750: 1%

## Ether: $1,471.29 at 2026-12-12 15:00 UTC
**next hour** (2026-12-12 16:00 UTC): $1,430: 99% · $1,440: 98% · $1,450: 94% · $1,460: 84% · $1,470: 56% · $1,480: 23% · $1,490: 8% · $1,500: 3% · $1,510: 2%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $1,350: 99% · $1,380: 98% · $1,410: 95% · $1,440: 85% · $1,470: 54% · $1,500: 21% · $1,530: 7% · $1,560: 3% · $1,590: 1%

**one week** (2026-12-19 15:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 91% · $1,430: 69% · $1,540: 31% · $1,650: 12% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'price', 'contracts', 'fee', 'floor', 'p).
- 2156 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1169, forecaster 0.1503.
- If the forecaster had bought whenever it disagreed by more than the fee: 1806 trades, -1.5 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
