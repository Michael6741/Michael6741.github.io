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

- Windows on record: 334 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 154 up / 180 down (46% up)
- Typical move last 24h: ±0.256%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 10:15–10:30 | $44,237.65 | $44,220.43 | -0.039% | DOWN |
| 12-18 10:00–10:15 | $44,383.63 | $44,237.65 | -0.329% | DOWN |
| 12-18 09:45–10:00 | $44,524.12 | $44,383.63 | -0.316% | DOWN |
| 12-18 09:30–09:45 | $44,617.27 | $44,524.12 | -0.209% | DOWN |
| 12-18 09:15–09:30 | $44,571.22 | $44,617.27 | +0.103% | UP |
| 12-18 09:00–09:15 | $44,652.78 | $44,571.22 | -0.183% | DOWN |
| 12-18 08:45–09:00 | $44,560.10 | $44,652.78 | +0.208% | UP |
| 12-18 08:30–08:45 | $44,597.34 | $44,560.10 | -0.084% | DOWN |

## ETH

- Windows on record: 334 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 168 up / 166 down (50% up)
- Typical move last 24h: ±0.283%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 10:15–10:30 | $1,423.39 | $1,423.95 | +0.039% | UP |
| 12-18 10:00–10:15 | $1,426.74 | $1,423.39 | -0.235% | DOWN |
| 12-18 09:45–10:00 | $1,430.05 | $1,426.74 | -0.232% | DOWN |
| 12-18 09:30–09:45 | $1,432.00 | $1,430.05 | -0.136% | DOWN |
| 12-18 09:15–09:30 | $1,429.56 | $1,432.00 | +0.171% | UP |
| 12-18 09:00–09:15 | $1,432.52 | $1,429.56 | -0.207% | DOWN |
| 12-18 08:45–09:00 | $1,428.68 | $1,432.52 | +0.269% | UP |
| 12-18 08:30–08:45 | $1,428.11 | $1,428.68 | +0.040% | UP |

Updated 2026-12-18 10:34 UTC. Data: `data/kalshi/windows15.csv`.
