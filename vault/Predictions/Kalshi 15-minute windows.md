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

- Windows on record: 250 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 117 up / 133 down (47% up)
- Typical move last 24h: ±0.235%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 13:15–13:30 | $45,556.17 | $45,538.73 | -0.038% | DOWN |
| 12-17 13:00–13:15 | $45,541.16 | $45,556.17 | +0.033% | UP |
| 12-17 12:45–13:00 | $45,614.59 | $45,541.16 | -0.161% | DOWN |
| 12-17 12:30–12:45 | $45,757.97 | $45,614.59 | -0.313% | DOWN |
| 12-17 12:15–12:30 | $45,672.18 | $45,757.97 | +0.188% | UP |
| 12-17 12:00–12:15 | $45,716.06 | $45,672.18 | -0.096% | DOWN |
| 12-17 11:45–12:00 | $45,643.46 | $45,716.06 | +0.159% | UP |
| 12-17 11:30–11:45 | $45,681.78 | $45,643.46 | -0.084% | DOWN |

## ETH

- Windows on record: 250 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 56 up (YES) / 40 down (NO)
- Last 7 days: 130 up / 120 down (52% up)
- Typical move last 24h: ±0.248%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 13:15–13:30 | $1,440.40 | $1,439.38 | -0.071% | DOWN |
| 12-17 13:00–13:15 | $1,439.66 | $1,440.40 | +0.051% | UP |
| 12-17 12:45–13:00 | $1,438.30 | $1,439.66 | +0.095% | UP |
| 12-17 12:30–12:45 | $1,440.91 | $1,438.30 | -0.181% | DOWN |
| 12-17 12:15–12:30 | $1,435.11 | $1,440.91 | +0.404% | UP |
| 12-17 12:00–12:15 | $1,433.55 | $1,435.11 | +0.109% | UP |
| 12-17 11:45–12:00 | $1,429.61 | $1,433.55 | +0.276% | UP |
| 12-17 11:30–11:45 | $1,431.51 | $1,429.61 | -0.133% | DOWN |

Updated 2026-12-17 13:34 UTC. Data: `data/kalshi/windows15.csv`.
