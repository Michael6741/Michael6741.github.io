---
type: forecast
updated: 2026-12-09T10:33:25+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $48,144.48 at 2026-12-09 10:00 UTC
**next hour** (2026-12-09 11:00 UTC): $47,250: 99% · $47,500: 98% · $47,750: 94% · $48,000: 77% · $48,250: 30% · $48,500: 7% · $48,750: 3% · $49,000: 1% · $49,250: 1%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $44,000: 98% · $45,000: 97% · $46,000: 92% · $47,000: 82% · $48,000: 58% · $49,000: 28% · $50,000: 12% · $51,000: 6% · $52,000: 3%

**one week** (2026-12-16 10:00 UTC): $33,750: 99% · $37,500: 99% · $41,250: 96% · $45,000: 84% · $48,750: 47% · $52,500: 17% · $56,250: 6% · $60,000: 2% · $63,750: 1%

## Ether: $1,435.41 at 2026-12-09 10:00 UTC
**next hour** (2026-12-09 11:00 UTC): $1,400: 100% · $1,410: 99% · $1,420: 96% · $1,430: 80% · $1,440: 25% · $1,450: 5% · $1,460: 1% · $1,470: 0% · $1,480: 0%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,320: 98% · $1,350: 96% · $1,380: 91% · $1,410: 78% · $1,440: 47% · $1,470: 21% · $1,500: 9% · $1,530: 4% · $1,560: 2%

**one week** (2026-12-16 10:00 UTC): $990: 100% · $1,100: 99% · $1,210: 96% · $1,320: 87% · $1,430: 57% · $1,540: 22% · $1,650: 9% · $1,760: 4% · $1,870: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'cap', 'kalshi_mid', 'floor', 'payout', ).
- 196 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.0722, forecaster 0.1608.
- If the forecaster had bought whenever it disagreed by more than the fee: 186 trades, -7.1 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
