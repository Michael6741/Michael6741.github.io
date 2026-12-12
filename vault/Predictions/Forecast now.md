---
type: forecast
updated: 2026-12-12T00:33:40+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,880.00 at 2026-12-12 00:00 UTC
**next hour** (2026-12-12 01:00 UTC): $46,000: 99% · $46,250: 97% · $46,500: 93% · $46,750: 73% · $47,000: 30% · $47,250: 8% · $47,500: 3% · $47,750: 2% · $48,000: 1%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $40,500: 99% · $42,000: 98% · $43,500: 96% · $45,000: 88% · $46,500: 64% · $48,000: 26% · $49,500: 9% · $51,000: 3% · $52,500: 2%

**one week** (2026-12-19 00:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 93% · $45,000: 75% · $48,750: 34% · $52,500: 13% · $56,250: 4% · $60,000: 2% · $63,750: 1%

## Ether: $1,446.51 at 2026-12-12 00:00 UTC
**next hour** (2026-12-12 01:00 UTC): $1,410: 100% · $1,420: 99% · $1,430: 96% · $1,440: 83% · $1,450: 31% · $1,460: 6% · $1,470: 2% · $1,480: 1% · $1,490: 0%

**next 00:00 UTC close** (2026-12-13 00:00 UTC): $1,280: 99% · $1,320: 97% · $1,360: 93% · $1,400: 83% · $1,440: 58% · $1,480: 27% · $1,520: 12% · $1,560: 5% · $1,600: 2%

**one week** (2026-12-19 00:00 UTC): $990: 100% · $1,100: 99% · $1,210: 96% · $1,320: 88% · $1,430: 60% · $1,540: 25% · $1,650: 10% · $1,760: 4% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'our_p', 'floor', 'payout', 'kalshi_mid').
- 1932 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1264, forecaster 0.1575.
- If the forecaster had bought whenever it disagreed by more than the fee: 1586 trades, -1.1 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
