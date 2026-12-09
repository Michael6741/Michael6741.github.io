---
type: forecast
updated: 2026-12-09T22:34:55+00:00
---
# Forecast now

*Rewritten every hour by `bot/forecast_live.py`: hand edits here are lost.*

The [[BTC and ETH forecaster]]'s chances that Bitcoin and Ether finish above each price. It forecasts how far the price can move, not which way (see [[Forecast lab (Dec 2026)]] for why).

## Bitcoin: $50,002.38 at 2026-12-09 22:00 UTC
**next hour** (2026-12-09 23:00 UTC): $49,000: 98% · $49,250: 96% · $49,500: 91% · $49,750: 78% · $50,000: 52% · $50,250: 24% · $50,500: 10% · $50,750: 5% · $51,000: 3%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $48,000: 99% · $48,500: 99% · $49,000: 96% · $49,500: 87% · $50,000: 51% · $50,500: 14% · $51,000: 4% · $51,500: 2% · $52,000: 1%

**one week** (2026-12-16 22:00 UTC): $36,000: 99% · $40,000: 98% · $44,000: 94% · $48,000: 76% · $52,000: 33% · $56,000: 11% · $60,000: 4% · $64,000: 2% · $68,000: 1%

## Ether: $1,502.72 at 2026-12-09 22:00 UTC
**next hour** (2026-12-09 23:00 UTC): $1,460: 98% · $1,470: 97% · $1,480: 93% · $1,490: 83% · $1,500: 59% · $1,510: 30% · $1,520: 12% · $1,530: 5% · $1,540: 3%

**next 00:00 UTC close** (2026-12-10 00:00 UTC): $1,460: 97% · $1,470: 95% · $1,480: 90% · $1,490: 79% · $1,500: 58% · $1,510: 33% · $1,520: 16% · $1,530: 8% · $1,540: 4%

**one week** (2026-12-16 22:00 UTC): $1,080: 99% · $1,200: 98% · $1,320: 93% · $1,440: 76% · $1,560: 34% · $1,680: 12% · $1,800: 5% · $1,920: 3% · $2,040: 2%

## Against Kalshi's real prices (read-only watch)
- Kalshi could not be reached this hour (dict contains fields not in fieldnames: 'side', 'cap', 'series', 'settled_utc', ).
- 574 settled Kalshi markets logged. Brier (lower is better): Kalshi's price 0.1305, forecaster 0.1786.
- If the forecaster had bought whenever it disagreed by more than the fee: 486 trades, +1.9 cents per $1 contract (paper only).
- Hundreds of settled markets are needed before this means anything, and many hourly markets share the same price path, so they are not independent.

See also: [[Prediction market]] · [[Forecast lab (Dec 2026)]] · [[Home]]
