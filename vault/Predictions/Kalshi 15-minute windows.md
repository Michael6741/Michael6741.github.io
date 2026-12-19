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

- Windows on record: 454 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 216 up / 238 down (48% up)
- Typical move last 24h: ±0.192%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 16:15–16:30 | $47,160.03 | $47,162.51 | +0.005% | UP |
| 12-19 16:00–16:15 | $47,226.08 | $47,160.03 | -0.140% | DOWN |
| 12-19 15:45–16:00 | $47,364.86 | $47,226.08 | -0.293% | DOWN |
| 12-19 15:30–15:45 | $47,353.51 | $47,364.86 | +0.024% | UP |
| 12-19 15:15–15:30 | $47,283.04 | $47,353.51 | +0.149% | UP |
| 12-19 15:00–15:15 | $47,267.89 | $47,283.04 | +0.032% | UP |
| 12-19 14:45–15:00 | $47,333.77 | $47,267.89 | -0.139% | DOWN |
| 12-19 14:30–14:45 | $47,226.81 | $47,333.77 | +0.227% | UP |

## ETH

- Windows on record: 454 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 231 up / 223 down (51% up)
- Typical move last 24h: ±0.240%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 16:15–16:30 | $1,560.59 | $1,561.48 | +0.057% | UP |
| 12-19 16:00–16:15 | $1,561.80 | $1,560.59 | -0.077% | DOWN |
| 12-19 15:45–16:00 | $1,563.49 | $1,561.80 | -0.108% | DOWN |
| 12-19 15:30–15:45 | $1,564.87 | $1,563.49 | -0.088% | DOWN |
| 12-19 15:15–15:30 | $1,563.14 | $1,564.87 | +0.111% | UP |
| 12-19 15:00–15:15 | $1,559.59 | $1,563.14 | +0.228% | UP |
| 12-19 14:45–15:00 | $1,562.04 | $1,559.59 | -0.157% | DOWN |
| 12-19 14:30–14:45 | $1,561.47 | $1,562.04 | +0.036% | UP |

Updated 2026-12-19 16:34 UTC. Data: `data/kalshi/windows15.csv`.
