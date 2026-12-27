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

- Windows on record: 1162 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.123%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 03:15–03:30 | $49,220.08 | $49,215.70 | -0.009% | DOWN |
| 12-27 03:00–03:15 | $49,176.51 | $49,220.08 | +0.089% | UP |
| 12-27 02:45–03:00 | $49,190.31 | $49,176.51 | -0.028% | DOWN |
| 12-27 02:30–02:45 | $49,157.39 | $49,190.31 | +0.067% | UP |
| 12-27 02:15–02:30 | $49,193.95 | $49,157.39 | -0.074% | DOWN |
| 12-27 02:00–02:15 | $49,238.92 | $49,193.95 | -0.091% | DOWN |
| 12-27 01:45–02:00 | $49,256.72 | $49,238.92 | -0.036% | DOWN |
| 12-27 01:30–01:45 | $49,270.50 | $49,256.72 | -0.028% | DOWN |

## ETH

- Windows on record: 1162 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.128%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 03:15–03:30 | $1,576.53 | $1,576.53 | +0.000% | UP |
| 12-27 03:00–03:15 | $1,575.16 | $1,576.53 | +0.087% | UP |
| 12-27 02:45–03:00 | $1,576.66 | $1,575.16 | -0.095% | DOWN |
| 12-27 02:30–02:45 | $1,575.65 | $1,576.66 | +0.064% | UP |
| 12-27 02:15–02:30 | $1,577.35 | $1,575.65 | -0.108% | DOWN |
| 12-27 02:00–02:15 | $1,579.04 | $1,577.35 | -0.107% | DOWN |
| 12-27 01:45–02:00 | $1,579.29 | $1,579.04 | -0.016% | DOWN |
| 12-27 01:30–01:45 | $1,579.33 | $1,579.29 | -0.003% | DOWN |

Updated 2026-12-27 03:34 UTC. Data: `data/kalshi/windows15.csv`.
