---
type: forecast
updated: 2026-12-11T14:35:27+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,552.95 at 2026-12-11 14:00 UTC
**next hour** (2026-12-11 15:00 UTC): $45,500: 98% · $45,750: 96% · $46,000: 92% · $46,250: 82% · $46,500: 58% · $46,750: 28% · $47,000: 12% · $47,250: 5% · $47,500: 3%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $43,000: 99% · $44,000: 97% · $45,000: 92% · $46,000: 74% · $47,000: 34% · $48,000: 12% · $49,000: 4% · $50,000: 2% · $51,000: 1%

**one week** (2026-12-18 14:00 UTC): $31,500: 100% · $35,000: 99% · $38,500: 97% · $42,000: 90% · $45,500: 68% · $49,000: 29% · $52,500: 12% · $56,000: 4% · $59,500: 2%

## Ether: $1,442.78 at 2026-12-11 14:00 UTC
**next hour** (2026-12-11 15:00 UTC): $1,400: 99% · $1,410: 98% · $1,420: 95% · $1,430: 87% · $1,440: 61% · $1,450: 26% · $1,460: 9% · $1,470: 4% · $1,480: 2%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,320: 99% · $1,350: 98% · $1,380: 95% · $1,410: 85% · $1,440: 56% · $1,470: 22% · $1,500: 8% · $1,530: 3% · $1,560: 1%

**one week** (2026-12-18 14:00 UTC): $990: 100% · $1,100: 99% · $1,210: 96% · $1,320: 88% · $1,430: 59% · $1,540: 24% · $1,650: 10% · $1,760: 4% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'series', 'cap', 'our_p', 'settled_utc',).
- 1288 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1330, forecaster 0.1674.
- If the forecaster had bought whenever it disagreed by more than the fee: 1084 trades, -0.9 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
