---
type: forecast
updated: 2026-12-09T17:33:32+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $50,670.81 at 2026-12-09 17:00 UTC
**next hour** (2026-12-09 18:00 UTC): $49,750: 97% · $50,000: 94% · $50,250: 87% · $50,500: 70% · $50,750: 42% · $51,000: 19% · $51,250: 8% · $51,500: 4% · $51,750: 2%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $48,000: 97% · $48,750: 94% · $49,500: 87% · $50,250: 70% · $51,000: 39% · $51,750: 18% · $52,500: 8% · $53,250: 4% · $54,000: 2%

**one week** (2026-12-16 17:00 UTC): $36,000: 99% · $40,000: 98% · $44,000: 95% · $48,000: 80% · $52,000: 39% · $56,000: 14% · $60,000: 5% · $64,000: 2% · $68,000: 1%

## Ether: $1,507.70 at 2026-12-09 17:00 UTC
**next hour** (2026-12-09 18:00 UTC): $1,470: 98% · $1,480: 96% · $1,490: 90% · $1,500: 74% · $1,510: 43% · $1,520: 18% · $1,530: 7% · $1,540: 4% · $1,550: 2%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,420: 98% · $1,440: 96% · $1,460: 93% · $1,480: 84% · $1,500: 64% · $1,520: 35% · $1,540: 17% · $1,560: 8% · $1,580: 4%

**one week** (2026-12-16 17:00 UTC): $1,080: 99% · $1,200: 98% · $1,320: 93% · $1,440: 77% · $1,560: 36% · $1,680: 13% · $1,800: 5% · $1,920: 3% · $2,040: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'contracts', 'floor', 'side', 'fee', 'se).
- 294 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.0748, forecaster 0.1755.
- If the forecaster had bought whenever it disagreed by more than the fee: 280 trades, -8.7 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
