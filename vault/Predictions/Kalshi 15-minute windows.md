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

- Windows on record: 310 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 146 up / 164 down (47% up)
- Typical move last 24h: ±0.267%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 04:15–04:30 | $44,744.93 | $44,711.96 | -0.074% | DOWN |
| 12-18 04:00–04:15 | $44,679.93 | $44,744.93 | +0.145% | UP |
| 12-18 03:45–04:00 | $44,585.70 | $44,679.93 | +0.211% | UP |
| 12-18 03:30–03:45 | $44,429.02 | $44,585.70 | +0.353% | UP |
| 12-18 03:15–03:30 | $44,440.52 | $44,429.02 | -0.026% | DOWN |
| 12-18 03:00–03:15 | $44,475.55 | $44,440.52 | -0.079% | DOWN |
| 12-18 02:45–03:00 | $44,307.40 | $44,475.55 | +0.380% | UP |
| 12-18 02:30–02:45 | $44,648.11 | $44,307.40 | -0.763% | DOWN |

## ETH

- Windows on record: 310 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 160 up / 150 down (52% up)
- Typical move last 24h: ±0.291%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 04:15–04:30 | $1,428.89 | $1,428.06 | -0.058% | DOWN |
| 12-18 04:00–04:15 | $1,426.74 | $1,428.89 | +0.151% | UP |
| 12-18 03:45–04:00 | $1,424.08 | $1,426.74 | +0.187% | UP |
| 12-18 03:30–03:45 | $1,421.36 | $1,424.08 | +0.191% | UP |
| 12-18 03:15–03:30 | $1,418.12 | $1,421.36 | +0.229% | UP |
| 12-18 03:00–03:15 | $1,420.91 | $1,418.12 | -0.196% | DOWN |
| 12-18 02:45–03:00 | $1,415.15 | $1,420.91 | +0.407% | UP |
| 12-18 02:30–02:45 | $1,430.95 | $1,415.15 | -1.104% | DOWN |

Updated 2026-12-18 04:33 UTC. Data: `data/kalshi/windows15.csv`.
