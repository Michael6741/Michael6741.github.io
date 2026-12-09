---
type: forecast
updated: 2026-12-09T07:33:30+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,590.80 at 2026-12-09 07:00 UTC
**next hour** (2026-12-09 08:00 UTC): $46,500: 100% · $46,750: 99% · $47,000: 98% · $47,250: 93% · $47,500: 69% · $47,750: 22% · $48,000: 5% · $48,250: 2% · $48,500: 1%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $42,500: 99% · $43,750: 97% · $45,000: 94% · $46,250: 83% · $47,500: 56% · $48,750: 24% · $50,000: 9% · $51,250: 4% · $52,500: 2%

**one week** (2026-12-16 07:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 95% · $45,000: 80% · $48,750: 40% · $52,500: 14% · $56,250: 5% · $60,000: 2% · $63,750: 1%

## Ether: $1,416.18 at 2026-12-09 07:00 UTC
**next hour** (2026-12-09 08:00 UTC): $1,380: 100% · $1,390: 100% · $1,400: 98% · $1,410: 86% · $1,420: 25% · $1,430: 3% · $1,440: 1% · $1,450: 0% · $1,460: 0%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,240: 99% · $1,280: 99% · $1,320: 96% · $1,360: 90% · $1,400: 69% · $1,440: 29% · $1,480: 11% · $1,520: 4% · $1,560: 2%

**one week** (2026-12-16 07:00 UTC): $990: 100% · $1,100: 98% · $1,210: 96% · $1,320: 84% · $1,430: 50% · $1,540: 18% · $1,650: 7% · $1,760: 3% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'kind', 'fee', 'cap', 'our_p', 'series',).
- 154 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.0757, forecaster 0.1363.
- If the forecaster had bought whenever it disagreed by more than the fee: 146 trades, -5.9 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
