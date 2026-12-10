---
type: forecast
updated: 2026-12-10T03:33:24+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $48,910.56 at 2026-12-10 03:00 UTC
**next hour** (2026-12-10 04:00 UTC): $48,000: 98% · $48,250: 95% · $48,500: 89% · $48,750: 71% · $49,000: 39% · $49,250: 16% · $49,500: 6% · $49,750: 3% · $50,000: 2%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $43,750: 98% · $45,000: 96% · $46,250: 92% · $47,500: 81% · $48,750: 57% · $50,000: 28% · $51,250: 13% · $52,500: 6% · $53,750: 3%

**one week** (2026-12-17 03:00 UTC): $33,750: 100% · $37,500: 99% · $41,250: 97% · $45,000: 88% · $48,750: 56% · $52,500: 21% · $56,250: 8% · $60,000: 3% · $63,750: 1%

## Ether: $1,481.38 at 2026-12-10 03:00 UTC
**next hour** (2026-12-10 04:00 UTC): $1,440: 99% · $1,450: 98% · $1,460: 94% · $1,470: 85% · $1,480: 56% · $1,490: 23% · $1,500: 8% · $1,510: 3% · $1,520: 2%

**next 00:00 UTC close** (2026-12-11 00:00 UTC): $1,320: 99% · $1,360: 97% · $1,400: 93% · $1,440: 82% · $1,480: 54% · $1,520: 24% · $1,560: 10% · $1,600: 4% · $1,640: 2%

**one week** (2026-12-17 03:00 UTC): $960: 100% · $1,080: 99% · $1,200: 97% · $1,320: 92% · $1,440: 70% · $1,560: 28% · $1,680: 10% · $1,800: 4% · $1,920: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'cost', 'placed_utc', 'kalshi_mid', 'our).
- 644 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1264, forecaster 0.1806.
- If the forecaster had bought whenever it disagreed by more than the fee: 555 trades, +0.5 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
