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

- Windows on record: 1398 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.154%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 14:15–14:30 | $48,256.98 | $48,321.42 | +0.134% | UP |
| 12-29 14:00–14:15 | $48,246.63 | $48,256.98 | +0.021% | UP |
| 12-29 13:45–14:00 | $48,132.72 | $48,246.63 | +0.237% | UP |
| 12-29 13:30–13:45 | $48,186.80 | $48,132.72 | -0.112% | DOWN |
| 12-29 13:15–13:30 | $48,257.13 | $48,186.80 | -0.146% | DOWN |
| 12-29 13:00–13:15 | $48,317.32 | $48,257.13 | -0.125% | DOWN |
| 12-29 12:45–13:00 | $48,254.88 | $48,317.32 | +0.129% | UP |
| 12-29 12:30–12:45 | $48,341.58 | $48,254.88 | -0.179% | DOWN |

## ETH

- Windows on record: 1398 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.164%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 14:15–14:30 | $1,546.55 | $1,550.55 | +0.259% | UP |
| 12-29 14:00–14:15 | $1,546.74 | $1,546.55 | -0.012% | DOWN |
| 12-29 13:45–14:00 | $1,544.04 | $1,546.74 | +0.175% | UP |
| 12-29 13:30–13:45 | $1,546.95 | $1,544.04 | -0.188% | DOWN |
| 12-29 13:15–13:30 | $1,547.53 | $1,546.95 | -0.037% | DOWN |
| 12-29 13:00–13:15 | $1,548.22 | $1,547.53 | -0.045% | DOWN |
| 12-29 12:45–13:00 | $1,545.30 | $1,548.22 | +0.189% | UP |
| 12-29 12:30–12:45 | $1,548.83 | $1,545.30 | -0.228% | DOWN |

Updated 2026-12-29 14:36 UTC. Data: `data/kalshi/windows15.csv`.
