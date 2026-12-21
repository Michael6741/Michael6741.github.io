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

- Windows on record: 606 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 289 up / 317 down (48% up)
- Typical move last 24h: ±0.189%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 06:15–06:30 | $45,683.10 | $45,889.53 | +0.452% | UP |
| 12-21 06:00–06:15 | $45,714.21 | $45,683.10 | -0.068% | DOWN |
| 12-21 05:45–06:00 | $45,567.83 | $45,714.21 | +0.321% | UP |
| 12-21 05:30–05:45 | $45,571.93 | $45,567.83 | -0.009% | DOWN |
| 12-21 05:15–05:30 | $45,614.64 | $45,571.93 | -0.094% | DOWN |
| 12-21 05:00–05:15 | $45,643.95 | $45,614.64 | -0.064% | DOWN |
| 12-21 04:45–05:00 | $45,608.79 | $45,643.95 | +0.077% | UP |
| 12-21 04:30–04:45 | $45,568.11 | $45,608.79 | +0.089% | UP |

## ETH

- Windows on record: 606 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 313 up / 293 down (52% up)
- Typical move last 24h: ±0.209%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 06:15–06:30 | $1,511.19 | $1,518.98 | +0.515% | UP |
| 12-21 06:00–06:15 | $1,512.80 | $1,511.19 | -0.106% | DOWN |
| 12-21 05:45–06:00 | $1,507.59 | $1,512.80 | +0.346% | UP |
| 12-21 05:30–05:45 | $1,506.72 | $1,507.59 | +0.058% | UP |
| 12-21 05:15–05:30 | $1,506.33 | $1,506.72 | +0.026% | UP |
| 12-21 05:00–05:15 | $1,508.64 | $1,506.33 | -0.153% | DOWN |
| 12-21 04:45–05:00 | $1,506.55 | $1,508.64 | +0.139% | UP |
| 12-21 04:30–04:45 | $1,507.24 | $1,506.55 | -0.046% | DOWN |

Updated 2026-12-21 06:33 UTC. Data: `data/kalshi/windows15.csv`.
