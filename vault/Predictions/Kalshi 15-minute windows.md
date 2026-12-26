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

- Windows on record: 1110 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.165%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 14:15–14:30 | $49,390.46 | $49,306.59 | -0.170% | DOWN |
| 12-26 14:00–14:15 | $49,392.90 | $49,390.46 | -0.005% | DOWN |
| 12-26 13:45–14:00 | $49,264.90 | $49,392.90 | +0.260% | UP |
| 12-26 13:30–13:45 | $49,296.94 | $49,264.90 | -0.065% | DOWN |
| 12-26 13:15–13:30 | $49,353.13 | $49,296.94 | -0.114% | DOWN |
| 12-26 13:00–13:15 | $49,209.36 | $49,353.13 | +0.292% | UP |
| 12-26 12:45–13:00 | $49,211.39 | $49,209.36 | -0.004% | DOWN |
| 12-26 12:30–12:45 | $49,217.08 | $49,211.39 | -0.012% | DOWN |

## ETH

- Windows on record: 1110 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.185%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 14:15–14:30 | $1,576.07 | $1,574.73 | -0.085% | DOWN |
| 12-26 14:00–14:15 | $1,576.64 | $1,576.07 | -0.036% | DOWN |
| 12-26 13:45–14:00 | $1,574.32 | $1,576.64 | +0.147% | UP |
| 12-26 13:30–13:45 | $1,575.89 | $1,574.32 | -0.100% | DOWN |
| 12-26 13:15–13:30 | $1,577.91 | $1,575.89 | -0.128% | DOWN |
| 12-26 13:00–13:15 | $1,572.16 | $1,577.91 | +0.366% | UP |
| 12-26 12:45–13:00 | $1,571.02 | $1,572.16 | +0.073% | UP |
| 12-26 12:30–12:45 | $1,572.22 | $1,571.02 | -0.076% | DOWN |

Updated 2026-12-26 14:35 UTC. Data: `data/kalshi/windows15.csv`.
