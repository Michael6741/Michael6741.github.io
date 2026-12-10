---
type: forecast
updated: 2026-12-10T02:36:40+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $48,942.22 at 2026-12-10 02:00 UTC
**next hour** (2026-12-10 03:00 UTC): $48,000: 97% · $48,250: 95% · $48,500: 88% · $48,750: 73% · $49,000: 44% · $49,250: 20% · $49,500: 8% · $49,750: 4% · $50,000: 2%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $43,500: 98% · $45,000: 96% · $46,500: 90% · $48,000: 74% · $49,500: 39% · $51,000: 16% · $52,500: 7% · $54,000: 3% · $55,500: 2%

**one week** (2026-12-17 02:00 UTC): $33,750: 100% · $37,500: 99% · $41,250: 97% · $45,000: 88% · $48,750: 56% · $52,500: 21% · $56,250: 8% · $60,000: 3% · $63,750: 1%

## Ether: $1,473.72 at 2026-12-10 02:00 UTC
**next hour** (2026-12-10 03:00 UTC): $1,430: 99% · $1,440: 98% · $1,450: 95% · $1,460: 87% · $1,470: 64% · $1,480: 30% · $1,490: 11% · $1,500: 4% · $1,510: 2%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $1,320: 98% · $1,360: 96% · $1,400: 91% · $1,440: 78% · $1,480: 47% · $1,520: 21% · $1,560: 9% · $1,600: 4% · $1,640: 2%

**one week** (2026-12-17 02:00 UTC): $990: 100% · $1,100: 99% · $1,210: 97% · $1,320: 91% · $1,430: 70% · $1,540: 31% · $1,650: 12% · $1,760: 5% · $1,870: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'placed_utc', 'price', 'cap', 'profit', ).
- 630 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1276, forecaster 0.1818.
- If the forecaster had bought whenever it disagreed by more than the fee: 541 trades, +0.3 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
