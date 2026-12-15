---
type: forecast
updated: 2026-12-15T07:33:34+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $43,666.11 at 2026-12-15 07:00 UTC
**next hour** (2026-12-15 08:00 UTC): $42,750: 100% · $43,000: 99% · $43,250: 96% · $43,500: 83% · $43,750: 32% · $44,000: 6% · $44,250: 2% · $44,500: 1% · $44,750: 0%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $40,000: 99% · $41,000: 97% · $42,000: 91% · $43,000: 75% · $44,000: 40% · $45,000: 15% · $46,000: 6% · $47,000: 2% · $48,000: 1%

**one week** (2026-12-22 07:00 UTC): $28,000: 100% · $31,500: 99% · $35,000: 98% · $38,500: 93% · $42,000: 74% · $45,500: 33% · $49,000: 12% · $52,500: 4% · $56,000: 2%

## Ether: $1,355.75 at 2026-12-15 07:00 UTC
**next hour** (2026-12-15 08:00 UTC): $1,320: 100% · $1,330: 99% · $1,340: 97% · $1,350: 83% · $1,360: 25% · $1,370: 4% · $1,380: 1% · $1,390: 0% · $1,400: 0%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $1,230: 99% · $1,260: 97% · $1,290: 93% · $1,320: 83% · $1,350: 59% · $1,380: 28% · $1,410: 13% · $1,440: 6% · $1,470: 3%

**one week** (2026-12-22 07:00 UTC): $880: 100% · $990: 99% · $1,100: 97% · $1,210: 91% · $1,320: 68% · $1,430: 28% · $1,540: 11% · $1,650: 4% · $1,760: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'settled_utc', 'cap', 'our_p', 'profit',).
- 3668 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1041, forecaster 0.1479.
- If the forecaster had bought whenever it disagreed by more than the fee: 3198 trades, -4.2 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
