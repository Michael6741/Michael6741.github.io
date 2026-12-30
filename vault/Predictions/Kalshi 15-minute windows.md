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

- Windows on record: 1450 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.156%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 03:15–03:30 | $48,280.62 | $48,179.34 | -0.210% | DOWN |
| 12-30 03:00–03:15 | $48,168.93 | $48,280.62 | +0.232% | UP |
| 12-30 02:45–03:00 | $48,086.70 | $48,168.93 | +0.171% | UP |
| 12-30 02:30–02:45 | $48,369.35 | $48,086.70 | -0.584% | DOWN |
| 12-30 02:15–02:30 | $48,146.01 | $48,369.35 | +0.464% | UP |
| 12-30 02:00–02:15 | $48,137.23 | $48,146.01 | +0.018% | UP |
| 12-30 01:45–02:00 | $48,254.67 | $48,137.23 | -0.243% | DOWN |
| 12-30 01:30–01:45 | $48,154.15 | $48,254.67 | +0.209% | UP |

## ETH

- Windows on record: 1450 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.162%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 03:15–03:30 | $1,547.52 | $1,544.51 | -0.195% | DOWN |
| 12-30 03:00–03:15 | $1,543.27 | $1,547.52 | +0.275% | UP |
| 12-30 02:45–03:00 | $1,540.55 | $1,543.27 | +0.177% | UP |
| 12-30 02:30–02:45 | $1,547.01 | $1,540.55 | -0.418% | DOWN |
| 12-30 02:15–02:30 | $1,539.85 | $1,547.01 | +0.465% | UP |
| 12-30 02:00–02:15 | $1,539.19 | $1,539.85 | +0.043% | UP |
| 12-30 01:45–02:00 | $1,543.00 | $1,539.19 | -0.247% | DOWN |
| 12-30 01:30–01:45 | $1,541.38 | $1,543.00 | +0.105% | UP |

Updated 2026-12-30 03:33 UTC. Data: `data/kalshi/windows15.csv`.
