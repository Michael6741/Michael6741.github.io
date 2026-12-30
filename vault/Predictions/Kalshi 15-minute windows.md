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

- Windows on record: 1446 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.148%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 02:15–02:30 | $48,146.01 | $48,369.35 | +0.464% | UP |
| 12-30 02:00–02:15 | $48,137.23 | $48,146.01 | +0.018% | UP |
| 12-30 01:45–02:00 | $48,254.67 | $48,137.23 | -0.243% | DOWN |
| 12-30 01:30–01:45 | $48,154.15 | $48,254.67 | +0.209% | UP |
| 12-30 01:15–01:30 | $47,986.81 | $48,154.15 | +0.349% | UP |
| 12-30 01:00–01:15 | $48,137.45 | $47,986.81 | -0.313% | DOWN |
| 12-30 00:45–01:00 | $48,130.20 | $48,137.45 | +0.015% | UP |
| 12-30 00:30–00:45 | $48,056.66 | $48,130.20 | +0.153% | UP |

## ETH

- Windows on record: 1446 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.156%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 02:15–02:30 | $1,539.85 | $1,547.01 | +0.465% | UP |
| 12-30 02:00–02:15 | $1,539.19 | $1,539.85 | +0.043% | UP |
| 12-30 01:45–02:00 | $1,543.00 | $1,539.19 | -0.247% | DOWN |
| 12-30 01:30–01:45 | $1,541.38 | $1,543.00 | +0.105% | UP |
| 12-30 01:15–01:30 | $1,534.25 | $1,541.38 | +0.465% | UP |
| 12-30 01:00–01:15 | $1,539.86 | $1,534.25 | -0.364% | DOWN |
| 12-30 00:45–01:00 | $1,541.36 | $1,539.86 | -0.097% | DOWN |
| 12-30 00:30–00:45 | $1,538.97 | $1,541.36 | +0.155% | UP |

Updated 2026-12-30 02:40 UTC. Data: `data/kalshi/windows15.csv`.
