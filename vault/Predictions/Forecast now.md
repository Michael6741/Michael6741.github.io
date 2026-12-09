---
type: forecast
updated: 2026-12-09T11:33:42+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $48,542.09 at 2026-12-09 11:00 UTC
**next hour** (2026-12-09 12:00 UTC): $47,500: 99% · $47,750: 99% · $48,000: 96% · $48,250: 89% · $48,500: 59% · $48,750: 19% · $49,000: 5% · $49,250: 2% · $49,500: 1%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $45,000: 98% · $46,000: 95% · $47,000: 87% · $48,000: 70% · $49,000: 38% · $50,000: 17% · $51,000: 7% · $52,000: 3% · $53,000: 2%

**one week** (2026-12-16 11:00 UTC): $33,750: 99% · $37,500: 99% · $41,250: 96% · $45,000: 86% · $48,750: 51% · $52,500: 19% · $56,250: 7% · $60,000: 2% · $63,750: 1%

## Ether: $1,446.87 at 2026-12-09 11:00 UTC
**next hour** (2026-12-09 12:00 UTC): $1,410: 100% · $1,420: 99% · $1,430: 96% · $1,440: 83% · $1,450: 33% · $1,460: 7% · $1,470: 2% · $1,480: 1% · $1,490: 0%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,320: 99% · $1,350: 97% · $1,380: 94% · $1,410: 85% · $1,440: 61% · $1,470: 28% · $1,500: 12% · $1,530: 5% · $1,560: 2%

**one week** (2026-12-16 11:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 89% · $1,430: 61% · $1,540: 24% · $1,650: 10% · $1,760: 4% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'side', 'kind', 'kalshi_mid', 'series', ).
- 210 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.0688, forecaster 0.1672.
- If the forecaster had bought whenever it disagreed by more than the fee: 200 trades, -7.0 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
