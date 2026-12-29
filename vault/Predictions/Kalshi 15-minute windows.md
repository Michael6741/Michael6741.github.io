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

- Windows on record: 1374 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.166%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 08:15–08:30 | $48,500.40 | $48,585.93 | +0.176% | UP |
| 12-29 08:00–08:15 | $48,456.70 | $48,500.40 | +0.090% | UP |
| 12-29 07:45–08:00 | $48,561.74 | $48,456.70 | -0.216% | DOWN |
| 12-29 07:30–07:45 | $48,813.08 | $48,561.74 | -0.515% | DOWN |
| 12-29 07:15–07:30 | $48,817.17 | $48,813.08 | -0.008% | DOWN |
| 12-29 07:00–07:15 | $48,892.54 | $48,817.17 | -0.154% | DOWN |
| 12-29 06:45–07:00 | $48,950.39 | $48,892.54 | -0.118% | DOWN |
| 12-29 06:30–06:45 | $48,911.40 | $48,950.39 | +0.080% | UP |

## ETH

- Windows on record: 1374 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 356 up / 316 down (53% up)
- Typical move last 24h: ±0.180%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 08:15–08:30 | $1,553.56 | $1,557.03 | +0.223% | UP |
| 12-29 08:00–08:15 | $1,554.18 | $1,553.56 | -0.040% | DOWN |
| 12-29 07:45–08:00 | $1,557.49 | $1,554.18 | -0.212% | DOWN |
| 12-29 07:30–07:45 | $1,567.05 | $1,557.49 | -0.610% | DOWN |
| 12-29 07:15–07:30 | $1,568.35 | $1,567.05 | -0.083% | DOWN |
| 12-29 07:00–07:15 | $1,570.36 | $1,568.35 | -0.128% | DOWN |
| 12-29 06:45–07:00 | $1,572.01 | $1,570.36 | -0.105% | DOWN |
| 12-29 06:30–06:45 | $1,572.32 | $1,572.01 | -0.020% | DOWN |

Updated 2026-12-29 08:34 UTC. Data: `data/kalshi/windows15.csv`.
