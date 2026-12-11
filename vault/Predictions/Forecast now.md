---
type: forecast
updated: 2026-12-11T15:33:33+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $45,681.85 at 2026-12-11 15:00 UTC
**next hour** (2026-12-11 16:00 UTC): $44,750: 96% · $45,000: 93% · $45,250: 86% · $45,500: 69% · $45,750: 44% · $46,000: 22% · $46,250: 10% · $46,500: 5% · $46,750: 3%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $42,750: 98% · $43,500: 96% · $44,250: 91% · $45,000: 78% · $45,750: 50% · $46,500: 22% · $47,250: 9% · $48,000: 4% · $48,750: 2%

**one week** (2026-12-18 15:00 UTC): $31,500: 99% · $35,000: 99% · $38,500: 96% · $42,000: 87% · $45,500: 56% · $49,000: 22% · $52,500: 9% · $56,000: 3% · $59,500: 1%

## Ether: $1,413.96 at 2026-12-11 15:00 UTC
**next hour** (2026-12-11 16:00 UTC): $1,370: 98% · $1,380: 97% · $1,390: 93% · $1,400: 84% · $1,410: 63% · $1,420: 34% · $1,430: 14% · $1,440: 7% · $1,450: 3%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,290: 99% · $1,320: 98% · $1,350: 96% · $1,380: 87% · $1,410: 58% · $1,440: 22% · $1,470: 8% · $1,500: 3% · $1,530: 1%

**one week** (2026-12-18 15:00 UTC): $990: 100% · $1,100: 98% · $1,210: 95% · $1,320: 84% · $1,430: 49% · $1,540: 18% · $1,650: 8% · $1,760: 3% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'side', 'kalshi_mid', 'placed_utc', 'con).
- 1302 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1324, forecaster 0.1685.
- If the forecaster had bought whenever it disagreed by more than the fee: 1098 trades, -1.2 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
