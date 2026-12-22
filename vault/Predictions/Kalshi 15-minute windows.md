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

- Windows on record: 718 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 330 up / 342 down (49% up)
- Typical move last 24h: ±0.199%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 10:15–10:30 | $45,352.96 | $45,393.27 | +0.089% | UP |
| 12-22 10:00–10:15 | $45,322.99 | $45,352.96 | +0.066% | UP |
| 12-22 09:45–10:00 | $45,341.94 | $45,322.99 | -0.042% | DOWN |
| 12-22 09:30–09:45 | $45,557.95 | $45,341.94 | -0.474% | DOWN |
| 12-22 09:15–09:30 | $45,499.85 | $45,557.95 | +0.128% | UP |
| 12-22 09:00–09:15 | $45,477.12 | $45,499.85 | +0.050% | UP |
| 12-22 08:45–09:00 | $45,437.44 | $45,477.12 | +0.087% | UP |
| 12-22 08:30–08:45 | $45,221.77 | $45,437.44 | +0.477% | UP |

## ETH

- Windows on record: 718 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.245%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 10:15–10:30 | $1,466.82 | $1,470.74 | +0.267% | UP |
| 12-22 10:00–10:15 | $1,465.49 | $1,466.82 | +0.091% | UP |
| 12-22 09:45–10:00 | $1,464.51 | $1,465.49 | +0.067% | UP |
| 12-22 09:30–09:45 | $1,474.91 | $1,464.51 | -0.705% | DOWN |
| 12-22 09:15–09:30 | $1,474.71 | $1,474.91 | +0.014% | UP |
| 12-22 09:00–09:15 | $1,474.01 | $1,474.71 | +0.048% | UP |
| 12-22 08:45–09:00 | $1,466.41 | $1,474.01 | +0.518% | UP |
| 12-22 08:30–08:45 | $1,460.70 | $1,466.41 | +0.391% | UP |

Updated 2026-12-22 10:33 UTC. Data: `data/kalshi/windows15.csv`.
