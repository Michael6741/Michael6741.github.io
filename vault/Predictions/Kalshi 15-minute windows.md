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

- Windows on record: 746 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 328 up / 344 down (49% up)
- Typical move last 24h: ±0.207%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 17:15–17:30 | $45,152.87 | $44,941.50 | -0.468% | DOWN |
| 12-22 17:00–17:15 | $45,319.44 | $45,152.87 | -0.367% | DOWN |
| 12-22 16:45–17:00 | $45,396.44 | $45,319.44 | -0.170% | DOWN |
| 12-22 16:30–16:45 | $45,283.27 | $45,396.44 | +0.250% | UP |
| 12-22 16:15–16:30 | $45,230.12 | $45,283.27 | +0.117% | UP |
| 12-22 16:00–16:15 | $45,532.89 | $45,230.12 | -0.665% | DOWN |
| 12-22 15:45–16:00 | $45,532.76 | $45,532.89 | +0.000% | UP |
| 12-22 15:30–15:45 | $45,365.42 | $45,532.76 | +0.369% | UP |

## ETH

- Windows on record: 746 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.248%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 17:15–17:30 | $1,466.14 | $1,457.12 | -0.615% | DOWN |
| 12-22 17:00–17:15 | $1,468.58 | $1,466.14 | -0.166% | DOWN |
| 12-22 16:45–17:00 | $1,472.05 | $1,468.58 | -0.236% | DOWN |
| 12-22 16:30–16:45 | $1,469.70 | $1,472.05 | +0.160% | UP |
| 12-22 16:15–16:30 | $1,465.95 | $1,469.70 | +0.256% | UP |
| 12-22 16:00–16:15 | $1,475.24 | $1,465.95 | -0.630% | DOWN |
| 12-22 15:45–16:00 | $1,473.94 | $1,475.24 | +0.088% | UP |
| 12-22 15:30–15:45 | $1,467.79 | $1,473.94 | +0.419% | UP |

Updated 2026-12-22 17:33 UTC. Data: `data/kalshi/windows15.csv`.
