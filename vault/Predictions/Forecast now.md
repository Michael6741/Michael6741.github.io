---
type: forecast
updated: 2026-12-12T08:33:44+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,463.56 at 2026-12-12 08:00 UTC
**next hour** (2026-12-12 09:00 UTC): $46,500: 99% · $46,750: 97% · $47,000: 94% · $47,250: 80% · $47,500: 45% · $47,750: 15% · $48,000: 5% · $48,250: 2% · $48,500: 1%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $42,500: 99% · $43,750: 98% · $45,000: 95% · $46,250: 83% · $47,500: 52% · $48,750: 19% · $50,000: 7% · $51,250: 2% · $52,500: 1%

**one week** (2026-12-19 08:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 94% · $45,000: 79% · $48,750: 40% · $52,500: 15% · $56,250: 5% · $60,000: 2% · $63,750: 1%

## Ether: $1,458.55 at 2026-12-12 08:00 UTC
**next hour** (2026-12-12 09:00 UTC): $1,420: 100% · $1,430: 99% · $1,440: 97% · $1,450: 86% · $1,460: 43% · $1,470: 9% · $1,480: 3% · $1,490: 1% · $1,500: 0%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $1,280: 99% · $1,320: 99% · $1,360: 97% · $1,400: 91% · $1,440: 71% · $1,480: 31% · $1,520: 12% · $1,560: 4% · $1,600: 2%

**one week** (2026-12-19 08:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 90% · $1,430: 65% · $1,540: 27% · $1,650: 11% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'kalshi_mid', 'series', 'profit', 'settl).
- 2044 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1214, forecaster 0.1542.
- If the forecaster had bought whenever it disagreed by more than the fee: 1696 trades, -1.4 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
