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

- Windows on record: 1114 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.159%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 15:15–15:30 | $49,335.16 | $49,391.78 | +0.115% | UP |
| 12-26 15:00–15:15 | $49,278.89 | $49,335.16 | +0.114% | UP |
| 12-26 14:45–15:00 | $49,356.63 | $49,278.89 | -0.158% | DOWN |
| 12-26 14:30–14:45 | $49,306.59 | $49,356.63 | +0.102% | UP |
| 12-26 14:15–14:30 | $49,390.46 | $49,306.59 | -0.170% | DOWN |
| 12-26 14:00–14:15 | $49,392.90 | $49,390.46 | -0.005% | DOWN |
| 12-26 13:45–14:00 | $49,264.90 | $49,392.90 | +0.260% | UP |
| 12-26 13:30–13:45 | $49,296.94 | $49,264.90 | -0.065% | DOWN |

## ETH

- Windows on record: 1114 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.173%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 15:15–15:30 | $1,577.41 | $1,577.33 | -0.005% | DOWN |
| 12-26 15:00–15:15 | $1,574.78 | $1,577.41 | +0.167% | UP |
| 12-26 14:45–15:00 | $1,576.04 | $1,574.78 | -0.080% | DOWN |
| 12-26 14:30–14:45 | $1,574.73 | $1,576.04 | +0.083% | UP |
| 12-26 14:15–14:30 | $1,576.07 | $1,574.73 | -0.085% | DOWN |
| 12-26 14:00–14:15 | $1,576.64 | $1,576.07 | -0.036% | DOWN |
| 12-26 13:45–14:00 | $1,574.32 | $1,576.64 | +0.147% | UP |
| 12-26 13:30–13:45 | $1,575.89 | $1,574.32 | -0.100% | DOWN |

Updated 2026-12-26 15:34 UTC. Data: `data/kalshi/windows15.csv`.
