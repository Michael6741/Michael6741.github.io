---
type: forecast
updated: 2026-12-12T19:33:54+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,652.77 at 2026-12-12 19:00 UTC
**next hour** (2026-12-12 20:00 UTC): $46,750: 100% · $47,000: 99% · $47,250: 97% · $47,500: 83% · $47,750: 28% · $48,000: 5% · $48,250: 2% · $48,500: 1% · $48,750: 0%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $45,000: 100% · $45,750: 100% · $46,500: 98% · $47,250: 86% · $48,000: 18% · $48,750: 2% · $49,500: 1% · $50,250: 0% · $51,000: 0%

**one week** (2026-12-19 19:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 94% · $45,000: 80% · $48,750: 42% · $52,500: 16% · $56,250: 6% · $60,000: 2% · $63,750: 1%

## Ether: $1,458.01 at 2026-12-12 19:00 UTC
**next hour** (2026-12-12 20:00 UTC): $1,420: 100% · $1,430: 100% · $1,440: 98% · $1,450: 91% · $1,460: 36% · $1,470: 5% · $1,480: 1% · $1,490: 0% · $1,500: 0%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $1,380: 100% · $1,400: 99% · $1,420: 98% · $1,440: 90% · $1,460: 45% · $1,480: 8% · $1,500: 2% · $1,520: 1% · $1,540: 0%

**one week** (2026-12-19 19:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 90% · $1,430: 65% · $1,540: 27% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'our_p', 'settled_utc', 'payout', 'serie).
- 2212 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1158, forecaster 0.1492.
- If the forecaster had bought whenever it disagreed by more than the fee: 1862 trades, -1.6 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
