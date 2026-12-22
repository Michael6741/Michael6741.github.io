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

- Windows on record: 750 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 328 up / 344 down (49% up)
- Typical move last 24h: ±0.207%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 18:15–18:30 | $44,973.08 | $45,123.84 | +0.335% | UP |
| 12-22 18:00–18:15 | $44,992.23 | $44,973.08 | -0.043% | DOWN |
| 12-22 17:45–18:00 | $45,013.71 | $44,992.23 | -0.048% | DOWN |
| 12-22 17:30–17:45 | $44,941.50 | $45,013.71 | +0.161% | UP |
| 12-22 17:15–17:30 | $45,152.87 | $44,941.50 | -0.468% | DOWN |
| 12-22 17:00–17:15 | $45,319.44 | $45,152.87 | -0.367% | DOWN |
| 12-22 16:45–17:00 | $45,396.44 | $45,319.44 | -0.170% | DOWN |
| 12-22 16:30–16:45 | $45,283.27 | $45,396.44 | +0.250% | UP |

## ETH

- Windows on record: 750 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.251%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 18:15–18:30 | $1,459.05 | $1,465.38 | +0.434% | UP |
| 12-22 18:00–18:15 | $1,460.02 | $1,459.05 | -0.066% | DOWN |
| 12-22 17:45–18:00 | $1,460.18 | $1,460.02 | -0.011% | DOWN |
| 12-22 17:30–17:45 | $1,457.12 | $1,460.18 | +0.210% | UP |
| 12-22 17:15–17:30 | $1,466.14 | $1,457.12 | -0.615% | DOWN |
| 12-22 17:00–17:15 | $1,468.58 | $1,466.14 | -0.166% | DOWN |
| 12-22 16:45–17:00 | $1,472.05 | $1,468.58 | -0.236% | DOWN |
| 12-22 16:30–16:45 | $1,469.70 | $1,472.05 | +0.160% | UP |

Updated 2026-12-22 18:34 UTC. Data: `data/kalshi/windows15.csv`.
