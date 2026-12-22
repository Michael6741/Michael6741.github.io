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

- Windows on record: 706 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 324 up / 348 down (48% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 07:15–07:30 | $44,758.81 | $44,828.18 | +0.155% | UP |
| 12-22 07:00–07:15 | $44,809.04 | $44,758.81 | -0.112% | DOWN |
| 12-22 06:45–07:00 | $44,719.64 | $44,809.04 | +0.200% | UP |
| 12-22 06:30–06:45 | $44,896.56 | $44,719.64 | -0.394% | DOWN |
| 12-22 06:15–06:30 | $44,817.19 | $44,896.56 | +0.177% | UP |
| 12-22 06:00–06:15 | $44,755.71 | $44,817.19 | +0.137% | UP |
| 12-22 05:45–06:00 | $44,876.24 | $44,755.71 | -0.269% | DOWN |
| 12-22 05:30–05:45 | $45,009.90 | $44,876.24 | -0.297% | DOWN |

## ETH

- Windows on record: 706 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.246%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 07:15–07:30 | $1,448.74 | $1,450.17 | +0.099% | UP |
| 12-22 07:00–07:15 | $1,453.78 | $1,448.74 | -0.347% | DOWN |
| 12-22 06:45–07:00 | $1,452.43 | $1,453.78 | +0.093% | UP |
| 12-22 06:30–06:45 | $1,463.01 | $1,452.43 | -0.723% | DOWN |
| 12-22 06:15–06:30 | $1,462.09 | $1,463.01 | +0.063% | UP |
| 12-22 06:00–06:15 | $1,458.93 | $1,462.09 | +0.217% | UP |
| 12-22 05:45–06:00 | $1,464.33 | $1,458.93 | -0.369% | DOWN |
| 12-22 05:30–05:45 | $1,467.87 | $1,464.33 | -0.241% | DOWN |

Updated 2026-12-22 07:33 UTC. Data: `data/kalshi/windows15.csv`.
