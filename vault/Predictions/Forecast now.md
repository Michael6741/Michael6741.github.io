---
type: forecast
updated: 2026-12-15T14:35:34+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $45,763.41 at 2026-12-15 14:00 UTC
**next hour** (2026-12-15 15:00 UTC): $44,750: 97% · $45,000: 94% · $45,250: 89% · $45,500: 76% · $45,750: 53% · $46,000: 28% · $46,250: 13% · $46,500: 6% · $46,750: 4%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $42,750: 99% · $43,500: 97% · $44,250: 93% · $45,000: 81% · $45,750: 54% · $46,500: 23% · $47,250: 9% · $48,000: 4% · $48,750: 2%

**one week** (2026-12-22 14:00 UTC): $31,500: 99% · $35,000: 99% · $38,500: 96% · $42,000: 87% · $45,500: 57% · $49,000: 23% · $52,500: 9% · $56,000: 3% · $59,500: 2%

## Ether: $1,396.96 at 2026-12-15 14:00 UTC
**next hour** (2026-12-15 15:00 UTC): $1,360: 97% · $1,370: 94% · $1,380: 88% · $1,390: 71% · $1,400: 42% · $1,410: 19% · $1,420: 8% · $1,430: 4% · $1,440: 2%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $1,290: 99% · $1,320: 97% · $1,350: 92% · $1,380: 74% · $1,410: 35% · $1,440: 13% · $1,470: 4% · $1,500: 2% · $1,530: 1%

**one week** (2026-12-22 14:00 UTC): $990: 99% · $1,100: 98% · $1,210: 94% · $1,320: 80% · $1,430: 43% · $1,540: 16% · $1,650: 7% · $1,760: 3% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'price', 'kalshi_mid', 'side', 'series',).
- 3766 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1032, forecaster 0.1493.
- If the forecaster had bought whenever it disagreed by more than the fee: 3292 trades, -4.3 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
