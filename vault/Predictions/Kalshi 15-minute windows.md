---
tags: [kalshi, predictions, generated]
---
# Kalshi 15-minute windows

*Written by `bot/kalshi15.py` every hour; hand edits are lost.* Read only: no account, no bets.

Kalshi's 15-minute markets (KXBTC15M, KXETH15M) ask whether [[Bitcoin]] or Ether ends the window at or
above Kalshi's **target price**: the 60-second average of CF Benchmarks' real-time index just before
the window opens. The final price is the same average just before it closes.
Live view: the 15-minute panel on the home page (live Kalshi inside the desktop app).

## BTC

- Windows on record: 754 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 328 up / 344 down (49% up)
- Typical move last 24h: ±0.211%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 19:15–19:30 | $45,153.99 | $45,234.48 | +0.178% | UP |
| 12-22 19:00–19:15 | $45,242.33 | $45,153.99 | -0.195% | DOWN |
| 12-22 18:45–19:00 | $45,233.87 | $45,242.33 | +0.019% | UP |
| 12-22 18:30–18:45 | $45,123.84 | $45,233.87 | +0.244% | UP |
| 12-22 18:15–18:30 | $44,973.08 | $45,123.84 | +0.335% | UP |
| 12-22 18:00–18:15 | $44,992.23 | $44,973.08 | -0.043% | DOWN |
| 12-22 17:45–18:00 | $45,013.71 | $44,992.23 | -0.048% | DOWN |
| 12-22 17:30–17:45 | $44,941.50 | $45,013.71 | +0.161% | UP |

## ETH

- Windows on record: 754 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.253%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 19:15–19:30 | $1,470.45 | $1,473.90 | +0.235% | UP |
| 12-22 19:00–19:15 | $1,473.57 | $1,470.45 | -0.212% | DOWN |
| 12-22 18:45–19:00 | $1,470.86 | $1,473.57 | +0.184% | UP |
| 12-22 18:30–18:45 | $1,465.38 | $1,470.86 | +0.374% | UP |
| 12-22 18:15–18:30 | $1,459.05 | $1,465.38 | +0.434% | UP |
| 12-22 18:00–18:15 | $1,460.02 | $1,459.05 | -0.066% | DOWN |
| 12-22 17:45–18:00 | $1,460.18 | $1,460.02 | -0.011% | DOWN |
| 12-22 17:30–17:45 | $1,457.12 | $1,460.18 | +0.210% | UP |

Updated 2026-12-22 19:34 UTC. Data: `data/kalshi/windows15.csv`.
