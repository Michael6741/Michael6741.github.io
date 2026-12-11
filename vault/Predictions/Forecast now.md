---
type: forecast
updated: 2026-12-11T08:33:34+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $46,255.29 at 2026-12-11 08:00 UTC
**next hour** (2026-12-11 09:00 UTC): $45,250: 99% · $45,500: 98% · $45,750: 95% · $46,000: 84% · $46,250: 52% · $46,500: 18% · $46,750: 6% · $47,000: 3% · $47,250: 1%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $42,000: 99% · $43,000: 97% · $44,000: 93% · $45,000: 84% · $46,000: 62% · $47,000: 30% · $48,000: 13% · $49,000: 6% · $50,000: 3%

**one week** (2026-12-18 08:00 UTC): $31,500: 99% · $35,000: 99% · $38,500: 97% · $42,000: 89% · $45,500: 65% · $49,000: 27% · $52,500: 11% · $56,000: 4% · $59,500: 2%

## Ether: $1,432.21 at 2026-12-11 08:00 UTC
**next hour** (2026-12-11 09:00 UTC): $1,390: 100% · $1,400: 99% · $1,410: 98% · $1,420: 92% · $1,430: 63% · $1,440: 16% · $1,450: 4% · $1,460: 1% · $1,470: 0%

**next 00:00 UTC close** (2026-12-12 00:00 UTC): $1,320: 98% · $1,350: 95% · $1,380: 89% · $1,410: 74% · $1,440: 44% · $1,470: 21% · $1,500: 9% · $1,530: 4% · $1,560: 2%

**one week** (2026-12-18 08:00 UTC): $990: 100% · $1,100: 98% · $1,210: 96% · $1,320: 86% · $1,430: 55% · $1,540: 22% · $1,650: 9% · $1,760: 4% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'kalshi_mid', 'our_p', 'contracts', 'pri).
- 1204 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1344, forecaster 0.1690.
- If the forecaster had bought whenever it disagreed by more than the fee: 1002 trades, -0.9 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
