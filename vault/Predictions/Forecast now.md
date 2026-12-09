---
type: forecast
updated: 2026-12-09T13:33:40+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $49,613.15 at 2026-12-09 13:00 UTC
**next hour** (2026-12-09 14:00 UTC): $48,500: 97% · $48,750: 94% · $49,000: 90% · $49,250: 80% · $49,500: 61% · $49,750: 39% · $50,000: 21% · $50,250: 11% · $50,500: 6%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $46,000: 98% · $47,000: 96% · $48,000: 89% · $49,000: 72% · $50,000: 39% · $51,000: 17% · $52,000: 7% · $53,000: 3% · $54,000: 2%

**one week** (2026-12-16 13:00 UTC): $33,750: 100% · $37,500: 99% · $41,250: 97% · $45,000: 90% · $48,750: 66% · $52,500: 25% · $56,250: 10% · $60,000: 3% · $63,750: 1%

## Ether: $1,472.26 at 2026-12-09 13:00 UTC
**next hour** (2026-12-09 14:00 UTC): $1,430: 98% · $1,440: 96% · $1,450: 92% · $1,460: 81% · $1,470: 58% · $1,480: 29% · $1,490: 12% · $1,500: 6% · $1,510: 3%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,350: 99% · $1,380: 97% · $1,410: 94% · $1,440: 83% · $1,470: 56% · $1,500: 23% · $1,530: 9% · $1,560: 4% · $1,590: 2%

**one week** (2026-12-16 13:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 91% · $1,430: 70% · $1,540: 30% · $1,650: 12% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'side', 'settled_utc', 'profit', 'fee', ).
- 238 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.0680, forecaster 0.1698.
- If the forecaster had bought whenever it disagreed by more than the fee: 227 trades, -6.7 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
