---
type: forecast
updated: 2026-12-15T01:33:43+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $45,679.22 at 2026-12-15 01:00 UTC
**next hour** (2026-12-15 02:00 UTC): $44,750: 99% · $45,000: 97% · $45,250: 92% · $45,500: 76% · $45,750: 40% · $46,000: 14% · $46,250: 5% · $46,500: 2% · $46,750: 1%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $41,250: 99% · $42,500: 97% · $43,750: 91% · $45,000: 73% · $46,250: 35% · $47,500: 13% · $48,750: 5% · $50,000: 2% · $51,250: 1%

**one week** (2026-12-22 01:00 UTC): $31,500: 99% · $35,000: 99% · $38,500: 96% · $42,000: 87% · $45,500: 56% · $49,000: 22% · $52,500: 9% · $56,000: 3% · $59,500: 2%

## Ether: $1,389.08 at 2026-12-15 01:00 UTC
**next hour** (2026-12-15 02:00 UTC): $1,350: 99% · $1,360: 97% · $1,370: 93% · $1,380: 81% · $1,390: 47% · $1,400: 17% · $1,410: 6% · $1,420: 3% · $1,430: 1%

**next 00:00 UTC close** (2026-12-16 00:00 UTC): $1,240: 98% · $1,280: 96% · $1,320: 91% · $1,360: 76% · $1,400: 42% · $1,440: 18% · $1,480: 7% · $1,520: 3% · $1,560: 2%

**one week** (2026-12-22 01:00 UTC): $990: 99% · $1,100: 98% · $1,210: 93% · $1,320: 78% · $1,430: 39% · $1,540: 15% · $1,650: 6% · $1,760: 3% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'price', 'settled_utc', 'contracts', 'be).
- 3570 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1034, forecaster 0.1464.
- If the forecaster had bought whenever it disagreed by more than the fee: 3105 trades, -4.3 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
