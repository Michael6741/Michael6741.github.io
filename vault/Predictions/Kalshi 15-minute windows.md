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

- Windows on record: 262 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 124 up / 138 down (47% up)
- Typical move last 24h: ±0.256%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 16:15–16:30 | $45,483.35 | $45,552.48 | +0.152% | UP |
| 12-17 16:00–16:15 | $45,481.69 | $45,483.35 | +0.004% | UP |
| 12-17 15:45–16:00 | $45,462.50 | $45,481.69 | +0.042% | UP |
| 12-17 15:30–15:45 | $45,277.19 | $45,462.50 | +0.409% | UP |
| 12-17 15:15–15:30 | $45,758.00 | $45,277.19 | -1.051% | DOWN |
| 12-17 15:00–15:15 | $45,956.45 | $45,758.00 | -0.432% | DOWN |
| 12-17 14:45–15:00 | $45,253.63 | $45,956.45 | +1.553% | UP |
| 12-17 14:30–14:45 | $45,194.14 | $45,253.63 | +0.132% | UP |

## ETH

- Windows on record: 262 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 57 up (YES) / 39 down (NO)
- Last 7 days: 137 up / 125 down (52% up)
- Typical move last 24h: ±0.273%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 16:15–16:30 | $1,467.54 | $1,467.36 | -0.012% | DOWN |
| 12-17 16:00–16:15 | $1,465.52 | $1,467.54 | +0.138% | UP |
| 12-17 15:45–16:00 | $1,463.29 | $1,465.52 | +0.152% | UP |
| 12-17 15:30–15:45 | $1,458.78 | $1,463.29 | +0.309% | UP |
| 12-17 15:15–15:30 | $1,477.68 | $1,458.78 | -1.279% | DOWN |
| 12-17 15:00–15:15 | $1,481.57 | $1,477.68 | -0.263% | DOWN |
| 12-17 14:45–15:00 | $1,442.92 | $1,481.57 | +2.679% | UP |
| 12-17 14:30–14:45 | $1,439.22 | $1,442.92 | +0.257% | UP |

Updated 2026-12-17 16:33 UTC. Data: `data/kalshi/windows15.csv`.
