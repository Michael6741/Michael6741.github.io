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

- Windows on record: 722 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 329 up / 343 down (49% up)
- Typical move last 24h: ±0.202%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 11:15–11:30 | $45,526.51 | $45,472.35 | -0.119% | DOWN |
| 12-22 11:00–11:15 | $45,557.18 | $45,526.51 | -0.067% | DOWN |
| 12-22 10:45–11:00 | $45,553.39 | $45,557.18 | +0.008% | UP |
| 12-22 10:30–10:45 | $45,393.27 | $45,553.39 | +0.353% | UP |
| 12-22 10:15–10:30 | $45,352.96 | $45,393.27 | +0.089% | UP |
| 12-22 10:00–10:15 | $45,322.99 | $45,352.96 | +0.066% | UP |
| 12-22 09:45–10:00 | $45,341.94 | $45,322.99 | -0.042% | DOWN |
| 12-22 09:30–09:45 | $45,557.95 | $45,341.94 | -0.474% | DOWN |

## ETH

- Windows on record: 722 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.245%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 11:15–11:30 | $1,475.05 | $1,473.41 | -0.111% | DOWN |
| 12-22 11:00–11:15 | $1,477.24 | $1,475.05 | -0.148% | DOWN |
| 12-22 10:45–11:00 | $1,475.75 | $1,477.24 | +0.101% | UP |
| 12-22 10:30–10:45 | $1,470.74 | $1,475.75 | +0.341% | UP |
| 12-22 10:15–10:30 | $1,466.82 | $1,470.74 | +0.267% | UP |
| 12-22 10:00–10:15 | $1,465.49 | $1,466.82 | +0.091% | UP |
| 12-22 09:45–10:00 | $1,464.51 | $1,465.49 | +0.067% | UP |
| 12-22 09:30–09:45 | $1,474.91 | $1,464.51 | -0.705% | DOWN |

Updated 2026-12-22 11:34 UTC. Data: `data/kalshi/windows15.csv`.
