---
type: forecast
updated: 2026-12-11T00:33:35+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $47,107.71 at 2026-12-11 00:00 UTC
**next hour** (2026-12-11 01:00 UTC): $46,000: 99% · $46,250: 99% · $46,500: 97% · $46,750: 92% · $47,000: 70% · $47,250: 27% · $47,500: 7% · $47,750: 3% · $48,000: 1%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $40,500: 99% · $42,000: 99% · $43,500: 96% · $45,000: 89% · $46,500: 69% · $48,000: 31% · $49,500: 11% · $51,000: 4% · $52,500: 2%

**one week** (2026-12-18 00:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 93% · $45,000: 76% · $48,750: 37% · $52,500: 14% · $56,250: 5% · $60,000: 2% · $63,750: 1%

## Ether: $1,450.34 at 2026-12-11 00:00 UTC
**next hour** (2026-12-11 01:00 UTC): $1,410: 100% · $1,420: 99% · $1,430: 98% · $1,440: 91% · $1,450: 53% · $1,460: 10% · $1,470: 3% · $1,480: 1% · $1,490: 0%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,280: 99% · $1,320: 97% · $1,360: 94% · $1,400: 85% · $1,440: 62% · $1,480: 29% · $1,520: 13% · $1,560: 5% · $1,600: 2%

**one week** (2026-12-18 00:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 89% · $1,430: 62% · $1,540: 26% · $1,650: 10% · $1,760: 4% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'settled_utc', 'our_p', 'contracts', 'pr).
- 1092 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1328, forecaster 0.1698.
- If the forecaster had bought whenever it disagreed by more than the fee: 894 trades, -1.1 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
