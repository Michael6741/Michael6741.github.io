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

- Windows on record: 712 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 328 up / 344 down (49% up)
- Typical move last 24h: ±0.199%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 08:45–09:00 | $45,437.44 | $45,477.12 | +0.087% | UP |
| 12-22 08:30–08:45 | $45,221.77 | $45,437.44 | +0.477% | UP |
| 12-22 08:15–08:30 | $44,863.20 | $45,221.77 | +0.799% | UP |
| 12-22 08:00–08:15 | $44,912.07 | $44,863.20 | -0.109% | DOWN |
| 12-22 07:45–08:00 | $44,854.94 | $44,912.07 | +0.127% | UP |
| 12-22 07:30–07:45 | $44,828.18 | $44,854.94 | +0.060% | UP |
| 12-22 07:15–07:30 | $44,758.81 | $44,828.18 | +0.155% | UP |
| 12-22 07:00–07:15 | $44,809.04 | $44,758.81 | -0.112% | DOWN |

## ETH

- Windows on record: 712 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.240%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 08:45–09:00 | $1,466.41 | $1,474.01 | +0.518% | UP |
| 12-22 08:30–08:45 | $1,460.70 | $1,466.41 | +0.391% | UP |
| 12-22 08:15–08:30 | $1,449.63 | $1,460.70 | +0.764% | UP |
| 12-22 08:00–08:15 | $1,451.54 | $1,449.63 | -0.132% | DOWN |
| 12-22 07:45–08:00 | $1,451.11 | $1,451.54 | +0.030% | UP |
| 12-22 07:30–07:45 | $1,450.17 | $1,451.11 | +0.065% | UP |
| 12-22 07:15–07:30 | $1,448.74 | $1,450.17 | +0.099% | UP |
| 12-22 07:00–07:15 | $1,453.78 | $1,448.74 | -0.347% | DOWN |

Updated 2026-12-22 09:00 UTC. Data: `data/kalshi/windows15.csv`.
