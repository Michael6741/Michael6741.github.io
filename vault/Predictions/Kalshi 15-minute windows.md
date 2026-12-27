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

- Windows on record: 1158 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.136%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 02:15–02:30 | $49,193.95 | $49,157.39 | -0.074% | DOWN |
| 12-27 02:00–02:15 | $49,238.92 | $49,193.95 | -0.091% | DOWN |
| 12-27 01:45–02:00 | $49,256.72 | $49,238.92 | -0.036% | DOWN |
| 12-27 01:30–01:45 | $49,270.50 | $49,256.72 | -0.028% | DOWN |
| 12-27 01:15–01:30 | $49,168.79 | $49,270.50 | +0.207% | UP |
| 12-27 01:00–01:15 | $49,222.69 | $49,168.79 | -0.110% | DOWN |
| 12-27 00:45–01:00 | $49,322.08 | $49,222.69 | -0.202% | DOWN |
| 12-27 00:30–00:45 | $49,391.23 | $49,322.08 | -0.140% | DOWN |

## ETH

- Windows on record: 1158 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 356 up / 316 down (53% up)
- Typical move last 24h: ±0.140%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 02:15–02:30 | $1,577.35 | $1,575.65 | -0.108% | DOWN |
| 12-27 02:00–02:15 | $1,579.04 | $1,577.35 | -0.107% | DOWN |
| 12-27 01:45–02:00 | $1,579.29 | $1,579.04 | -0.016% | DOWN |
| 12-27 01:30–01:45 | $1,579.33 | $1,579.29 | -0.003% | DOWN |
| 12-27 01:15–01:30 | $1,575.57 | $1,579.33 | +0.239% | UP |
| 12-27 01:00–01:15 | $1,576.66 | $1,575.57 | -0.069% | DOWN |
| 12-27 00:45–01:00 | $1,579.67 | $1,576.66 | -0.191% | DOWN |
| 12-27 00:30–00:45 | $1,580.74 | $1,579.67 | -0.068% | DOWN |

Updated 2026-12-27 02:36 UTC. Data: `data/kalshi/windows15.csv`.
