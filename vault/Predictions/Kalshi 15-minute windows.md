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

- Windows on record: 294 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 139 up / 155 down (47% up)
- Typical move last 24h: ±0.279%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 00:15–00:30 | $45,228.96 | $45,249.81 | +0.046% | UP |
| 12-18 00:00–00:15 | $44,758.26 | $45,228.96 | +1.052% | UP |
| 12-17 23:45–00:00 | $44,721.87 | $44,758.26 | +0.081% | UP |
| 12-17 23:30–23:45 | $45,169.86 | $44,721.87 | -0.992% | DOWN |
| 12-17 23:15–23:30 | $45,406.24 | $45,169.86 | -0.521% | DOWN |
| 12-17 23:00–23:15 | $45,660.74 | $45,406.24 | -0.557% | DOWN |
| 12-17 22:45–23:00 | $45,740.37 | $45,660.74 | -0.174% | DOWN |
| 12-17 22:30–22:45 | $45,591.00 | $45,740.37 | +0.328% | UP |

## ETH

- Windows on record: 294 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 152 up / 142 down (52% up)
- Typical move last 24h: ±0.292%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 00:15–00:30 | $1,451.30 | $1,450.23 | -0.074% | DOWN |
| 12-18 00:00–00:15 | $1,435.37 | $1,451.30 | +1.110% | UP |
| 12-17 23:45–00:00 | $1,433.90 | $1,435.37 | +0.102% | UP |
| 12-17 23:30–23:45 | $1,451.16 | $1,433.90 | -1.189% | DOWN |
| 12-17 23:15–23:30 | $1,462.67 | $1,451.16 | -0.787% | DOWN |
| 12-17 23:00–23:15 | $1,472.00 | $1,462.67 | -0.634% | DOWN |
| 12-17 22:45–23:00 | $1,474.31 | $1,472.00 | -0.157% | DOWN |
| 12-17 22:30–22:45 | $1,473.58 | $1,474.31 | +0.050% | UP |

Updated 2026-12-18 00:33 UTC. Data: `data/kalshi/windows15.csv`.
