---
type: forecast
updated: 2026-12-09T15:33:44+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $50,572.01 at 2026-12-09 15:00 UTC
**next hour** (2026-12-09 16:00 UTC): $49,500: 95% · $49,750: 91% · $50,000: 85% · $50,250: 74% · $50,500: 57% · $50,750: 37% · $51,000: 22% · $51,250: 13% · $51,500: 8%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $47,000: 98% · $48,000: 96% · $49,000: 90% · $50,000: 73% · $51,000: 37% · $52,000: 15% · $53,000: 6% · $54,000: 2% · $55,000: 1%

**one week** (2026-12-16 15:00 UTC): $36,000: 99% · $40,000: 98% · $44,000: 95% · $48,000: 79% · $52,000: 38% · $56,000: 14% · $60,000: 4% · $64,000: 2% · $68,000: 1%

## Ether: $1,521.84 at 2026-12-09 15:00 UTC
**next hour** (2026-12-09 16:00 UTC): $1,480: 96% · $1,490: 93% · $1,500: 86% · $1,510: 74% · $1,520: 55% · $1,530: 34% · $1,540: 19% · $1,550: 10% · $1,560: 6%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,410: 99% · $1,440: 97% · $1,470: 92% · $1,500: 77% · $1,530: 41% · $1,560: 16% · $1,590: 6% · $1,620: 2% · $1,650: 1%

**one week** (2026-12-16 15:00 UTC): $1,080: 100% · $1,200: 98% · $1,320: 94% · $1,440: 80% · $1,560: 41% · $1,680: 15% · $1,800: 6% · $1,920: 3% · $2,040: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'contracts', 'price', 'fee', 'floor', 'c).
- 266 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.0725, forecaster 0.1732.
- If the forecaster had bought whenever it disagreed by more than the fee: 254 trades, -8.3 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
