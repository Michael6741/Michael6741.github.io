---
type: forecast
updated: 2026-12-13T08:33:24+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $48,628.05 at 2026-12-13 08:00 UTC
**next hour** (2026-12-13 09:00 UTC): $47,750: 99% · $48,000: 98% · $48,250: 94% · $48,500: 76% · $48,750: 27% · $49,000: 6% · $49,250: 2% · $49,500: 1% · $49,750: 0%

**next 00:00 UTC close** (2026-12-14 00:00 UTC): $43,750: 99% · $45,000: 98% · $46,250: 95% · $47,500: 84% · $48,750: 48% · $50,000: 16% · $51,250: 5% · $52,500: 2% · $53,750: 1%

**one week** (2026-12-20 08:00 UTC): $33,750: 99% · $37,500: 98% · $41,250: 96% · $45,000: 85% · $48,750: 52% · $52,500: 21% · $56,250: 8% · $60,000: 3% · $63,750: 1%

## Ether: $1,492.41 at 2026-12-13 08:00 UTC
**next hour** (2026-12-13 09:00 UTC): $1,450: 100% · $1,460: 100% · $1,470: 99% · $1,480: 96% · $1,490: 68% · $1,500: 11% · $1,510: 2% · $1,520: 1% · $1,530: 0%

**next 00:00 UTC close** (2026-12-14 00:00 UTC): $1,320: 99% · $1,360: 98% · $1,400: 96% · $1,440: 89% · $1,480: 66% · $1,520: 27% · $1,560: 10% · $1,600: 3% · $1,640: 1%

**one week** (2026-12-20 08:00 UTC): $960: 100% · $1,080: 99% · $1,200: 98% · $1,320: 92% · $1,440: 73% · $1,560: 31% · $1,680: 12% · $1,800: 5% · $1,920: 3%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'our_p', 'payout', 'settled_utc', 'price).
- 2590 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1083, forecaster 0.1443.
- If the forecaster had bought whenever it disagreed by more than the fee: 2213 trades, -1.9 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
