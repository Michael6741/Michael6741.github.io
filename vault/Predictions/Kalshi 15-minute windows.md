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

- Windows on record: 238 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 112 up / 126 down (47% up)
- Typical move last 24h: ±0.257%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 10:15–10:30 | $45,117.28 | $45,229.70 | +0.249% | UP |
| 12-17 10:00–10:15 | $44,913.04 | $45,117.28 | +0.455% | UP |
| 12-17 07:45–08:00 | $45,203.86 | $45,182.10 | -0.048% | DOWN |
| 12-17 07:30–07:45 | $45,199.64 | $45,203.86 | +0.009% | UP |
| 12-17 07:15–07:30 | $45,079.54 | $45,199.64 | +0.266% | UP |
| 12-17 07:00–07:15 | $45,048.30 | $45,079.54 | +0.069% | UP |
| 12-17 06:45–07:00 | $45,093.18 | $45,048.30 | -0.100% | DOWN |
| 12-17 06:30–06:45 | $44,966.03 | $45,093.18 | +0.283% | UP |

## ETH

- Windows on record: 238 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 122 up / 116 down (51% up)
- Typical move last 24h: ±0.260%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 10:15–10:30 | $1,410.58 | $1,411.75 | +0.083% | UP |
| 12-17 10:00–10:15 | $1,406.22 | $1,410.58 | +0.310% | UP |
| 12-17 07:45–08:00 | $1,407.75 | $1,406.62 | -0.080% | DOWN |
| 12-17 07:30–07:45 | $1,407.21 | $1,407.75 | +0.038% | UP |
| 12-17 07:15–07:30 | $1,405.09 | $1,407.21 | +0.151% | UP |
| 12-17 07:00–07:15 | $1,404.53 | $1,405.09 | +0.040% | UP |
| 12-17 06:45–07:00 | $1,404.11 | $1,404.53 | +0.030% | UP |
| 12-17 06:30–06:45 | $1,401.64 | $1,404.11 | +0.176% | UP |

Updated 2026-12-17 10:33 UTC. Data: `data/kalshi/windows15.csv`.
