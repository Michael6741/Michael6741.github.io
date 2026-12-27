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

- Windows on record: 1154 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.137%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 01:15–01:30 | $49,168.79 | $49,270.50 | +0.207% | UP |
| 12-27 01:00–01:15 | $49,222.69 | $49,168.79 | -0.110% | DOWN |
| 12-27 00:45–01:00 | $49,322.08 | $49,222.69 | -0.202% | DOWN |
| 12-27 00:30–00:45 | $49,391.23 | $49,322.08 | -0.140% | DOWN |
| 12-27 00:15–00:30 | $49,375.98 | $49,391.23 | +0.031% | UP |
| 12-27 00:00–00:15 | $49,288.08 | $49,375.98 | +0.178% | UP |
| 12-26 23:45–00:00 | $49,280.95 | $49,288.08 | +0.015% | UP |
| 12-26 23:30–23:45 | $49,264.03 | $49,280.95 | +0.034% | UP |

## ETH

- Windows on record: 1154 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.143%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 01:15–01:30 | $1,575.57 | $1,579.33 | +0.239% | UP |
| 12-27 01:00–01:15 | $1,576.66 | $1,575.57 | -0.069% | DOWN |
| 12-27 00:45–01:00 | $1,579.67 | $1,576.66 | -0.191% | DOWN |
| 12-27 00:30–00:45 | $1,580.74 | $1,579.67 | -0.068% | DOWN |
| 12-27 00:15–00:30 | $1,579.38 | $1,580.74 | +0.086% | UP |
| 12-27 00:00–00:15 | $1,577.60 | $1,579.38 | +0.113% | UP |
| 12-26 23:45–00:00 | $1,577.73 | $1,577.60 | -0.008% | DOWN |
| 12-26 23:30–23:45 | $1,576.59 | $1,577.73 | +0.072% | UP |

Updated 2026-12-27 01:34 UTC. Data: `data/kalshi/windows15.csv`.
