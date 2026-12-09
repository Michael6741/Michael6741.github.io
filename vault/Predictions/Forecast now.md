---
type: forecast
updated: 2026-12-09T14:35:33+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $49,593.68 at 2026-12-09 14:00 UTC
**next hour** (2026-12-09 15:00 UTC): $48,500: 96% · $48,750: 94% · $49,000: 88% · $49,250: 78% · $49,500: 59% · $49,750: 37% · $50,000: 20% · $50,250: 11% · $50,500: 6%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $46,000: 98% · $47,000: 96% · $48,000: 90% · $49,000: 73% · $50,000: 38% · $51,000: 15% · $52,000: 6% · $53,000: 3% · $54,000: 1%

**one week** (2026-12-16 14:00 UTC): $33,750: 100% · $37,500: 99% · $41,250: 97% · $45,000: 90% · $48,750: 66% · $52,500: 25% · $56,250: 10% · $60,000: 3% · $63,750: 1%

## Ether: $1,474.19 at 2026-12-09 14:00 UTC
**next hour** (2026-12-09 15:00 UTC): $1,430: 98% · $1,440: 97% · $1,450: 93% · $1,460: 84% · $1,470: 63% · $1,480: 34% · $1,490: 15% · $1,500: 7% · $1,510: 3%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,350: 99% · $1,380: 98% · $1,410: 95% · $1,440: 85% · $1,470: 58% · $1,500: 24% · $1,530: 9% · $1,560: 3% · $1,590: 2%

**one week** (2026-12-16 14:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 92% · $1,430: 71% · $1,540: 31% · $1,650: 12% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'cost', 'settled_utc', 'payout', 'side',).
- 252 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.0681, forecaster 0.1663.
- If the forecaster had bought whenever it disagreed by more than the fee: 240 trades, -6.7 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
