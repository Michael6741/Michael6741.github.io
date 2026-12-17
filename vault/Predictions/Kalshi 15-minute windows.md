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

- Windows on record: 242 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 114 up / 128 down (47% up)
- Typical move last 24h: ±0.253%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 11:15–11:30 | $45,722.50 | $45,681.78 | -0.089% | DOWN |
| 12-17 11:00–11:15 | $45,379.13 | $45,722.50 | +0.757% | UP |
| 12-17 10:45–11:00 | $45,423.10 | $45,379.13 | -0.097% | DOWN |
| 12-17 10:30–10:45 | $45,229.70 | $45,423.10 | +0.428% | UP |
| 12-17 10:15–10:30 | $45,117.28 | $45,229.70 | +0.249% | UP |
| 12-17 10:00–10:15 | $44,913.04 | $45,117.28 | +0.455% | UP |
| 12-17 07:45–08:00 | $45,203.86 | $45,182.10 | -0.048% | DOWN |
| 12-17 07:30–07:45 | $45,199.64 | $45,203.86 | +0.009% | UP |

## ETH

- Windows on record: 242 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 57 up (YES) / 39 down (NO)
- Last 7 days: 125 up / 117 down (52% up)
- Typical move last 24h: ±0.261%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 11:15–11:30 | $1,435.60 | $1,431.51 | -0.285% | DOWN |
| 12-17 11:00–11:15 | $1,422.50 | $1,435.60 | +0.921% | UP |
| 12-17 10:45–11:00 | $1,420.44 | $1,422.50 | +0.145% | UP |
| 12-17 10:30–10:45 | $1,411.75 | $1,420.44 | +0.616% | UP |
| 12-17 10:15–10:30 | $1,410.58 | $1,411.75 | +0.083% | UP |
| 12-17 10:00–10:15 | $1,406.22 | $1,410.58 | +0.310% | UP |
| 12-17 07:45–08:00 | $1,407.75 | $1,406.62 | -0.080% | DOWN |
| 12-17 07:30–07:45 | $1,407.21 | $1,407.75 | +0.038% | UP |

Updated 2026-12-17 11:33 UTC. Data: `data/kalshi/windows15.csv`.
