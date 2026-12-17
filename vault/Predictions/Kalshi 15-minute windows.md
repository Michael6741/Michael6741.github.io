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

- Windows on record: 258 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 120 up / 138 down (47% up)
- Typical move last 24h: ±0.262%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 15:15–15:30 | $45,758.00 | $45,277.19 | -1.051% | DOWN |
| 12-17 15:00–15:15 | $45,956.45 | $45,758.00 | -0.432% | DOWN |
| 12-17 14:45–15:00 | $45,253.63 | $45,956.45 | +1.553% | UP |
| 12-17 14:30–14:45 | $45,194.14 | $45,253.63 | +0.132% | UP |
| 12-17 14:15–14:30 | $45,353.80 | $45,194.14 | -0.352% | DOWN |
| 12-17 14:00–14:15 | $45,515.60 | $45,353.80 | -0.355% | DOWN |
| 12-17 13:45–14:00 | $45,443.24 | $45,515.60 | +0.159% | UP |
| 12-17 13:30–13:45 | $45,538.73 | $45,443.24 | -0.210% | DOWN |

## ETH

- Windows on record: 258 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 134 up / 124 down (52% up)
- Typical move last 24h: ±0.297%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 15:15–15:30 | $1,477.68 | $1,458.78 | -1.279% | DOWN |
| 12-17 15:00–15:15 | $1,481.57 | $1,477.68 | -0.263% | DOWN |
| 12-17 14:45–15:00 | $1,442.92 | $1,481.57 | +2.679% | UP |
| 12-17 14:30–14:45 | $1,439.22 | $1,442.92 | +0.257% | UP |
| 12-17 14:15–14:30 | $1,447.13 | $1,439.22 | -0.547% | DOWN |
| 12-17 14:00–14:15 | $1,446.30 | $1,447.13 | +0.057% | UP |
| 12-17 13:45–14:00 | $1,438.33 | $1,446.30 | +0.554% | UP |
| 12-17 13:30–13:45 | $1,439.38 | $1,438.33 | -0.073% | DOWN |

Updated 2026-12-17 15:33 UTC. Data: `data/kalshi/windows15.csv`.
